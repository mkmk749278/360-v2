"""The hidden AI test: what it may record, how it is scored, and that nothing obeys it."""
from __future__ import annotations

import ast
import datetime as dt
import pathlib
import sqlite3
import time
from types import SimpleNamespace

import numpy as np
import pytest

from src import diag_catalog, macro_calendar
from src import market_brain as mb
from src.historical_data import HistoricalDataStore

ROOT = pathlib.Path(__file__).resolve().parents[1]
#: Mid-hour, on a day with no US release within reach.
NOW = dt.datetime(2027, 1, 20, 10, 30, tzinfo=dt.timezone.utc).timestamp()
NEWS = {"key": "exchange-hack-x", "kind": "hack", "title": "Exchange X halts withdrawals",
        "urls": ["https://www.reuters.com/a", "https://www.coindesk.com/b"]}


@pytest.fixture
def path(tmp_path):
    return str(tmp_path / "brain.sqlite")


def _store(now, prices, *, hours=200):
    """A real store fed the way the socket feeds it: ``prices(symbol, epoch_s)``."""
    st = HistoricalDataStore()
    for sym, fn in prices.items():
        for tf, n in (("1h", hours), ("5m", 500)):
            step = mb.TF_MS[tf] / 1000.0
            last = now // step * step - step
            for i in range(n, -1, -1):
                t = last - i * step
                c = fn(t + step)
                st.update_candle(sym, tf, {"open_time": t * 1000.0, "open": c, "high": c * 1.002,
                                           "low": c * 0.998, "close": c, "volume": 10.0})
    return st


def _snap(now=NOW, prices=None):
    prices = prices or {"BTCUSDT": lambda t: 100.0, "ETHUSDT": lambda t: 10.0}
    eng = SimpleNamespace(data_store=_store(now, prices),
                          pair_mgr=SimpleNamespace(pairs={s: 1 for s in prices}))
    return mb.snapshot(eng, now=now)


def _fc(h, sym="BTCUSDT", up=0.3, flat=0.4, down=0.3, large=0.1):
    return {"symbol": sym, "horizon_h": h, "p_up": up, "p_flat": flat, "p_down": down,
            "p_large": large, "reason": "r"}


def _review(**kw):
    return {"model": "m1", "prompt_version": "1", "summary": "s",
            "forecasts": [_fc(h) for h in mb.HORIZONS_H], "events": [], "actions": [], **kw}


def _act(kind="halve_size", hours=2, **kw):
    return {"kind": kind, "hours": hours, "basis": {"type": "forecast"}, "reason": "r", **kw}


def _rows(path, sql):
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(sql)]
    finally:
        con.close()


# ── nothing obeys it ────────────────────────────────────────────────────────


def test_nothing_on_the_money_path_imports_it():
    """Only the diagnostic catalog and the watchdog may know this module exists."""
    users = set()
    for f in (ROOT / "src").rglob("*.py"):
        for node in ast.walk(ast.parse(f.read_text())):
            names = []
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""] + [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                names = [node.value] if node.value.endswith("market_brain") else []
            if any(n.split(".")[-1] == "market_brain" for n in names):
                users.add(f.relative_to(ROOT).as_posix())
    assert users == {"src/diag_catalog.py", "src/main.py"}


# ── the calendar ────────────────────────────────────────────────────────────


@pytest.mark.parametrize("event,utc", [
    ("fomc:2027-01-27", "2027-01-27 19:00"),   # winter: ET is UTC-5
    ("fomc:2027-06-09", "2027-06-09 18:00"),   # summer: UTC-4
    ("cpi:2027-03-10", "2027-03-10 13:30"),    # four days before clocks change
    ("cpi:2027-04-13", "2027-04-13 12:30"),
    ("jobs:2027-11-05", "2027-11-05 12:30"),   # two days before they change back
    ("cpi:2027-11-10", "2027-11-10 13:30"),
])
def test_release_times_in_utc(event, utc):
    at = {e["id"]: e["at"] for e in macro_calendar.all_events()}[event]
    assert dt.datetime.fromtimestamp(at, dt.timezone.utc).strftime("%Y-%m-%d %H:%M") == utc


def test_past_the_stored_schedule_is_unknown_not_empty():
    late = dt.datetime(2028, 1, 5, tzinfo=dt.timezone.utc).timestamp()
    w = macro_calendar.window(late, back_h=24, ahead_h=168)
    assert w["readable"] is False and "UNKNOWN" in w["reason"]
    assert macro_calendar.window(NOW, back_h=24, ahead_h=168)["readable"] is True


# ── what a review may contain ───────────────────────────────────────────────


def test_a_plain_review_is_recorded_with_our_own_price(path):
    out = mb.submit(_review(), _snap(), path=path)
    assert out["accepted"] and out["forecasts"] == 3
    rows = _rows(path, "SELECT * FROM forecasts ORDER BY horizon_h")
    assert [r["price"] for r in rows] == [100.0] * 3
    assert [(r["flat_band"], r["large_band"]) for r in rows] == [mb.BTC_BANDS[h] for h in (4, 12, 24)]


@pytest.mark.parametrize("change,said", [
    ({"forecasts": [_fc(4), _fc(12)]}, "missing or invalid: [24]"),
    ({"forecasts": [_fc(4, up=0.9), _fc(12), _fc(24)]}, "must equal 1"),
    ({"forecasts": [_fc(4), _fc(4), _fc(12), _fc(24)]}, "repeats"),
    ({"forecasts": [_fc(h) for h in (4, 12, 24)] + [_fc(4, "FAKEUSDT")]}, "coin in the pack"),
    ({"model": ""}, "model and prompt_version"),
    ({"size": 3}, "unknown fields"),
    ({"events": [dict(NEWS, urls=["notaurl"])]}, "web links"),
    ({"events": [dict(NEWS, kind="gossip")]}, "kind must be"),
    ({"events": [dict(NEWS, happened_at=NOW + 9000)]}, "past time"),
    ({"actions": [_act("close_everything")]}, "kind must be"),
    ({"actions": [_act("pause_market", 5)]}, "1 to 4"),
    ({"actions": [_act("raise_size", 9)]}, "1 to 8"),
    ({"actions": [_act("pause_coin")]}, "coin in the pack"),
    ({"actions": [_act("block_side", side="UP")]}, "LONG or SHORT"),
    ({"actions": [_act("release_strategy", strategy="NOPE", side="LONG")]}, "held back"),
    ({"actions": [_act(), _act("raise_size")]}, "while a cut is running"),
    ({"actions": [_act("block_side", side="LONG"), _act("block_side", side="SHORT")]}, "one side"),
    ({"actions": [_act(basis={"type": "hunch"})]}, "basis.type"),
    ({"actions": [_act(basis={"type": "calendar", "id": "cpi:2027-06-10"})]}, "next 24"),
])
def test_a_broken_rule_rejects_the_whole_review(path, change, said):
    out = mb.submit(_review(**change), _snap(), path=path)
    assert out["accepted"] is False
    assert any(said in e for e in out["errors"]), out["errors"]
    assert _rows(path, "SELECT * FROM forecasts") == _rows(path, "SELECT * FROM actions") == []
    assert _rows(path, "SELECT status FROM reviews") == [{"status": "rejected"}]


def test_every_error_is_named_at_once(path):
    out = mb.submit(_review(model="", forecasts=[], actions=[_act("x")]), _snap(), path=path)
    assert len(out["errors"]) >= 3


@pytest.mark.parametrize("bad", [None, "text", [], {"forecasts": None, "actions": None}])
def test_junk_is_refused_not_raised(path, bad):
    assert mb.submit(bad, _snap(), path=path)["accepted"] is False


def test_actions_must_be_stated_even_when_empty(path):
    raw = _review()
    del raw["actions"]
    assert "empty list" in " ".join(mb.submit(raw, _snap(), path=path)["errors"])


def test_news_needs_two_independent_sites(path):
    act = _act("pause_market", basis={"type": "news", "key": NEWS["key"]})
    one = dict(NEWS, urls=["https://www.reuters.com/a", "https://uk.reuters.com/b"])
    assert not mb.submit(_review(events=[one], actions=[act]), _snap(), path=path)["accepted"]
    assert mb.submit(_review(events=[NEWS], actions=[act]), _snap(), path=path)["accepted"]


def test_calendar_basis_accepts_a_release_that_is_near(path):
    now = macro_calendar.eastern_to_ts("2027-02-11", 8, 30) - 3 * 3600
    act = _act("pause_market", 4, basis={"type": "calendar", "id": "cpi:2027-02-11"})
    assert mb.submit(_review(actions=[act]), _snap(now), path=path)["accepted"]


def test_one_review_per_hour(path):
    assert mb.submit(_review(), _snap(), path=path)["accepted"]
    again = mb.submit(_review(), _snap(NOW + 600), path=path)
    assert not again["accepted"] and "stop here" in again["errors"][0]
    assert mb.submit(_review(), _snap(NOW + 3600), path=path)["accepted"]


def test_a_stale_bitcoin_price_refuses_the_review(path):
    snap = _snap()
    snap["now"] += 1800   # the feed froze half an hour ago
    out = mb.submit(_review(), snap, path=path)
    assert not out["accepted"] and "no fresh Bitcoin price" in " ".join(out["errors"])


def test_a_coin_band_scales_with_its_own_movement(path):
    mb.submit(_review(forecasts=_review()["forecasts"] + [_fc(4, "ETHUSDT")]), _snap(), path=path)
    r = _rows(path, "SELECT * FROM forecasts WHERE symbol='ETHUSDT'")[0]
    # Every bar spans 0.4%, so ATR is 0.4% and four hours scale it by two.
    assert r["flat_band"] == pytest.approx(0.4, abs=0.01)
    assert r["large_band"] == pytest.approx(1.2, abs=0.01)


# ── how actions interact ────────────────────────────────────────────────────


def test_a_cut_ends_a_raise_and_a_running_cut_blocks_one(path):
    assert mb.submit(_review(actions=[_act("raise_size", 8)]), _snap(), path=path)["accepted"]
    assert mb.submit(_review(actions=[_act("halve_size", 4)]), _snap(NOW + 3600), path=path)["accepted"]
    raise_, cut = _rows(path, "SELECT * FROM actions ORDER BY id")
    assert raise_["ended_at"] == NOW + 3600 and cut["ended_at"] is None
    assert not mb.submit(_review(actions=[_act("raise_size", 2)]), _snap(NOW + 7200), path=path)["accepted"]


def test_repeating_an_action_replaces_it(path):
    for i in range(3):
        assert mb.submit(_review(actions=[_act("halve_size", 6)]), _snap(NOW + i * 3600), path=path)["accepted"]
    acts = _rows(path, "SELECT * FROM actions ORDER BY id")
    assert [a["ended_at"] for a in acts] == [NOW + 3600, NOW + 7200, None]
    assert mb._episodes(acts) == 1


def test_market_pauses_stop_at_twelve_hours_a_day(path):
    ok = []
    for i in range(5):
        r = mb.submit(_review(actions=[_act("pause_market", 4)]), _snap(NOW + i * 4 * 3600), path=path)
        ok.append(r["accepted"])
    assert ok == [True, True, True, False, False]
    # A day after the first one the allowance starts coming back.
    late = mb.submit(_review(actions=[_act("pause_market", 4)]), _snap(NOW + 24 * 3600), path=path)
    assert late["accepted"]


def test_release_accepts_only_what_is_held_back_now(path):
    act = _act("release_strategy", strategy="FAILED_AUCTION_RECLAIM", side="LONG")
    held = [("FAILED_AUCTION_RECLAIM", "*")]
    assert mb.submit(_review(actions=[act]), _snap(), held_back=held, path=path)["accepted"]


# ── outcomes ────────────────────────────────────────────────────────────────


def _step(t):
    """100 until NOW+2h, then 101: +1% is 'up' at 4h, 'flat' at 12h and 24h."""
    return 101.0 if t > NOW + 2 * 3600 else 100.0


def test_outcomes_are_filled_in_later_and_locked(path):
    prices = {"BTCUSDT": _step, "ETHUSDT": lambda t: 10.0}
    ev = dict(NEWS, symbols=["ETHUSDT"])
    mb.submit(_review(events=[ev]), _snap(prices=prices), path=path)
    mid = mb.memory(_snap(NOW + 5 * 3600, prices), path=path)["events"][0]
    assert mid["moves"] == {"1": {"btc": 0.0, "coin": 0.0}, "4": {"btc": 1.0, "coin": 0.0}}
    mb.memory(_snap(NOW + 25 * 3600, prices), path=path)
    rows = _rows(path, "SELECT horizon_h,status,outcome,large FROM forecasts ORDER BY horizon_h")
    assert [(r["status"], r["outcome"], r["large"]) for r in rows] == [
        ("scored", "up", 0), ("scored", "flat", 0), ("scored", "flat", 0)]


def test_a_price_we_do_not_hold_is_insufficient_never_a_guess(path):
    mb.submit(_review(), _snap(), path=path)
    # 5m bars reach back about 41 hours and the 1h bar is too far from half past.
    mb.memory(_snap(NOW + 90 * 3600), path=path)
    assert {r["status"] for r in _rows(path, "SELECT status FROM forecasts")} == {"insufficient"}


def test_the_outcome_uses_the_bar_that_closed_by_then_not_the_next():
    snap = _snap(prices={"BTCUSDT": lambda t: 100.0 + (t >= NOW)})
    assert mb._price_at(snap, "BTCUSDT", NOW - 1) == 100.0
    assert mb._price_at(snap, "BTCUSDT", NOW) == 101.0


# ── forecast score ──────────────────────────────────────────────────────────


def _scored(n, prob, seed=1):
    """``n`` hourly 4h forecasts where 'up' happens half the time."""
    rng = np.random.default_rng(seed)
    out = []
    for i in range(n):
        up = bool(rng.random() < 0.5)
        p = prob if up else 1 - prob
        out.append({"symbol": "BTCUSDT", "horizon_h": 4, "status": "scored", "at": NOW + i * 3600,
                    "p_up": p, "p_flat": 0.0, "p_down": 1 - p, "p_large": 0.1,
                    "outcome": "up" if up else "down", "large": 0})
    return out


def test_skill_beats_the_plain_guess_and_its_opposite_loses():
    good = mb.score_forecasts(_scored(24 * 30, 0.7))["btc_all"]
    bad = mb.score_forecasts(_scored(24 * 30, 0.3))["btc_all"]
    assert good["ci_low"] > 0 > bad["ci_high"]


def test_quoting_the_base_rate_earns_nothing():
    edge = mb.score_forecasts(_scored(24 * 30, 0.5))["btc_all"]
    assert edge["mean"] <= 0.001 and not edge["ci_low"] > 0


def test_few_days_give_no_range_however_many_rows():
    e = mb.score_forecasts(_scored(24 * 5, 0.9))["btc_all"]
    assert e["n"] == 120 and e["ci_low"] is None


# ── action score ────────────────────────────────────────────────────────────


def _trade(at, net, symbol="ETHUSDT", side="LONG", strategy="", held=False):
    return {"at": at, "net": net, "symbol": symbol, "side": side, "strategy": strategy, "held": held}


def _action(kind, start, hours, **kw):
    return {"kind": kind, "direction": mb.ACTIONS[kind][0], "symbol": None, "side": None,
            "strategy": None, "started_at": start, "expires_at": start + hours * 3600,
            "ended_at": None, **kw}


def test_what_each_action_does_to_a_trade():
    rows = [_trade(10, 1), _trade(11, 1, symbol="BTCUSDT"), _trade(12, 1, side="SHORT"),
            _trade(13, 1, strategy="S", held=True)]
    w = lambda *a: mb._Book(rows).weights(a).tolist()  # noqa: E731
    assert w() == [1, 1, 1, 0]
    assert w(_action("pause_market", 0, 1)) == [0, 0, 0, 0]
    assert w(_action("pause_coin", 0, 1, symbol="BTCUSDT")) == [1, 0, 1, 0]
    assert w(_action("block_side", 0, 1, side="SHORT")) == [1, 1, 0, 0]
    assert w(_action("raise_size", 0, 1)) == [1.25, 1.25, 1.25, 0]
    assert w(_action("release_strategy", 0, 1, strategy="S", side="LONG")) == [1, 1, 1, 1]
    assert w(_action("release_strategy", 0, 1, strategy="S", side="SHORT")) == [1, 1, 1, 0]
    # A cut beats a raise, and the deeper cut beats the shallower one.
    assert w(_action("raise_size", 0, 1), _action("halve_size", 0, 1)) == [.5, .5, .5, 0]
    assert w(_action("halve_size", 0, 1), _action("pause_market", 0, 1)) == [0, 0, 0, 0]


def test_only_trades_sent_inside_the_window_count():
    a = _action("pause_market", 100, 1)
    rows = [_trade(99, 1), _trade(100, 1), _trade(3699, 1), _trade(3700, 1)]
    assert mb._Book(rows).weights([a]).tolist() == [1, 0, 0, 1]
    a["ended_at"] = 200
    assert mb._Book(rows).weights([a]).tolist() == [1, 0, 1, 1]


def _month(bad_hour_net, days=70):
    """Four trades a day; the one at 12:00 is the one a daily pause catches."""
    start = (NOW // 86400) * 86400
    rng = np.random.default_rng(3)
    rows = [_trade(start + d * 86400 + h * 3600 + 60, (bad_hour_net if h == 12 else 0.2)
                   + float(rng.normal(0, 0.3)))
            for d in range(days) for h in (3, 8, 12, 20)]
    acts = [_action("pause_market", start + d * 86400 + 12 * 3600, 1) for d in range(0, days, 2)]
    return rows, acts, start, start + days * 86400


def test_a_pause_that_dodges_losers_is_credited():
    rows, acts, start, now = _month(-1.0)
    r = mb.score_actions(rows, acts, "cut", start, now)
    assert r["affected"] == 35 and r["episodes"] == 35
    assert r["change_total_pct"] == pytest.approx(35, abs=6)
    assert r["gap"]["ci_high"] < 0
    assert r["worst_fall_with_ai_pct"] < r["worst_fall_engine_pct"]


def test_a_pause_that_skips_winners_is_blamed():
    rows, acts, start, now = _month(1.0)
    r = mb.score_actions(rows, acts, "cut", start, now)
    assert r["change_total_pct"] < -25 and r["gap"]["ci_low"] > 0
    marks = {m["name"]: m["ok"] for m in mb._marks("cut", 70, mb.score_forecasts([]), r)}
    assert marks["Skipped trades did worse than kept trades"] is False


def test_always_the_same_hour_is_not_better_than_random():
    """Noon is bad every day here, so picking days at random does as well."""
    rows, acts, start, now = _month(-1.0)
    assert mb.score_actions(rows, acts, "cut", start, now)["random"]["beaten"] is False


def test_picking_the_right_days_beats_random():
    rows, acts, start, now = _month(0.2)
    hit = {int(a["started_at"] // 86400) for a in acts}
    for r in rows:
        if int(r["at"] // 86400) in hit and int(r["at"] % 86400 // 3600) == 12:
            r["net"] -= 1.5
    assert mb.score_actions(rows, acts, "cut", start, now)["random"]["beaten"] is True


def test_released_trades_are_judged_on_their_own_result():
    start = (NOW // 86400) * 86400
    rows = [_trade(start + d * 86400 + 60, 0.5, strategy="S", held=True) for d in range(20)]
    acts = [_action("release_strategy", start + d * 86400, 2, strategy="S", side="LONG")
            for d in range(20)]
    r = mb.score_actions(rows, acts, "raise", start, start + 20 * 86400)
    assert r["affected"] == 20 and r["change_total_pct"] == 10.0
    assert r["affected_avg_net_pct"]["ci_low"] == 0.5


def test_no_actions_means_no_verdict():
    r = mb.score_actions([_trade(NOW + 1, 1.0)], [], "cut", NOW, NOW + 86400)
    marks = mb._marks("cut", 100, mb.score_forecasts([]), r)
    assert r["affected"] == 0 and [m["ok"] for m in marks if m["name"] != "Days"].count(True) == 0


def test_delivered_trades_are_priced_from_a_fill_the_user_could_get():
    row = {"dispatch_timestamp": NOW, "terminal_outcome_timestamp": NOW + 60, "symbol": "ETHUSDT",
           "direction": "LONG", "entry": 100.0, "pnl_pct": 2.0, "first_observed_price": 101.0,
           "outcome_label": "TP1_HIT"}
    out = mb.trades_from([row, dict(row, first_observed_price=0.0), dict(row, dispatch_timestamp=None)], [])
    assert out["skipped"]["no_fill_price"] == out["skipped"]["undated"] == 1
    assert out["rows"][0]["net"] == pytest.approx((102 / 101 - 1) * 100 - mb.FEE_PCT)


def test_a_held_back_row_reads_the_dark_ledgers_own_fields():
    from src import dark_emission

    sig = SimpleNamespace(signal_id="x", symbol="ETHUSDT", channel="c", setup_class="S",
                          direction=SimpleNamespace(value="SHORT"), entry=10.0, stop_loss=11.0,
                          tp1=9.0)
    row = dark_emission._row_from_signal(sig, NOW)
    assert mb.trades_from([], [row])["skipped"]["held_back_unscored"] == 1
    row.update(closed_at=NOW + 60, pnl_pct=1.0)
    got = mb.trades_from([], [row])["rows"][0]
    assert (got["side"], got["strategy"], got["at"], got["held"]) == ("SHORT", "S", NOW, True)


# ── the report ──────────────────────────────────────────────────────────────


def test_report_before_the_first_review(path):
    r = mb.report(_snap(), [], [], path=path)
    assert r["test"] is None and r["reviews"] == 0 and r["applied"] is False


def test_missed_hours_are_counted_and_the_current_one_is_not():
    start = (NOW // 3600) * 3600 + 180
    times = [start + h * 3600 for h in (0, 1, 3)]
    c = mb.coverage(times, start, start + 5 * 3600)
    assert (c["due"], c["done"], c["missed"]) == (5, 3, 2) and c["full_window"] is False


def test_a_new_model_or_prompt_starts_a_new_test(path):
    for i, change in enumerate([{}, {}, {"model": "m2"}, {}]):
        assert mb.submit(_review(**change), _snap(NOW + i * 3600), path=path)["accepted"]
    r = mb.report(_snap(NOW + 4 * 3600), [], [], path=path)
    # Going back to the first model is a third test, not more of the first.
    assert [t["reviews"] for t in r["earlier_tests"]] == [2, 1]
    assert r["test"]["model"] == "m1" and r["test"]["reviews"] == 1


def test_stop_reasons():
    bad = {"days": 61, "forecasts": {"btc_all": {"ci_high": -0.01}},
           "coverage": {"full_window": True, "missed": 50, "due": 336, "missed_share": 0.149}}
    assert len(mb._stop_reasons(bad)) == 2
    fine = {"days": 59, "forecasts": {"btc_all": {"ci_high": -0.01}},
            "coverage": {"full_window": False, "missed": 5, "due": 10, "missed_share": 0.5}}
    assert mb._stop_reasons(fine) == []


# ── through the catalog, as ops calls it ────────────────────────────────────


@pytest.fixture
def engine(monkeypatch, tmp_path):
    monkeypatch.setattr(mb, "DEFAULT_PATH", str(tmp_path / "b.sqlite"))
    monkeypatch.setattr(diag_catalog, "actions_enabled", lambda: True)
    prices = {"BTCUSDT": lambda t: 100.0, "ETHUSDT": lambda t: 10.0}
    return SimpleNamespace(
        data_store=_store(time.time(), prices), pair_mgr=SimpleNamespace(pairs=dict.fromkeys(prices)),
        _performance_tracker=SimpleNamespace(_records=[]),
        router=SimpleNamespace(active_signals={"a": SimpleNamespace(
            symbol="ETHUSDT", direction=SimpleNamespace(value="LONG"), setup_class="S")}))


def test_the_four_entries_work_end_to_end(engine):
    pack = diag_catalog.run("read.brain_pack", engine)
    assert pack["ok"], pack["error"]
    p = pack["result"]
    assert p["bitcoin_live_price"] == 100.0 and p["coins"][0]["symbol"] == "BTCUSDT"
    assert p["engine"]["open_signals"] == [{"symbol": "ETHUSDT", "side": "LONG", "strategy": "S"}]
    assert p["insider_unlocks"]["readable"] in (True, False)
    sent = diag_catalog.run("action.brain_submit", engine,
                            {"review": _review(events=[NEWS]), "source": "test"})
    assert sent["ok"] and sent["result"]["accepted"], sent
    mem = diag_catalog.run("read.brain_memory", engine, {"kind": "hack"})
    assert mem["ok"] and mem["result"]["matches"] == 1
    rep = diag_catalog.run("read.brain_report", engine)
    assert rep["ok"] and rep["result"]["test"]["reviews"] == 1, rep["error"]


def test_a_rejected_review_is_an_answer_not_a_failure(engine):
    out = diag_catalog.run("action.brain_submit", engine, {"review": {}})
    assert out["ok"] and out["result"]["accepted"] is False and out["result"]["errors"]


def test_memory_filters_before_it_cuts(path):
    evs = [dict(NEWS, key=f"k-{i}", kind="hack" if i == 0 else "macro") for i in range(6)]
    mb.submit(_review(events=evs), _snap(), path=path)
    out = mb.memory(_snap(), kind="hack", limit=1, path=path)
    assert out["matches"] == 1 and out["events"][0]["event_key"] == "k-0"


def test_health_pages_only_when_reviews_stopped(path):
    assert mb.health(path, now=NOW)[0] is True
    mb.submit(_review(), _snap(), path=path)
    assert mb.health(path, now=NOW + 2 * 3600)[0] is True
    assert mb.health(path, now=NOW + 5 * 3600)[0] is False
    assert mb.health(path, now=NOW + 60 * 3600)[0] is True
