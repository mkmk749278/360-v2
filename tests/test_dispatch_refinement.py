"""Dispatch refinement (2026-12-10): per-path rules at the enqueue choke point."""
from __future__ import annotations

import ast
import inspect
from datetime import datetime, timezone

import pytest

from src import dispatch_refinement as dr
from src import runtime_tunables as rt
from src.channels.base import Direction, Signal
from src.performance_tracker import PerformanceTracker


@pytest.fixture(autouse=True)
def _fresh(monkeypatch):
    dr.reset_for_tests()
    real_get = rt.get
    overrides: dict = {}
    monkeypatch.setattr(rt, "get", lambda k: overrides[k] if k in overrides else real_get(k))
    yield overrides
    dr.reset_for_tests()


def _sig(setup="QUIET_COMPRESSION_BREAK", side="LONG", *, entry=100.0,
         sl_dist=1.0, tp_dist=1.0, regime15="RANGING", phase="QUIET | ATR%ile=40 | Vol=ACCUMULATION",
         hour=3) -> Signal:
    d = Direction.LONG if side == "LONG" else Direction.SHORT
    sgn = 1 if side == "LONG" else -1
    s = Signal(channel="360_SCALP", symbol="XUSDT", direction=d, entry=entry,
               stop_loss=entry - sgn * sl_dist, tp1=entry + sgn * tp_dist,
               tp2=entry + sgn * 2 * tp_dist, setup_class=setup)
    s.original_sl_distance = sl_dist
    s.entry_regime_15m = regime15
    s.market_phase = phase
    s.timestamp = datetime(2026, 12, 10, hour, 0, tzinfo=timezone.utc)
    return s


def test_tp_room_rejects_a_near_target_when_ops_enforces_it(_fresh):
    _fresh["refine_tp_room_mode"] = "enforce"
    v = dr.evaluate(_sig(tp_dist=1.2))           # ratio 1.2 < 1.6
    assert v.reject is not None and v.reject.key == "tp_room"


def test_tp_room_passes_a_target_with_room():
    v = dr.evaluate(_sig(tp_dist=1.7))
    assert v.reject is None and v.flags == ()


def test_the_ratio_is_the_one_the_closed_record_is_written_with():
    # One implementation: shipped TP1 distance / designed stop distance, the
    # two fields the evidence was measured on.
    from src.performance_tracker import entry_sl_distance_pct, shipped_tp1_distance_pct
    s = _sig(tp_dist=1.3, sl_dist=0.8)
    assert dr.tp_room_ratio(s) == pytest.approx(
        shipped_tp1_distance_pct(s) / entry_sl_distance_pct(s))


def test_rules_never_touch_a_path_they_do_not_name():
    v = dr.evaluate(_sig(setup="DIVERGENCE_CONTINUATION", side="SHORT", tp_dist=0.5))
    assert v.reject is None and v.flags == ()


def test_qcb_short_ships_shadow_it_flags_and_delivers():
    v = dr.evaluate(_sig(side="SHORT", tp_dist=1.0))
    assert v.reject is None
    assert v.flags == ("tp_room_qcb_short",)


def test_unknown_input_abstains_and_is_counted():
    s = _sig(tp_dist=1.0)
    s.original_sl_distance = 0.0     # designed stop unknowable
    v = dr.evaluate(s)
    assert v.reject is None and v.flags == ()
    rule = {r["key"]: r for r in dr.snapshot()["rules"]}["tp_room"]
    assert rule["counters"]["unknown"] == 1


def test_an_ops_switch_moves_a_rule_to_shadow(_fresh):
    _fresh["refine_tp_room_mode"] = "shadow"
    v = dr.evaluate(_sig(tp_dist=1.0))
    assert v.reject is None and v.flags == ("tp_room",)


def test_a_stored_mode_outside_the_choices_is_refused_not_served(_fresh):
    _fresh["refine_tp_room_mode"] = "ENFORCE!"
    v = dr.evaluate(_sig(tp_dist=1.0))
    assert v.reject is None and v.flags == ("tp_room",)  # the default, shadow
    rule = {r["key"]: r for r in dr.snapshot()["rules"]}["tp_room"]
    assert rule["counters"]["bad_mode"] >= 1


def test_off_evaluates_nothing(_fresh):
    _fresh["refine_tp_room_mode"] = "off"
    v = dr.evaluate(_sig(tp_dist=1.0))
    assert v.reject is None and v.flags == ()


def test_the_blast_radius_cap_degrades_to_shadow_and_says_so(_fresh):
    _fresh["refine_tp_room_mode"] = "enforce"
    rejects = 0
    for _ in range(dr.CAP_WINDOW):
        if dr.evaluate(_sig(tp_dist=1.0)).reject is not None:
            rejects += 1
    rule = {r["key"]: r for r in dr.snapshot()["rules"]}["tp_room"]
    assert rule["counters"].get("cap_degraded", 0) > 0
    assert rejects < dr.CAP_WINDOW
    # and the cap never fires while the window is mostly passes
    dr.reset_for_tests()
    for i in range(dr.CAP_WINDOW):
        dr.evaluate(_sig(tp_dist=1.0 if i % 2 else 2.0))
    rule = {r["key"]: r for r in dr.snapshot()["rules"]}["tp_room"]
    assert rule["counters"].get("cap_degraded", 0) == 0


def test_context_rules_read_their_fields():
    v = dr.evaluate(_sig(setup="FAILED_AUCTION_RECLAIM", side="SHORT", tp_dist=2.0,
                         regime15="TRENDING_UP"))
    assert "far_short_15m_uptrend" in v.flags and v.reject is None
    v = dr.evaluate(_sig(setup="MOVER_TREND_PULLBACK", phase="RANGING | ATR%ile=50 | Vol=NEUTRAL",
                         tp_dist=2.0))
    assert v.flags == ("mvrtp_long_distribution",)
    v = dr.evaluate(_sig(setup="FAILED_AUCTION_RECLAIM", tp_dist=2.0, hour=9))
    assert "far_long_eu_session" in v.flags


def test_every_rule_has_a_valid_default_and_a_tunable():
    reg = rt._build_registry()
    for r in dr.RULES:
        assert r.default_mode in dr.MODES
        t = reg[r.tunable_key]
        assert t.choices == dr.MODES and t.default == r.default_mode
    enforcing = {r.key for r in dr.RULES if r.default_mode == dr.MODE_ENFORCE}
    # None: tp_room's evidence was averaged-down trades, withdrawn 2026-12-24.
    assert enforcing == set()


def test_refine_flags_survive_the_real_serializer(tmp_path):
    path = tmp_path / "perf.json"
    t = PerformanceTracker(storage_path=str(path))
    for sid, flags in (("a", None), ("b", ""), ("c", "tp_room_qcb_short")):
        t.record_outcome(signal_id=sid, channel="360_SCALP", symbol="X", direction="SHORT",
                         entry=100.0, hit_tp=0, hit_sl=False, pnl_pct=0.5,
                         setup_class="QUIET_COMPRESSION_BREAK", refine_flags=flags)
    back = {r.signal_id: r.refine_flags for r in PerformanceTracker(storage_path=str(path))._records}
    assert back == {"a": None, "b": "", "c": "tp_room_qcb_short"}


def test_outcomes_keep_never_asked_apart_from_kept():
    base = dict(setup_class="QUIET_COMPRESSION_BREAK", direction="SHORT", entry=100.0,
                outcome_label="SL_HIT", first_observed_price=100.0, first_observed_stale=False)
    rows = [
        {**base, "pnl_pct": -1.0, "refine_flags": "tp_room_qcb_short"},
        {**base, "pnl_pct": 2.0, "refine_flags": ""},
        {**base, "pnl_pct": 5.0, "refine_flags": None},
    ]
    o = dr.outcomes(rows)["tp_room_qcb_short"]
    assert o["unstamped"] == 1
    assert o["flagged"]["n"] == 1 and o["flagged"]["avg_net_pct_record"] == pytest.approx(-1.07)
    assert o["kept"]["n"] == 1 and o["kept"]["avg_net_pct_at_fill"] == pytest.approx(1.93)


def _call_kwargs(fn_src: str, callee: str) -> list:
    tree = ast.parse(fn_src)
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == callee:
            out.append({k.arg for k in node.keywords})
    return out


def test_both_terminal_writers_carry_the_flags():
    from src import main, trade_monitor
    for mod in (main, trade_monitor):
        calls = _call_kwargs(inspect.getsource(mod), "record_outcome")
        assert calls and all("refine_flags" in kw for kw in calls if "pair_admission" in kw), mod


def test_the_gate_runs_after_staleness_and_before_the_queue():
    from src.scanner import Scanner
    src = inspect.getsource(Scanner._enqueue_signal)
    i_stale = src.index("_v2_dec = _sv2.evaluate(")
    i_ref = src.index("_dr.evaluate(sig)")
    i_put = src.index("signal_queue.put")
    assert i_stale < i_ref < i_put


def test_the_diag_entry_runs_against_a_real_tracker(tmp_path):
    from src import diag_catalog

    t = PerformanceTracker(storage_path=str(tmp_path / "p.json"))
    t.record_outcome(signal_id="a", channel="360_SCALP", symbol="X", direction="LONG",
                     entry=100.0, hit_tp=1, hit_sl=False, pnl_pct=1.0,
                     setup_class="QUIET_COMPRESSION_BREAK", refine_flags="")

    # Written through the same function the scanner's reject sites call. The
    # first cut faked the scanner's ``_suppression_counters`` here, a dict the
    # scanner clears every cycle, so this test passed while production read 0.
    dr.note_gate("dispatch_chase", "MEAN_REVERT")
    dr.note_gate("dispatch_chase", "MEAN_REVERT")
    dr.note_gate("refine_tp_room", "QUIET_COMPRESSION_BREAK")
    dr.note_gate("staleness_v2_evaluated")

    class _Scanner:
        _suppression_counters: dict = {}  # cleared every cycle in production

    class _Engine:
        _performance_tracker = t
        _scanner = _Scanner()

    out = diag_catalog.run("read.dispatch_refinement", _Engine(), {})
    assert out["ok"], out
    res = out["result"]
    assert res["chase_gate"]["rejected_by_setup"] == {"MEAN_REVERT": 2}
    assert res["chase_gate"]["max_frac_in_force"] == pytest.approx(0.35)
    assert res["chase_gate"]["evaluated"] == 1
    rules = {r["key"]: r for r in res["rules"]}
    assert rules["tp_room"]["enqueue_rejected_by_setup"] == {"QUIET_COMPRESSION_BREAK": 1}
    assert res["outcomes"]["tp_room"]["kept"]["n"] == 1
    assert "_rows" not in res
