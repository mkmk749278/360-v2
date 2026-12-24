"""Closed bars, bar freshness and the candle census that reads them.

Candles go through the real ``HistoricalDataStore.update_candle``, so this runs
on the production numpy shape.
"""
from __future__ import annotations

import re
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from src import bar_clock as A
from src import diag_catalog
from src.historical_data import HistoricalDataStore

NOW = 1_800_000_000.0  # fixed clock
H = 3_600_000
TF_STEP = {"15m": 900_000, "1h": H, "4h": 4 * H, "1d": 24 * H, "1w": 168 * H}


def _seed(store, symbol, tf, n, start, drift, *, stale_bars=0):
    step = TF_STEP[tf]
    last_open = (int(NOW * 1000) // step) * step - step - stale_bars * step
    for i in range(n):
        c = start * (1 + drift) ** i
        store.update_candle(symbol, tf, {
            "open": c, "high": c * 1.004, "low": c * 0.996, "close": c,
            "volume": 10.0, "open_time": float(last_open - (n - 1 - i) * step),
        })


def _engine(symbols=("BTCUSDT", "ETHUSDT", "SOLUSDT")):
    store = HistoricalDataStore()
    for s in symbols:
        for tf, n in (("15m", 120), ("1h", 120), ("4h", 120), ("1d", 60), ("1w", 30)):
            _seed(store, s, tf, n, 150.0, 0.001)
    return SimpleNamespace(data_store=store, _scanner=SimpleNamespace(),
                           pair_mgr=SimpleNamespace(pairs={s: object() for s in symbols}))


def _forming(store, symbol, tf, high):
    """Append Binance's FORMING bar, as a REST seed leaves it."""
    step = TF_STEP[tf]
    store.update_candle(symbol, tf, {
        "open": 1.0, "high": high, "low": 0.5, "close": 1.0, "volume": 1.0,
        "open_time": float((int(NOW * 1000) // step) * step)})


def test_bar_freshness_flags_a_frozen_series_and_refuses_undated_bars():
    store = HistoricalDataStore()
    _seed(store, "X", "1h", 50, 1.0, 0.0, stale_bars=5)
    f = A.bar_freshness(store.candles["X"]["1h"], "1h", NOW * 1000)
    assert f["readable"] and f["bars_behind"] == 5 and f["stale"]
    store2 = HistoricalDataStore()
    store2.update_candle("Y", "1h", {"open": 1, "high": 1, "low": 1, "close": 1, "volume": 1})
    assert A.bar_freshness(store2.candles["Y"]["1h"], "1h", NOW * 1000)["readable"] is False


def test_candle_census_reads_the_real_store_attribute():
    # It read `_data` / `data`, which HistoricalDataStore does not have, and so
    # raised on every production run. Driven against the real store.
    out = diag_catalog.run("read.candle_census", _engine(), {})
    assert out["ok"], out
    assert out["result"]["per_timeframe"]["1h"]["buckets"] == 3


def test_closed_bars_drops_the_forming_bar_and_keeps_closed_ones():
    store = HistoricalDataStore()
    _seed(store, "X", "1d", 10, 1.0, 0.0)
    _forming(store, "X", "1d", 9.0)
    cd = store.candles["X"]["1d"]
    closed = A.closed_bars(cd, "1d", NOW * 1000)
    assert len(closed["close"]) == 10 and len(closed["open_time"]) == 10
    assert float(closed["high"][-1]) != 9.0
    # Already closed: untouched.
    assert A.closed_bars(closed, "1d", NOW * 1000) is closed


def test_weekly_freshness_does_not_assume_epoch_aligned_weeks():
    # Binance weeks open Monday 00:00 UTC; the epoch began on a Thursday.
    monday = 1_799_625_600_000.0  # a Monday 00:00 UTC
    assert (monday / 86_400_000 + 3) % 7 == 0  # day 0 was Thursday
    cd = {"open_time": np.array([monday - TF_STEP["1w"]]), "close": np.array([1.0])}
    now_ms = monday + 3 * 86_400_000  # Thursday of the forming week
    f = A.bar_freshness(cd, "1w", now_ms)
    assert f["readable"] and f["bars_behind"] == 0 and not f["stale"]


def test_candle_census_names_frozen_buckets(monkeypatch):
    import time as _t
    monkeypatch.setattr(_t, "time", lambda: NOW)
    eng = _engine()
    _seed(eng.data_store, "FROZUSDT", "1d", 30, 1.0, 0.0, stale_bars=16)
    _seed(eng.data_store, "GONEUSDT", "1d", 30, 1.0, 0.0, stale_bars=90)
    eng.pair_mgr.pairs["FROZUSDT"] = object()  # GONEUSDT rotated out
    res = diag_catalog.run("read.candle_census", eng, {})["result"]
    # A rotated-out pair freezes by definition: counted, never graded.
    assert res["symbols_outside_universe"] == 1 and res["scope"] == "universe"
    assert res["per_timeframe"]["1d"]["stale"] == 1
    assert res["per_timeframe"]["1h"]["stale"] == 0
    assert res["stalest"]["1d"][0] == {"symbol": "FROZUSDT", "bars_behind": 16}


def test_every_snapshot_key_the_facade_reads_exists():
    """The refresh reads its keys inside one try: a missing name would stop
    every later field updating, with only a log line to say so. Found while
    removing ``KEY_DESK`` on 2026-12-24; ruff does not see a module attribute."""
    from src.api import snapshot_store

    root = Path(diag_catalog.__file__).parent / "api"
    for name in ("redis_engine.py", "snapshot_writer.py"):
        used = set(re.findall(r"_store\.((?:KEY|TTL)_[A-Z0-9_]+)", (root / name).read_text()))
        assert used, name
        assert {k for k in used if not hasattr(snapshot_store, k)} == set(), name
