"""The on/off replay must judge a signal on the past only, and change nothing."""
from __future__ import annotations

import ast
import pathlib
from types import SimpleNamespace

from src import diag_catalog, path_switch as sw
from src.performance_tracker import SignalRecord

DAY = 86400.0
T0 = sw.CHOSEN_AT - 200 * DAY


def _row(opened, pnl, *, setup="A", side="LONG", closed=None, **kw):
    row = {
        "setup_class": setup, "direction": side, "symbol": "X", "entry": 100.0,
        "first_observed_price": 100.0, "pnl_pct": pnl, "outcome_label": "TP1_HIT",
        "dispatch_timestamp": opened,
        "terminal_outcome_timestamp": opened + 600 if closed is None else closed,
    }
    row.update(kw)
    return row


def _all(rows, name="path_14d", part="all", now=sw.CHOSEN_AT):
    return sw.replay(rows, now=now)["variants"][name][part]


def test_a_winning_run_turns_on_and_a_losing_run_turns_off():
    out = _all([_row(T0 + i * 3600, 1.0) for i in range(6)])
    assert (out["on"]["n"], out["off"]["n"], out["no_opinion"]["n"]) == (1, 0, 5)
    out = _all([_row(T0 + i * 3600, -1.0) for i in range(6)])
    assert (out["on"]["n"], out["off"]["n"]) == (0, 1)


def test_a_trade_still_open_at_dispatch_is_not_evidence():
    late = T0 + 100 * 3600
    rows = [_row(T0 + i * 60, 1.0, closed=late) for i in range(6)]
    rows.append(_row(T0 + 3600, 1.0))
    assert _all(rows)["no_opinion"]["n"] == 7
    rows.append(_row(late + 1, 1.0))
    assert _all(rows)["on"]["n"] == 1


def test_evidence_older_than_the_window_is_forgotten():
    rows = [_row(T0 + i * 3600, 1.0) for i in range(6)] + [_row(T0 + 20 * DAY, 1.0)]
    assert _all(rows)["no_opinion"]["n"] == 6  # five warm-up rows and the late one
    assert _all(rows)["on"]["n"] == 1


def test_sides_and_sessions_do_not_share_evidence():
    rows = [_row(T0 + i * 60, 1.0) for i in range(5)]
    rows.append(_row(T0 + 3600, 1.0, side="SHORT"))
    assert _all(rows)["on"]["n"] == 0
    # Same path twelve hours later: known to the path, new to that session.
    rows = [_row(T0 + i * 60, 1.0) for i in range(5)] + [_row(T0 + 12 * 3600, 1.0)]
    assert _all(rows)["on"]["n"] == 1
    assert _all(rows, "path_and_session_14d")["on"]["n"] == 0


def test_forward_holds_only_rows_the_rule_was_not_chosen_on():
    rows = [_row(sw.CHOSEN_AT - 3600 + i * 60, 1.0) for i in range(6)]
    rows.append(_row(sw.CHOSEN_AT + 1, 2.0))
    fwd = _all(rows, part="forward", now=sw.CHOSEN_AT + DAY)
    # Earlier rows still inform the decision; they are not scored here.
    assert fwd["on"] == {"n": 1, "avg_net_pct": 1.93, "total_net_pct": 1.93}


def test_scored_at_the_fill_and_unpriced_rows_are_counted_not_guessed():
    out = sw.replay([
        _row(T0, 2.0, first_observed_price=101.0),
        _row(T0 + 1, 2.0, first_observed_price=0.0),
        _row(None, 2.0, closed=T0),
    ], now=T0 + DAY)
    assert out["scored"] == 1
    assert out["skipped"] == {"undated": 1, "no_fill_price": 1}
    paid = out["variants"]["path_14d"]["all"]["no_opinion"]["avg_net_pct"]
    assert abs(paid - ((102 / 101 - 1) * 100 - sw.FEE_PCT)) < 1e-3


def test_no_interval_from_a_handful_of_days():
    rows = [_row(T0 + i * 3600, 1.0 if i < 12 else -3.0) for i in range(30)]
    out = _all(rows)
    assert out["on"]["n"] and out["off"]["n"]
    assert out["difference_pct"] is not None and out["ci_low"] is None


def test_an_interval_appears_when_both_arms_have_the_days():
    rows = []
    for d in range(60):
        for i in range(6):
            rows.append(_row(T0 + d * DAY + i * 3600, 1.0, setup="WIN"))
            rows.append(_row(T0 + d * DAY + i * 3600, -1.0, setup="LOSE"))
    out = _all(rows)
    assert out["ci_low"] == out["ci_high"] == out["difference_pct"] == 2.0


def test_empty_record():
    out = sw.replay([], now=T0)
    assert out["scored"] == 0 and out["applied"] is False


def test_the_console_entry_runs_on_real_records():
    recs = [
        SignalRecord(
            signal_id=str(i), channel="c", symbol="X", direction="LONG", entry=100.0,
            hit_tp=1, hit_sl=False, pnl_pct=1.0, confidence=70.0, setup_class="A",
            outcome_label="TP1_HIT", first_observed_price=100.0,
            dispatch_timestamp=T0 + i * 60, terminal_outcome_timestamp=T0 + i * 60 + 30,
        ) for i in range(6)
    ]
    engine = SimpleNamespace(_performance_tracker=SimpleNamespace(_records=recs))
    out = diag_catalog.run("read.path_switch", engine, {})
    assert out["ok"], out
    assert out["result"]["variants"]["path_14d"]["all"]["on"]["n"] == 1
    assert "_rows" not in out["result"]


def test_nothing_on_the_signal_path_reads_it():
    """A replay chosen on this data must not reach emission by accident."""
    root = pathlib.Path(sw.__file__).parent
    users = set()
    for f in root.rglob("*.py"):
        for node in ast.walk(ast.parse(f.read_text())):
            names = []
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""] + [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            if any(n.split(".")[-1] == "path_switch" for n in names):
                users.add(f.name)
    assert users == {"diag_catalog.py"}
