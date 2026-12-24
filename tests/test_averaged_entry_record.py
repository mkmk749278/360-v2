"""An averaged trade's record must say so, and carry what was dispatched.

2026-12-24: ``dca.py`` rewrites entry, stop distance and TP1 on a losing signal
and the closed record kept only the rewritten values. Two findings were shipped
to the live gates on that basis (docs/SIGNALS_RESEARCH_2026_12_24.md).
"""
from __future__ import annotations

import pytest

from src import entry_fidelity
from src.channels.base import Signal
from src.dca import recalculate_after_dca
from src.performance_tracker import PerformanceTracker
from src.smc import Direction


def _sig(**kw) -> Signal:
    sig = Signal(channel="360_SCALP", symbol="AAAUSDT", direction=Direction.LONG,
                 entry=100.0, stop_loss=97.0, tp1=106.0, tp2=109.0)
    # What every real builder does, and why ``original_*`` cannot be used here.
    sig.original_entry, sig.original_tp1 = 99.0, 120.0
    for k, v in kw.items():
        setattr(sig, k, v)
    return sig


def _averaged() -> Signal:
    sig = _sig(first_observed_price=100.0)
    recalculate_after_dca(sig, 98.5, [1.5, 2.5, 4.0])
    assert sig.entry == pytest.approx(99.4)
    return sig


def test_the_dispatched_levels_survive_the_averaging():
    out = entry_fidelity.record_fields(_averaged())
    assert out["averaged"] is True
    assert out["first_entry_price"] == 100.0
    assert out["first_tp1_price"] == 106.0


def test_a_plain_trade_says_it_was_not_averaged():
    out = entry_fidelity.record_fields(_sig())
    assert out["averaged"] is False and out["first_entry_price"] == 0.0


def test_the_fields_reach_disk_and_come_back(tmp_path):
    path = str(tmp_path / "perf.json")
    t = PerformanceTracker(storage_path=path)
    t.record_outcome(
        signal_id="X-1", channel="360_SCALP", symbol="AAAUSDT", direction="LONG",
        entry=99.4, hit_tp=0, hit_sl=True, pnl_pct=-2.41,
        **entry_fidelity.record_fields(_averaged()),
    )
    row = PerformanceTracker(storage_path=path)._records[-1]
    assert (row.averaged, row.first_entry_price, row.first_tp1_price) == (True, 100.0, 106.0)


def _rebase(**kw):
    base = dict(entry=99.4, pnl_pct=0.0, direction="LONG", observed_entry=100.0,
                outcome_label="BREAKEVEN_EXIT", averaged=True, first_entry_price=100.0)
    return entry_fidelity.rebase(**{**base, **kw})


def test_averaging_is_not_read_as_the_market_having_run():
    assert _rebase().drift_pct == pytest.approx(0.0)
    # Without the stamp the same row reads as a 0.60% "chase".
    assert _rebase(averaged=None, first_entry_price=None).drift_pct == pytest.approx(0.6036, abs=1e-3)


def test_an_averaged_scratch_is_a_loss_to_someone_who_entered_once():
    assert _rebase().rebased_be_at_fill_pct == pytest.approx(-0.6)
    plain = _rebase(entry=100.0, averaged=False, first_entry_price=0.0)
    assert plain.rebased_be_at_fill_pct == pytest.approx(0.0)


def test_the_census_counts_averaged_and_never_asked_apart():
    row = dict(entry=99.4, pnl_pct=-2.41, direction="LONG", first_observed_price=100.0,
               outcome_label="SL_HIT")
    out = entry_fidelity.summarise([
        {**row, "averaged": True, "first_entry_price": 100.0},
        {**row, "averaged": False}, row,
    ])
    assert (out["averaged_rows"], out["averaged_unknown"]) == (1, 1)
