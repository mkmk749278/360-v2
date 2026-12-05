"""Dark forward walk of analyst setups (spec step 4, 2026-11-20)."""
from __future__ import annotations

import json
import sqlite3

from src import analyst_walk as W
from src import diag_catalog
from src.historical_data import HistoricalDataStore

T0 = 1_800_000_000.0  # submit time; bars open at T0, T0+300, ...


def _bucket(bars):
    """bars: list of (open, high, low, close) starting at T0, 5m apart."""
    st = HistoricalDataStore()
    for i, (o, h, lo, c) in enumerate(bars):
        st.update_candle("X", "5m", {"open": o, "high": h, "low": lo, "close": c,
                                     "volume": 1.0, "open_time": (T0 + 300 * i) * 1000})
    return st.candles["X"]["5m"]


def _setup(side="long", entries=((99.0, 1.0),), stop=97.0, target=103.0, expiry_h=4):
    return {"setup_id": "p:0", "side": side, "stop_price": stop,
            "entries_json": json.dumps([{"id": f"e{i}", "price": p, "weight": w}
                                        for i, (p, w) in enumerate(entries)]),
            "targets_json": json.dumps([{"id": "t", "price": target}]),
            "submitted_at": T0, "expires_at": T0 + expiry_h * 3600}


NOW = T0 + 100 * 300


def test_limit_fills_then_hits_target_net_of_fees():
    cd = _bucket([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2), (99.5, 103.5, 99.4, 103)])
    r = W.walk_setup(_setup(), cd, NOW)["analyst"]
    assert r["status"] == "resolved" and r["exit_reason"] == "target" and r["entry"] == 99.0
    assert abs(r["net_pct"] - ((103 - 99) / 99 * 100 - W.ROUND_TRIP_PCT)) < 1e-3


def test_stop_first_on_an_ambiguous_bar():
    cd = _bucket([(100, 100, 98.9, 99.5), (99.5, 104, 96, 100)])
    assert W.walk_setup(_setup(), cd, NOW)["analyst"]["exit_reason"] == "stop"


def test_a_target_on_the_limit_fill_bar_is_not_booked():
    # One bar reaches both 99 (fill) and 103 (target): ordering unknown.
    cd = _bucket([(100, 103.5, 98.9, 100), (100, 100.5, 99.5, 100)])
    r = W.walk_setup(_setup(), cd, NOW)["analyst"]
    assert r["status"] == "open"


def test_unfilled_limit_is_scored_at_market_and_flagged():
    bars = [(100, 101, 99.5, 100.5)] * (4 * 12 + 1) + [(100.5, 103.5, 100, 103)]
    r = W.walk_setup(_setup(expiry_h=4), _bucket(bars), NOW)
    assert r["analyst"]["unfilled"] == 1 and r["analyst"]["reason"] == "scored_at_market"
    assert r["analyst"]["net_pct"] == r["market"]["net_pct"]


def test_unfilled_inside_the_window_waits_rather_than_scoring():
    cd = _bucket([(100, 101, 99.5, 100.5)] * 3)
    assert W.walk_setup(_setup(), cd, NOW)["analyst"]["status"] == "open"


def test_tranches_weight_only_what_filled():
    cd = _bucket([(100, 100, 98.9, 99.5), (99.5, 100, 99.2, 99.8)])
    r = W.walk_setup(_setup(entries=((99.0, 0.4), (98.0, 0.6))), cd, NOW)["tranche"]
    assert r["filled_frac"] == 0.4 and r["entry"] == 99.0


def test_history_that_rolled_off_is_insufficient_not_walked():
    st = HistoricalDataStore()
    st.update_candle("X", "5m", {"open": 1, "high": 1, "low": 1, "close": 1, "volume": 1,
                                 "open_time": (T0 + 3600) * 1000})
    r = W.walk_setup(_setup(), st.candles["X"]["5m"], NOW)
    assert r["market"] == {"status": "insufficient", "reason": "history_rolled_off"}


def test_short_side_mirrors():
    cd = _bucket([(100, 101.1, 99.5, 101), (101, 101.2, 96.8, 97)])
    r = W.walk_setup(_setup(side="short", entries=((101.0, 1.0),), stop=103, target=97),
                     cd, NOW)["analyst"]
    assert r["exit_reason"] == "target" and r["gross_pct"] > 0


def test_step_and_summary_over_the_real_ledger(tmp_path, monkeypatch):
    from src import analyst_plan as P
    led = P.Ledger(str(tmp_path / "plans.sqlite"))
    monkeypatch.setattr(P, "_ledger", led)
    con = led._connect()
    s = _setup()
    with con:
        con.execute("INSERT INTO plans (plan_id, submitted_at, bias) VALUES ('p',?, 'risk_on')", (T0,))
        con.execute(
            "INSERT INTO setups (setup_id, plan_id, idx, symbol, side, status, entries_json,"
            " stop_price, targets_json, expires_at, submitted_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            ("p:0", "p", 0, "X", "long", "accepted", s["entries_json"], 97.0,
             s["targets_json"], s["expires_at"], T0))
    con.close()
    st = HistoricalDataStore()
    for i, b in enumerate([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2),
                           (99.5, 103.5, 99.4, 103)]):
        st.update_candle("X", "5m", {"open": b[0], "high": b[1], "low": b[2], "close": b[3],
                                     "volume": 1, "open_time": (T0 + 300 * i) * 1000})
    eng = type("E", (), {"data_store": st})()
    assert W.step(eng, now=NOW)["setups"] == 1
    out = diag_catalog.run("read.analyst_outcomes", eng, {})
    assert out["ok"], out
    by = out["result"]["by_arm"]
    assert by["analyst"]["n"] == 1 and by["none"]["avg_net_pct"] == 0.0
    assert out["result"]["arms_not_built"] == []  # existing_signals: a window comparison now
    assert by["fixed_rule"]["insufficient"] == 1  # a row with no stamped menu
    # Resolved on every arm → not walked again.
    # Settled on every arm → not walked again. Here the ladder's runner (no TP2
    # in this fixture) is still riding to the horizon, so the setup is owed one.
    assert W.step(eng, now=NOW)["setups"] == 0 or by["market"]["open"] or by["ladder"]["open"]


def test_cadence_probe(tmp_path):
    p = str(tmp_path / "x.sqlite")
    assert W.health(path=p)[0] is True
    from src import analyst_plan as P
    led = P.Ledger(p)
    con = led._connect()
    with con:
        con.execute("INSERT INTO plans (plan_id, submitted_at) VALUES ('a', ?)", (T0,))
    con.close()
    assert W.health(now=T0 + 1800, path=p)[0] is True
    ok, msg = W.health(now=T0 + 3 * 3600, path=p)
    assert not ok and "missed" in msg
    assert W.health(now=T0 + 72 * 3600, path=p)[0] is True
    sqlite3.connect(p).close()


# ── fixed-rule arm (2026-11-20) ───────────────────────────────────────────

MENU = [  # price 100, ATR 1.0
    {"id": "a", "price": 99.0, "side": "below", "distance_atr": -1.0, "score": 70},
    {"id": "b", "price": 99.6, "side": "below", "distance_atr": -0.4, "score": 40},
    {"id": "c", "price": 97.9, "side": "below", "distance_atr": -2.1, "score": 60},
    {"id": "d", "price": 103.0, "side": "above", "distance_atr": 3.0, "score": 80},
    {"id": "e", "price": 100.1, "side": "above", "distance_atr": 0.1, "score": 90},
]


def test_fixed_rule_picks_levels_mechanically():
    lv, why = W.fixed_rule_levels(MENU, 100.0, 1.0, "long")
    # entry: best score within 1.5 ATR below (a, 70); stop: nearest level beyond
    # a giving 0.8-2.5 ATR (c: 99-97.8=1.2); target: best score clearing the
    # cost floor (e at +1.1% beats d's score? e=90 but 1.1% >= 0.21% → e).
    assert why == "" and lv["entry"] == 99.0 and abs(lv["stop"] - 97.8) < 1e-9
    assert lv["target"] == 100.1


def test_fixed_rule_without_a_valid_stop_is_no_setup():
    menu = [m for m in MENU if m["id"] != "c"]
    assert W.fixed_rule_levels(menu, 100.0, 1.0, "long") == (None, "no_stop_level")


def test_fixed_rule_arm_scores_zero_when_no_setup_and_flags_why():
    s = _setup()
    s.update(menu_json=json.dumps([m for m in MENU if m["id"] != "c"]),
             price_at_submit=100.0, atr_1h=1.0)
    r = W.walk_setup(s, _bucket([(100, 100.5, 99.5, 100)]), NOW)["fixed_rule"]
    assert r == {"status": "resolved", "gross_pct": 0.0, "net_pct": 0.0, "fees_pct": 0.0,
                 "exit_reason": "no_rule_setup", "reason": "no_stop_level"}


def test_fixed_rule_arm_walks_its_own_geometry():
    s = _setup()
    s.update(menu_json=json.dumps(MENU), price_at_submit=100.0, atr_1h=1.0)
    cd = _bucket([(100, 100.5, 98.9, 99.5), (99.5, 100.2, 99.4, 100.1)])
    r = W.walk_setup(s, cd, NOW)["fixed_rule"]
    assert r["entry"] == 99.0 and r["exit_reason"] == "target" and r["exit"] == 100.1


def test_a_row_stamped_before_the_menu_is_insufficient_not_guessed():
    r = W.walk_setup(_setup(), _bucket([(100, 100.5, 99.5, 100)]), NOW)["fixed_rule"]
    assert r == {"status": "insufficient", "reason": "no_menu_stamped"}


def test_menu_is_stamped_at_submit_and_old_ledgers_migrate(tmp_path):
    import sqlite3 as _sq

    from src import analyst_plan as P
    p = tmp_path / "old.sqlite"
    con = _sq.connect(p)
    con.executescript(P._SCHEMA.replace(",\n    menu_json     TEXT", ""))
    con.close()
    con = P.Ledger(str(p))._connect()
    assert "menu_json" in {r[1] for r in con.execute("PRAGMA table_info(setups)")}
    con.close()


# ── the feed: setups read as signals (2026-11-22) ─────────────────────────


def _ledger_with(tmp_path, monkeypatch, rows):
    """rows: (setup_id, side, entries, stop, targets) — all accepted, symbol X."""
    from src import analyst_plan as P
    led = P.Ledger(str(tmp_path / "plans.sqlite"))
    monkeypatch.setattr(P, "_ledger", led)
    con = led._connect()
    with con:
        con.execute("INSERT INTO plans (plan_id, submitted_at, bias, notes) "
                    "VALUES ('p', ?, 'neutral', 'n')", (T0,))
        for i, (sid, side, entries, stop, targets) in enumerate(rows):
            con.execute(
                "INSERT INTO setups (setup_id, plan_id, idx, symbol, side, status,"
                " entries_json, stop_price, targets_json, expires_at, submitted_at,"
                " scenario, p_target) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (sid, "p", i, "X", side, "accepted",
                 json.dumps([{"id": "e", "price": p, "weight": w} for p, w in entries]),
                 stop, json.dumps([{"id": "t", "price": t} for t in targets]),
                 T0 + 4 * 3600, T0, "primary", 0.4))
        con.execute(
            "INSERT INTO setups (setup_id, plan_id, idx, symbol, side, status, reason,"
            " submitted_at) VALUES ('p:rej','p',9,'X','long','rejected','geometry',?)", (T0,))
    con.close()
    return led


def test_feed_reads_each_setup_as_a_signal(tmp_path, monkeypatch):
    _ledger_with(tmp_path, monkeypatch, [
        ("p:0", "long", [(99.0, 1.0)], 97.0, [103.0, 105.0]),   # fills, hits TP1
        ("p:1", "long", [(90.0, 1.0)], 88.0, [95.0]),            # never reached
    ])
    st = HistoricalDataStore()
    for i, b in enumerate([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2),
                           (99.5, 103.5, 99.4, 103)]):
        st.update_candle("X", "5m", {"open": b[0], "high": b[1], "low": b[2], "close": b[3],
                                     "volume": 1, "open_time": (T0 + 300 * i) * 1000})
    eng = type("E", (), {"data_store": st})()
    W.step(eng, now=NOW)
    out = diag_catalog.run("read.analyst_feed", eng, {"limit": 10})
    assert out["ok"], out
    res = out["result"]
    by = {r["setup_id"]: r for r in res["rows"]}
    assert set(by) == {"p:0", "p:1"}, "rejected setups are not signals"
    hit = by["p:0"]
    assert hit["state"] == "tp_hit" and hit["targets"] == [103.0, 105.0]
    assert hit["rr_tp1"] == 2.0 and hit["analyst"]["net_pct"] > 0
    assert hit["market"] is not None and hit["fixed_rule"] is not None
    # Inside its window an unreached limit is pending — never a fill.
    assert by["p:1"]["state"] == "pending"
    assert res["counts"]["tp_hit"] == 1 and res["counts"]["pending"] == 1
    assert set(res["counts"]) == set(W.FEED_STATES)


def test_feed_states_are_a_closed_set():
    cases = [
        (None, "not_walked"),
        ({"status": "insufficient"}, "insufficient"),
        ({"status": "open", "reason": "awaiting_fill"}, "pending"),
        ({"status": "open", "entry": 1.0}, "active"),
        ({"status": "open", "reason": "no_bars_yet"}, "waiting_data"),
        ({"status": "resolved", "unfilled": 1, "exit_reason": "target"}, "not_filled"),
        ({"status": "open", "unfilled": 1}, "not_filled"),
        ({"status": "resolved", "exit_reason": "target"}, "tp_hit"),
        ({"status": "resolved", "exit_reason": "stop"}, "sl_hit"),
        ({"status": "resolved", "exit_reason": "horizon"}, "time_exit"),
    ]
    for w, want in cases:
        assert W._feed_state(w) == want, (w, want)
        assert want in W.FEED_STATES


def test_feed_without_a_ledger_says_so(tmp_path):
    out = W.feed(path=str(tmp_path / "none.sqlite"))
    assert out == {"readable": False, "reason": "no_ledger_yet", "rows": []}


def test_summary_splits_by_setup_type_and_bias_with_controls_on_the_same_rows(
        tmp_path, monkeypatch):
    """by_setup / by_bias come off the real ledger and catalog, one cell per
    (archetype, side) and (bias, side); an unfilled limit counts as posted and
    earns 0.00%, and the market arm is reported over the same setups."""
    led = _ledger_with(tmp_path, monkeypatch, [
        ("p:0", "long", [(99.0, 1.0)], 97.0, [103.0, 105.0]),   # fills, hits TP1
        ("p:1", "short", [(110.0, 1.0)], 112.0, [105.0]),        # never reached
    ])
    con = led._connect()
    with con:
        con.execute("UPDATE setups SET archetype='level_reclaim', expires_at=? WHERE setup_id='p:0'",
                    (T0 + 600,))
        con.execute("UPDATE setups SET archetype='range_fade', expires_at=? WHERE setup_id='p:1'",
                    (T0 + 600,))
    con.close()
    st = HistoricalDataStore()
    for i, b in enumerate([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2),
                           (99.5, 103.5, 99.4, 103)]):
        st.update_candle("X", "5m", {"open": b[0], "high": b[1], "low": b[2], "close": b[3],
                                     "volume": 1, "open_time": (T0 + 300 * i) * 1000})
    eng = type("E", (), {"data_store": st})()
    W.step(eng, now=NOW)
    res = diag_catalog.run("read.analyst_outcomes", eng, {})["result"]
    bs = res["by_setup"]
    assert set(bs) == {"level_reclaim|long", "range_fade|short"}
    win = bs["level_reclaim|long"]
    assert win["analyst"]["n"] == 1 and win["analyst"]["avg_net_pct"] > 0
    assert win["analyst_fill_rate"] == 1.0 and win["analyst_filled_exits"] == {"target": 1}
    assert win["thin"] is True and "market" in win and "fixed_rule" in win
    miss = bs["range_fade|short"]
    assert miss["analyst"]["avg_net_pct"] == 0.0, "an unfilled limit earns 0.00%"
    assert miss["analyst_fill_rate"] == 0.0 and miss["analyst_filled_avg_net_pct"] is None
    assert set(res["by_bias"]) == {"neutral|long", "neutral|short"}


def test_summary_splits_by_prompt_version_and_keeps_unstamped_apart(
        tmp_path, monkeypatch):
    """A prompt change on the one hourly task is a new population (owner,
    2026-12-01: replace the prompt rather than run a second agent). Each
    version gets its own analyst result with the controls on the same setups;
    a plan with no version is 'unstamped', never folded into a named one."""
    led = _ledger_with(tmp_path, monkeypatch, [
        ("p:0", "long", [(99.0, 1.0)], 97.0, [103.0, 105.0]),   # fills, hits TP1
        ("p:1", "short", [(110.0, 1.0)], 112.0, [105.0]),        # never reached
    ])
    con = led._connect()
    with con:
        con.execute("INSERT INTO plans (plan_id, submitted_at, bias, notes, prompt_version) "
                    "VALUES ('q', ?, 'neutral', 'n', 'v4-test')", (T0,))
        con.execute("UPDATE setups SET plan_id='q' WHERE setup_id='p:1'")
        con.execute("UPDATE setups SET expires_at=? WHERE status='accepted'", (T0 + 600,))
    con.close()
    st = HistoricalDataStore()
    for i, b in enumerate([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2),
                           (99.5, 103.5, 99.4, 103)]):
        st.update_candle("X", "5m", {"open": b[0], "high": b[1], "low": b[2], "close": b[3],
                                     "volume": 1, "open_time": (T0 + 300 * i) * 1000})
    eng = type("E", (), {"data_store": st})()
    W.step(eng, now=NOW)
    res = diag_catalog.run("read.analyst_outcomes", eng, {})["result"]
    bv = res["by_prompt_version"]
    assert set(bv) == {W.UNSTAMPED_VERSION, "v4-test"}
    old, new = bv[W.UNSTAMPED_VERSION], bv["v4-test"]
    assert old["analyst"]["n"] == 1 and old["analyst"]["avg_net_pct"] > 0
    assert new["analyst"]["n"] == 1 and new["analyst"]["avg_net_pct"] == 0.0
    for cell in (old, new):
        assert set(W.SPLIT_ARMS) <= set(cell)
        assert cell["thin"] is True and cell["n_days"] == 1
        assert cell["analyst"]["day_clustered"]["reason"].startswith("fewer than")
    plans = led.recent(5)["plans"]
    assert {p["prompt_version"] for p in plans} == {None, "v4-test"}


def test_prompt_version_keeps_size_zero_passes_out_of_the_arms(
        tmp_path, monkeypatch):
    """v3.2 and v4 log rejected setups at size 0. The per-version result is
    what the v4 decision reads, so a pass that wins must not lift it: v4's
    first day read +0.01% pooled while its trades averaged -1.31% (2026-12-04).
    Passes are published apart; a setup with no size (pre-v3.2) is a trade."""
    led = _ledger_with(tmp_path, monkeypatch, [
        ("p:0", "long", [(99.0, 1.0)], 97.0, [103.0, 105.0]),   # fills, hits TP1
        ("p:1", "short", [(110.0, 1.0)], 112.0, [105.0]),        # never reached
    ])
    con = led._connect()
    with con:
        con.execute("INSERT INTO plans (plan_id, submitted_at, bias, notes, prompt_version) "
                    "VALUES ('q', ?, 'neutral', 'n', 'v4-test')", (T0,))
        con.execute("UPDATE setups SET plan_id='q'")
        con.execute("UPDATE setups SET size=0 WHERE setup_id='p:0'")   # the winner is a pass
        con.execute("UPDATE setups SET size=0.5 WHERE setup_id='p:1'")
        con.execute("UPDATE setups SET archetype='level_reclaim' WHERE setup_id='p:0'")
        con.execute("UPDATE setups SET archetype='range_fade' WHERE setup_id='p:1'")
        con.execute("UPDATE setups SET expires_at=? WHERE status='accepted'", (T0 + 600,))
    con.close()
    st = HistoricalDataStore()
    for i, b in enumerate([(100, 100.5, 99.5, 100), (100, 100, 98.8, 99.2),
                           (99.5, 103.5, 99.4, 103)]):
        st.update_candle("X", "5m", {"open": b[0], "high": b[1], "low": b[2], "close": b[3],
                                     "volume": 1, "open_time": (T0 + 300 * i) * 1000})
    eng = type("E", (), {"data_store": st})()
    W.step(eng, now=NOW)
    res = diag_catalog.run("read.analyst_outcomes", eng, {})["result"]
    cell = res["by_prompt_version"]["v4-test"]
    assert cell["analyst"]["n"] == 1 and cell["analyst"]["avg_net_pct"] == 0.0, \
        "only the sized trade (an unfilled limit, 0.00%) is in the arm"
    assert cell["passed"]["n"] == 1 and cell["passed"]["analyst"]["avg_net_pct"] > 0
    assert set(W.SPLIT_ARMS) <= set(cell["passed"])
    assert cell["thin"] is True
    # The per-type scorecard follows the same split, and counts distinct moves.
    assert set(cell["by_setup"]) == {"range_fade|short"}
    passed_types = cell["passed"]["by_setup"]
    assert set(passed_types) == {"level_reclaim|long"}
    assert passed_types["level_reclaim|long"]["n_moves"] == 1
    assert passed_types["level_reclaim|long"]["analyst"]["avg_net_pct"] > 0


def _row(sid, arm, net, *, status="resolved", v="v5-test", size=0.0, day=0,
         arch="breakout_retest", side="short"):
    return {"setup_id": sid, "arm": arm, "status": status, "net_pct": net,
            "exit_reason": "target" if net is not None else None, "unfilled": 0,
            "filled_frac": 1.0, "s_prompt_version": v, "s_size": size,
            "s_submitted_at": T0 + day * 86400, "s_archetype": arch, "s_side": side,
            "s_symbol": "X" + sid, "s_entries": "[]"}


def test_per_version_arms_are_on_the_same_setups_and_paired():
    """v5's first day read analyst n=59 against market n=73 on the scouts
    (2026-12-05): the market arm enters at submit and resolves before a resting
    limit does, so it held setups the analyst arm did not yet, while every
    docstring said "on the same setups". A control row whose analyst arm is
    still open is held back until it resolves, and the paired delta is taken
    setup by setup."""
    rows = [
        _row("a", "analyst", 1.0), _row("a", "market", 0.5), _row("a", "fixed_rule", -1.0),
        _row("b", "analyst", -1.0, day=1), _row("b", "market", -2.0, day=1),
        _row("b", "fixed_rule", -1.0, day=1),
        # The analyst's limit is still resting; the market arm already hit +9%.
        _row("c", "analyst", None, status="open"), _row("c", "market", 9.0),
        _row("c", "fixed_rule", 9.0),
    ]
    cell = W.by_prompt_version(rows)["v5-test"]["passed"]
    assert cell["analyst"]["n"] == cell["market"]["n"] == cell["fixed_rule"]["n"] == 2, \
        "the open setup's controls must not be in the comparison"
    assert cell["market"]["avg_net_pct"] == -0.75
    assert cell["analyst_open"] == 1
    p = cell["paired"]
    assert p["n"] == 2 and p["n_days"] == 2 and p["vs"] == "market"
    assert p["delta_avg_pct"] == 0.75 and p["analyst_better_share"] == 1.0
    assert p["delta_day_clustered"]["reason"].startswith("fewer than")
    t = cell["by_setup"]["breakout_retest|short"]
    assert t["paired"]["n"] == 2 and t["market"]["n"] == 2
    # Reverting same_setups would put c's +9% in the market arm.
    kept, held = W.same_setups(rows)
    assert {r["setup_id"] for r in kept} == {"a", "b"} and held == 2


def test_by_setup_cells_compare_the_same_setups_too():
    rows = [_row("a", "analyst", 1.0), _row("a", "market", 0.5),
            _row("c", "analyst", None, status="open"), _row("c", "market", 9.0)]
    cell = W._by_setup(rows, W._cell("s_archetype", "s_side"))["breakout_retest|short"]
    assert cell["analyst"]["n"] == cell["market"]["n"] == 1
    assert cell["market"]["avg_net_pct"] == 0.5


def test_promotion_publishes_each_condition_and_undecided_is_none():
    """v5 §3A. No interval yet (fewer than 5 days) is None, never False."""
    rows = []
    for i in range(22):
        rows += [_row(f"s{i}", "analyst", 1.0, day=i % 3),
                 _row(f"s{i}", "market", 0.2, day=i % 3)]
    t = W.by_prompt_version(rows)["v5-test"]["passed"]["by_setup"]["breakout_retest|short"]
    pr = t["promotion"]
    assert pr["conditions"]["moves_at_least_20"] is True
    assert pr["conditions"]["analyst_above_zero"] is True
    assert pr["conditions"]["analyst_above_market"] is True
    assert pr["conditions"]["ci_low_above_zero"] is None
    assert pr["promoted"] is False
    rows5 = [dict(r, s_submitted_at=T0 + (int(r["setup_id"][1:]) % 5) * 86400) for r in rows]
    pr5 = W.by_prompt_version(rows5)["v5-test"]["passed"]["by_setup"][
        "breakout_retest|short"]["promotion"]
    assert pr5["conditions"]["ci_low_above_zero"] is True and pr5["promoted"] is True


def test_a_version_with_only_open_setups_still_appears():
    cell = W.by_prompt_version([_row("z", "analyst", None, status="open", v="v6")])["v6"]
    assert cell["analyst"]["n"] == 0 and cell["passed"]["analyst_open"] == 1
    assert cell["passed"]["paired"] == {"n": 0, "vs": "market"}
