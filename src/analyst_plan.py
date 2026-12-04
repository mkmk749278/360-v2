"""Analyst plan: schema, validator and ledger — spec step 3 (2026-11-19).

The analyst plans; the engine executes. A plan names levels **by id** from the
engine's own menu (``analyst_snapshot.level_menu``) and never carries a price.
This module resolves those ids against the **current** menu, applies the
spec's checks in order, and records every setup — accepted or rejected, with
its reason — in a SQLite ledger.

Nothing here places, sizes, moves or cancels anything, and nothing reads this
ledger on the money path. Step 4 forward-walks the accepted setups (dark); a
limit-order executor is step 6 and needs owner sign-off.

Validator order (spec §3, step 3), first failure wins and is named:

1. ``schema``           — shape, closed sets, counts
2. ``admission``        — ``crypto_perp_admission`` (fail-closed)
3. ``not_in_universe`` / ``snapshot_unreadable`` / ``data_stale``
4. ``unknown_level``    — every id must be in the CURRENT menu
5. ``geometry``         — stop on the loss side of every entry, targets on the
                          profit side, ordered
6. ``stop_distance``    — stop (level ∓ ATR buffer) within
                          [STOP_MIN_ATR, STOP_MAX_ATR] × 1h-ATR of the
                          weighted entry
7. ``cost_floor``       — first target must clear COST_FLOOR_MULT × round trip
8. ``caps``             — one setup per symbol per plan, MAX_SETUPS sized
                          setups plus MAX_SCOUTS size-0 ones per plan
9. ``unlock_veto``      — a LONG inside an insider-unlock window

Macro is **not** a veto here because no macro feed is wired; every plan is
stamped ``macro: unknown`` rather than "no events".
"""
from __future__ import annotations

import json
import os
import re
import sqlite3
import threading
import time
import uuid
from typing import Any, Dict, List, Optional, Tuple

from src.utils import get_logger

log = get_logger("analyst_plan")

DEFAULT_PATH = "data/analyst_plans_v1.sqlite"
PLAN_SCHEMA = 1

ARCHETYPES = ("level_reclaim", "breakout_retest", "range_fade",
              "trend_pullback", "sweep_reversal")
SIDES = ("long", "short")
BIASES = ("risk_on", "risk_off", "neutral", "stand_aside")

MAX_SETUPS = 5
#: Size-0 setups a plan may carry on top of MAX_SETUPS (2026-12-04, prompt
#: v5). A scout is a move the analyst logs without taking, so it can be
#: walked and graded by type; only types that earn it become trades. Scouts
#: were held to the same 5 as trades, which made "log every credible move"
#: impossible. Still one setup per symbol per plan.
MAX_SCOUTS = 15
#: How a setup enters (Phase 2, 2026-11-28). ``pullback`` is the resting limit
#: every setup used before; ``immediate`` enters at market at submit; ``watch``
#: waits for price to reach a zone and enters only on a confirming close.
ENTRY_TYPES = ("pullback", "immediate", "watch")
#: The closed vocabulary a watch may use. Anything else is a schema reject:
#: a condition the walk cannot evaluate must never be guessed at.
WATCH_CONFIRM_RULES = ("close_beyond_zone", "rejection_wick")
WATCH_CANCEL_RULES = ("close_through", "btc_beyond")
WATCH_TFS = ("5m", "15m")
MAX_WATCH_CANCELS = 3
MAX_PLANS_PER_HOUR = 6
EXPIRY_HOURS = (1, 24)
#: Stop is placed this many 1h-ATRs beyond its level (beyond structure).
STOP_BUFFER_ATR = 0.1
STOP_MIN_ATR, STOP_MAX_ATR = 0.8, 2.5
#: Binance USD-M maker in + taker out, the figure /track-record uses.
ROUND_TRIP_COST_PCT = 0.07
COST_FLOOR_MULT = 3.0
#: Menu depth used to resolve ids. Wider than what the analyst is shown, so a
#: level that slid from 4th to 5th between read and submit still resolves.
MENU_DEPTH = 12
#: How far beyond the 7-day traded range an analyst-named TARGET may sit.
TARGET_RANGE_ATR = 3.0
_SYMBOL_RE = re.compile(r"^[A-Z0-9]{2,20}USDT$")
_TEXT_MAX = 500

_lock = threading.Lock()

_SCHEMA = """
CREATE TABLE IF NOT EXISTS plans (
    plan_id      TEXT PRIMARY KEY,
    submitted_at REAL NOT NULL,
    source       TEXT,
    bias         TEXT,
    notes        TEXT,
    n_setups     INTEGER,
    n_accepted   INTEGER,
    macro        TEXT,
    plan_schema  INTEGER,
    raw_json     TEXT,
    prompt_version TEXT,
    forecast_json TEXT,
    btc_at_submit REAL,
    forecast_scored_json TEXT
);
CREATE TABLE IF NOT EXISTS setups (
    setup_id      TEXT PRIMARY KEY,
    plan_id       TEXT NOT NULL,
    idx           INTEGER NOT NULL,
    symbol        TEXT,
    side          TEXT,
    archetype     TEXT,
    status        TEXT NOT NULL,
    reason        TEXT,
    detail        TEXT,
    price_at_submit REAL,
    atr_1h        REAL,
    entries_json  TEXT,
    stop_level_price REAL,
    stop_price    REAL,
    targets_json  TEXT,
    stop_atr      REAL,
    tp1_pct       REAL,
    invalidation  TEXT,
    expires_at    REAL,
    submitted_at  REAL NOT NULL,
    menu_json     TEXT,
    scenario      TEXT,
    p_target      REAL,
    p_stop        REAL,
    plan_mode     TEXT,
    pos_in_7d     REAL,
    entry_dist_atr REAL,
    book_same_side INTEGER,
    book_opposite_side INTEGER,
    entry_type    TEXT,
    watch_json    TEXT,
    size          REAL
);
CREATE INDEX IF NOT EXISTS setups_plan ON setups(plan_id);
CREATE INDEX IF NOT EXISTS setups_time ON setups(submitted_at);
"""


class Reject(Exception):
    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(f"{reason}: {detail}")
        self.reason, self.detail = reason, detail


# ── schema ────────────────────────────────────────────────────────────────


def _text(v: Any) -> str:
    return str(v or "")[:_TEXT_MAX]


def parse_plan(raw: Any) -> Dict[str, Any]:
    """Whole-plan shape. A bad plan is rejected entirely; a bad SETUP is
    rejected alone (see ``_parse_setup``)."""
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except ValueError as exc:
            raise Reject("schema", f"plan is not JSON: {exc}") from None
    if not isinstance(raw, dict):
        raise Reject("schema", "plan must be an object")
    bias = raw.get("bias")
    if bias not in BIASES:
        raise Reject("schema", f"bias must be one of {BIASES}")
    setups = raw.get("setups", [])
    if not isinstance(setups, list):
        raise Reject("schema", "setups must be a list")
    scouts = sum(1 for x in setups if isinstance(x, dict) and _is_zero_size(x.get("size")))
    if len(setups) - scouts > MAX_SETUPS:
        raise Reject("caps", f"{len(setups) - scouts} sized setups > MAX_SETUPS {MAX_SETUPS}")
    if scouts > MAX_SCOUTS:
        raise Reject("caps", f"{scouts} size-0 setups > MAX_SCOUTS {MAX_SCOUTS}")
    pv = raw.get("prompt_version")
    from src import analyst_pair_book

    pair_notes, notes_dropped = analyst_pair_book.parse_notes(raw.get("pair_notes"))
    from src import analyst_judgement

    forecast, forecast_dropped = analyst_judgement.parse_forecast(raw.get("forecast"))
    return {"bias": bias, "notes": _text(raw.get("notes")), "setups": setups,
            "pair_notes": pair_notes, "pair_notes_dropped": notes_dropped,
            "forecast": forecast, "forecast_dropped": forecast_dropped,
            # Which prompt produced the plan, so a prompt change splits the
            # population instead of silently redefining it.
            "prompt_version": str(pv)[:40] if pv is not None else None}


def _is_zero_size(v: Any) -> bool:
    """An explicit size 0 (a scout or a logged pass). ``None`` is a trade."""
    return (not isinstance(v, bool) and isinstance(v, (int, float))
            and float(v) == 0.0)


def _parse_setup(s: Any) -> Dict[str, Any]:
    if not isinstance(s, dict):
        raise Reject("schema", "setup must be an object")
    sym = str(s.get("symbol") or "").upper()
    if not _SYMBOL_RE.match(sym):
        raise Reject("schema", "symbol must look like XXXUSDT")
    if s.get("side") not in SIDES:
        raise Reject("schema", f"side must be one of {SIDES}")
    if s.get("archetype") not in ARCHETYPES:
        raise Reject("schema", f"archetype must be one of {ARCHETYPES}")
    # Two ways to name a price (plan v2, 2026-11-20): a level id from the menu,
    # or the analyst's OWN price from its own chart read. Prices are carried as
    # "px:<price>" ids so the rest of the path is one path; _check validates them
    # against the real recent range so an invented price cannot pass.
    entry_type = s.get("entry_type", "pullback")
    if entry_type not in ENTRY_TYPES:
        raise Reject("schema", f"entry_type must be one of {ENTRY_TYPES}")
    watch = _parse_watch(s.get("watch"), s["side"]) if entry_type == "watch" else None
    if entry_type != "watch" and s.get("watch") is not None:
        raise Reject("schema", "watch is only for entry_type 'watch'")
    if entry_type in ("immediate", "watch"):
        # The entry is not a resting price: market at submit, or the confirming
        # close inside the zone. A placeholder keeps the rest of the path one
        # path; _check resolves it (market price, or the zone's middle) and
        # checks the geometry against it.
        s = dict(s, entry_prices=None, entry_level_ids=[
            "mkt" if entry_type == "immediate"
            else f"px:{(watch['zone'][0] + watch['zone'][1]) / 2.0!r}"],
            tranche_weights=[1.0])
    if s.get("entry_prices") is not None or "stop_price" in s or "target_prices" in s:
        def _px(v: Any, what: str) -> str:
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v <= 0:
                raise Reject("schema", f"{what} must be positive numbers")
            return f"px:{float(v)!r}"
        ep, tp = s.get("entry_prices"), s.get("target_prices")
        if entry_type == "pullback" and (not isinstance(ep, list) or not 1 <= len(ep) <= 2):
            raise Reject("schema", "entry_prices: one or two prices")
        if not isinstance(tp, list) or not 1 <= len(tp) <= 3:
            raise Reject("schema", "target_prices: one to three prices")
        if entry_type == "pullback":
            s = dict(s, entry_level_ids=[_px(v, "entry_prices") for v in ep])
        s = dict(s, stop_level_id=_px(s.get("stop_price"), "stop_price"),
                 target_level_ids=[_px(v, "target_prices") for v in tp])
    entries = s.get("entry_level_ids")
    if not isinstance(entries, list) or not 1 <= len(entries) <= 2:
        raise Reject("schema", "entry_level_ids: one or two level ids")
    weights = s.get("tranche_weights") or ([1.0] if len(entries) == 1 else [0.4, 0.6])
    if (not isinstance(weights, list) or len(weights) != len(entries)
            or any(not isinstance(w, (int, float)) or w <= 0 for w in weights)
            or abs(sum(weights) - 1.0) > 1e-6):
        raise Reject("schema", "tranche_weights: positive, one per entry, sum to 1")
    targets = s.get("target_level_ids")
    if not isinstance(targets, list) or not 1 <= len(targets) <= 3:
        raise Reject("schema", "target_level_ids: one to three level ids")
    stop = s.get("stop_level_id")
    if not isinstance(stop, str) or not stop:
        raise Reject("schema", "stop_level_id is required")
    exp = s.get("expiry_hours", 4)
    if not isinstance(exp, (int, float)) or not EXPIRY_HOURS[0] <= exp <= EXPIRY_HOURS[1]:
        raise Reject("schema", f"expiry_hours must be in {EXPIRY_HOURS}")
    if not str(s.get("invalidation") or "").strip():
        raise Reject("schema", "invalidation is required (what would prove it wrong)")
    p_t = s.get("p_target")
    if p_t is not None and (not isinstance(p_t, (int, float)) or isinstance(p_t, bool)
                            or not 0.0 < float(p_t) < 1.0):
        raise Reject("schema", "p_target must be a probability strictly between 0 and 1")
    # The three-outcome forecast (2026-11-27). A filled setup ends at the
    # target, the stop or the 12h time exit, so p_target alone cannot be scored
    # against the stop. p_stop is optional (older prompts omit it) and
    # p_neither is the remainder, so the three always sum to one.
    p_s = s.get("p_stop")
    if p_s is not None:
        if (not isinstance(p_s, (int, float)) or isinstance(p_s, bool)
                or not 0.0 < float(p_s) < 1.0):
            raise Reject("schema", "p_stop must be a probability strictly between 0 and 1")
        if p_t is None:
            raise Reject("schema", "p_stop needs p_target beside it")
        if float(p_t) + float(p_s) > 1.0 + 1e-9:
            raise Reject("schema", "p_target + p_stop must not exceed 1 (p_neither is the rest)")
    return {"symbol": sym, "side": s["side"], "archetype": s["archetype"],
            "entry_ids": [str(x) for x in entries], "weights": [float(w) for w in weights],
            "stop_id": stop, "target_ids": [str(x) for x in targets],
            "expiry_hours": float(exp), "invalidation": _text(s.get("invalidation")),
            "scenario": _text(s.get("scenario")),
            "p_target": float(p_t) if p_t is not None else None,
            "p_stop": float(p_s) if p_s is not None else None,
            "entry_type": entry_type, "watch": watch, "size": _size(s.get("size"))}


def _size(v: Any) -> Optional[float]:
    """None = not stated (an older prompt). 0 = the desk would pass."""
    from src.analyst_judgement import SIZES

    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or float(v) not in SIZES:
        raise Reject("schema", f"size must be one of {list(SIZES)}")
    return float(v)


def _num(v: Any, what: str) -> float:
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not v > 0:
        raise Reject("schema", f"{what} must be a positive number")
    return float(v)


def _parse_watch(w: Any, side: str) -> Dict[str, Any]:
    """A watch, normalised. Every rule is from a closed vocabulary."""
    if not isinstance(w, dict):
        raise Reject("schema", "watch must be an object with zone, confirm and cancel")
    z = w.get("zone")
    if not isinstance(z, list) or len(z) != 2:
        raise Reject("schema", "watch.zone must be [low, high]")
    lo, hi = _num(z[0], "watch.zone"), _num(z[1], "watch.zone")
    if not lo < hi:
        raise Reject("schema", "watch.zone low must be below high")
    c = w.get("confirm")
    if not isinstance(c, dict) or c.get("rule") not in WATCH_CONFIRM_RULES:
        raise Reject("schema", f"watch.confirm.rule must be one of {WATCH_CONFIRM_RULES}")
    tf = c.get("tf", "5m")
    if tf not in WATCH_TFS:
        raise Reject("schema", f"watch.confirm.tf must be one of {WATCH_TFS}")
    confirm: Dict[str, Any] = {"rule": c["rule"], "tf": tf}
    if c["rule"] == "rejection_wick":
        r = c.get("min_wick_ratio", 0.5)
        if not isinstance(r, (int, float)) or isinstance(r, bool) or not 0.2 <= r <= 0.9:
            raise Reject("schema", "watch.confirm.min_wick_ratio must be in [0.2, 0.9]")
        confirm["min_wick_ratio"] = float(r)
    raw_cancel = w.get("cancel", [])
    if not isinstance(raw_cancel, list) or len(raw_cancel) > MAX_WATCH_CANCELS:
        raise Reject("schema", f"watch.cancel: a list of at most {MAX_WATCH_CANCELS} rules")
    cancel = []
    for k in raw_cancel:
        if not isinstance(k, dict) or k.get("rule") not in WATCH_CANCEL_RULES:
            raise Reject("schema", f"watch.cancel rules must be one of {WATCH_CANCEL_RULES}")
        if k["rule"] == "close_through":
            cancel.append({"rule": "close_through",
                           "level": _num(k.get("level"), "close_through.level"),
                           "tf": k.get("tf", "5m") if k.get("tf", "5m") in WATCH_TFS
                           else _bad_tf()})
        else:
            d = k.get("dir")
            if d not in ("above", "below"):
                raise Reject("schema", "btc_beyond.dir must be 'above' or 'below'")
            cancel.append({"rule": "btc_beyond", "price": _num(k.get("price"),
                                                               "btc_beyond.price"), "dir": d})
    return {"zone": [lo, hi], "confirm": confirm, "cancel": cancel}


def _bad_tf() -> str:
    raise Reject("schema", f"close_through.tf must be one of {WATCH_TFS}")


# ── validation against the live engine ────────────────────────────────────


def _default_admission(symbol: str) -> Tuple[bool, str]:
    from src.execution.symbol_filters import crypto_perp_admission
    return crypto_perp_admission(symbol)


def validate_setup(raw: Any, engine: Any, *, now: float,
                   admission=_default_admission) -> Dict[str, Any]:
    """One setup → a ledger row. Never raises; a failure is a named status."""
    row: Dict[str, Any] = {"status": "rejected", "submitted_at": now}
    try:
        s = _parse_setup(raw)
        row.update(symbol=s["symbol"], side=s["side"], archetype=s["archetype"],
                   entry_type=s["entry_type"], size=s.get("size"),
                   watch_json=json.dumps(s["watch"]) if s.get("watch") else None,
                   invalidation=s["invalidation"], scenario=s.get("scenario"),
                   p_target=s.get("p_target"), p_stop=s.get("p_stop"),
                   expires_at=now + s["expiry_hours"] * 3600.0)
        _check(s, engine, now, admission, row)
        row["status"] = "accepted"
    except Reject as rj:
        row.update(reason=rj.reason, detail=rj.detail)
    except Exception as exc:  # noqa: BLE001 — a defect is a named rejection
        from src import fail_open
        fail_open.record("analyst_plan.validate_setup", exc)
        row.update(reason="internal_error", detail=f"{type(exc).__name__}: {exc}")
    return row


def _check(s: Dict[str, Any], engine: Any, now: float, admission, row: Dict[str, Any]) -> None:
    from src import analyst_snapshot as A

    ok, why = admission(s["symbol"])
    if not ok:
        raise Reject("admission", why)
    universe = set(getattr(getattr(engine, "pair_mgr", None), "pairs", None) or {})
    if s["symbol"] not in universe:
        raise Reject("not_in_universe", s["symbol"])
    snap = A.pair_snapshot(engine, s["symbol"], now=now, per_side=MENU_DEPTH)
    if not snap.get("readable", True):
        raise Reject("snapshot_unreadable", str(snap.get("reason")))
    if snap.get("any_stale"):
        stale = [tf for tf, f in (snap.get("bar_freshness") or {}).items() if f.get("stale")]
        raise Reject("data_stale", ",".join(stale))
    price, atr = snap.get("price"), (snap.get("atr") or {}).get("1h")
    if not price or not atr:
        raise Reject("snapshot_unreadable", "no price or 1h ATR")
    row.update(price_at_submit=price, atr_1h=atr)
    menu = snap.get("levels") or {}
    if menu.get("refused"):
        raise Reject("snapshot_unreadable", f"menu refused: {menu['refused']}")
    by_id = {lv["id"]: lv for lv in menu.get("levels") or []}
    # The menu as it stood at submit — the fixed-rule arm (analyst_walk) picks
    # from exactly this, so the comparison is on the same opportunity.
    row["menu_json"] = json.dumps([
        {"id": lv["id"], "price": lv["price"], "side": lv["side"],
         "distance_atr": lv["distance_atr"], "score": lv["score"]}
        for lv in menu.get("levels") or []])

    # An analyst-named price must lie inside what the market actually traded
    # over the last 7 days of closed 1h bars, widened by one 1h-ATR. Anything
    # outside is a price nobody can point at on the chart.
    h1 = A._store_candles(engine, s["symbol"], now_ms=now * 1000.0).get("1h")
    hi_a, lo_a = A._arr(h1, "high"), A._arr(h1, "low")
    # Entries and stops must be prices the chart shows (±1 ATR). A TARGET may
    # sit beyond the old range: in a breakout or breakdown the next objective
    # is by definition outside it (first live plan, ZRO 2026-11-20, rejected a
    # continuation target 1.225 under a 1.2475 low). Targets get ±3 ATR.
    rng = ((float(lo_a[-168:].min()), float(hi_a[-168:].max()))
           if hi_a is not None and lo_a is not None else None)
    # Stamped where it becomes true: where price sat in its 7-day range when the
    # setup was planned. Measured, not gated (a short at the 7d low may be
    # selling exhaustion, or riding a breakdown; the walk will say which).
    if rng is not None and rng[1] > rng[0]:
        row["pos_in_7d"] = round((price - rng[0]) / (rng[1] - rng[0]), 4)

    def resolve(lid: str, *, target: bool = False) -> float:
        if lid == "mkt":
            return float(price)
        if lid.startswith("px:"):
            p = float(lid[3:])
            if rng is None:
                raise Reject("snapshot_unreadable", "no 1h range to check a named price")
            k = TARGET_RANGE_ATR if target else 1.0
            lo_b, hi_b = rng[0] - k * atr, rng[1] + k * atr
            if not lo_b <= p <= hi_b:
                raise Reject("price_out_of_range",
                             f"{'target ' if target else ''}{p:g} outside the 7d traded "
                             f"range ±{k:g} ATR [{lo_b:g}, {hi_b:g}]")
            return p
        lv = by_id.get(lid)
        if lv is None:
            raise Reject("unknown_level", f"{lid} is not in the current menu")
        return float(lv["price"])

    entries = [resolve(i) for i in s["entry_ids"]]
    stop_level = resolve(s["stop_id"])
    targets = [resolve(i, target=True) for i in s["target_ids"]]
    long = s["side"] == "long"
    entry = sum(p * w for p, w in zip(entries, s["weights"]))
    if s["stop_id"].startswith("px:"):
        stop = stop_level  # the analyst placed it itself, beyond its own structure
    else:
        stop = stop_level - STOP_BUFFER_ATR * atr if long else stop_level + STOP_BUFFER_ATR * atr
    row.update(scenario=s.get("scenario"), p_target=s.get("p_target"),
               p_stop=s.get("p_stop"),
               plan_mode=("market" if s["entry_ids"][0] == "mkt" else
                          "prices" if s["entry_ids"][0].startswith("px:") else "level_ids"))
    row.update(entries_json=json.dumps([{"id": i, "price": p, "weight": w} for i, p, w
                                        in zip(s["entry_ids"], entries, s["weights"])]),
               stop_level_price=stop_level, stop_price=round(stop, 10),
               targets_json=json.dumps([{"id": i, "price": p}
                                        for i, p in zip(s["target_ids"], targets)]))

    sign = 1.0 if long else -1.0
    if any(sign * (e - stop_level) <= 0 for e in entries):
        raise Reject("geometry", "stop level is not on the loss side of every entry")
    edge = max(entries) if long else min(entries)
    if any(sign * (t - edge) <= 0 for t in targets):
        raise Reject("geometry", "every target must be on the profit side of every entry")
    if [sign * t for t in targets] != sorted(sign * t for t in targets):
        raise Reject("geometry", "targets must be ordered nearest first")

    w = s.get("watch")
    if w is not None:
        lo, hi = (resolve(f"px:{x!r}") for x in w["zone"])
        # The whole zone is the entry: the stop must be beyond all of it and
        # every target beyond its far side, or a confirming close anywhere in
        # the zone could already be past one of them.
        if sign * (min(lo, hi) if long else max(lo, hi)) <= sign * stop_level:
            raise Reject("geometry", "stop level must be beyond the whole watch zone")
        far = hi if long else lo
        if any(sign * (t - far) <= 0 for t in targets):
            raise Reject("geometry", "every target must be beyond the far side of the zone")

    row["entry_dist_atr"] = round(abs(entry - price) / atr, 4)
    stop_atr = abs(entry - stop) / atr
    row["stop_atr"] = round(stop_atr, 4)
    if not STOP_MIN_ATR <= stop_atr <= STOP_MAX_ATR:
        raise Reject("stop_distance",
                     f"{stop_atr:.2f} x 1h-ATR outside [{STOP_MIN_ATR}, {STOP_MAX_ATR}]")
    tp1_pct = abs(targets[0] - entry) / entry * 100.0
    row["tp1_pct"] = round(tp1_pct, 4)
    floor = COST_FLOOR_MULT * ROUND_TRIP_COST_PCT
    if tp1_pct < floor:
        raise Reject("cost_floor", f"TP1 {tp1_pct:.3f}% < {floor:.3f}%")

    unl = snap.get("unlocks") or {}
    if long and unl.get("events"):
        raise Reject("unlock_veto", json.dumps(unl["events"][:3]))


def validate_plan(raw: Any, engine: Any, *, now: Optional[float] = None,
                  admission=_default_admission,
                  open_book: Optional[Dict[str, int]] = None) -> Dict[str, Any]:
    now = time.time() if now is None else now
    plan = parse_plan(raw)  # raises Reject for a malformed plan
    rows: List[Dict[str, Any]] = []
    seen: set = set()
    book = dict(open_book or {"long": 0, "short": 0})
    for i, raw_s in enumerate(plan["setups"]):
        row = validate_setup(raw_s, engine, now=now, admission=admission)
        if row.get("side") in SIDES:
            # Exposure at submit, before this setup: same-side setups are one
            # BTC-beta bet, so the walk can later ask whether the Nth added any.
            other = "short" if row["side"] == "long" else "long"
            row["book_same_side"] = book.get(row["side"], 0)
            row["book_opposite_side"] = book.get(other, 0)
        sym = row.get("symbol")
        if row["status"] == "accepted" and sym in seen:
            row.update(status="rejected", reason="caps", detail="one setup per symbol per plan")
        if sym:
            seen.add(sym)
        if row["status"] == "accepted":
            book[row["side"]] = book.get(row["side"], 0) + 1
        row["idx"] = i
        rows.append(row)
    return {"plan": plan, "setups": rows, "open_book": book}


# ── ledger ────────────────────────────────────────────────────────────────


class Ledger:
    def __init__(self, path: str = DEFAULT_PATH) -> None:
        self.path = path

    def _connect(self) -> sqlite3.Connection:
        d = os.path.dirname(self.path)
        if d:
            os.makedirs(d, exist_ok=True)
        con = sqlite3.connect(self.path, timeout=10)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA journal_mode=WAL")
        con.executescript(_SCHEMA)
        # Additive migration: a ledger created before menu_json existed gains
        # the column; its old rows read NULL ("no_menu_stamped"), never a guess.
        cols = {r[1] for r in con.execute("PRAGMA table_info(setups)")}
        for col, typ in (("menu_json", "TEXT"), ("scenario", "TEXT"),
                         ("p_target", "REAL"), ("p_stop", "REAL"), ("plan_mode", "TEXT"),
                         ("pos_in_7d", "REAL"), ("entry_dist_atr", "REAL"),
                         ("book_same_side", "INTEGER"), ("book_opposite_side", "INTEGER"),
                         ("reads_json", "TEXT"), ("profile_json", "TEXT"),
                         ("entry_type", "TEXT"), ("watch_json", "TEXT"), ("size", "REAL")):
            if col not in cols:
                con.execute(f"ALTER TABLE setups ADD COLUMN {col} {typ}")
        pcols = {r[1] for r in con.execute("PRAGMA table_info(plans)")}
        for col, typ in (("prompt_version", "TEXT"), ("forecast_json", "TEXT"),
                         ("btc_at_submit", "REAL"), ("forecast_scored_json", "TEXT")):
            if col not in pcols:
                con.execute(f"ALTER TABLE plans ADD COLUMN {col} {typ}")
        from src import analyst_pair_book

        analyst_pair_book.ensure_schema(con)
        return con

    def open_book(self, now: float) -> Dict[str, int]:
        """Accepted setups still owed an outcome, by side: no analyst-arm walk
        row has resolved them, and they are young enough to still be live
        (max expiry + the walk's 12h hold). Read at submit; not a hot path."""
        out = {"long": 0, "short": 0}
        if not os.path.exists(self.path):
            return out
        con = self._connect()
        try:
            has_walks = con.execute("SELECT 1 FROM sqlite_master WHERE type='table' "
                                    "AND name='walks'").fetchone() is not None
            walked = ("AND NOT EXISTS (SELECT 1 FROM walks w WHERE w.setup_id = "
                      "s.setup_id AND w.arm = 'analyst' AND w.status IN "
                      "('resolved', 'insufficient')) " if has_walks else "")
            for side, n in con.execute(
                    "SELECT s.side, COUNT(*) FROM setups s WHERE s.status='accepted' "
                    "AND s.submitted_at >= ? " + walked + "GROUP BY s.side",
                    (now - (EXPIRY_HOURS[1] + 12) * 3600.0,)):
                if side in out:
                    out[side] = int(n)
        finally:
            con.close()
        return out

    def plans_since(self, since: float) -> int:
        if not os.path.exists(self.path):
            return 0
        con = self._connect()
        try:
            return int(con.execute("SELECT COUNT(*) FROM plans WHERE submitted_at >= ?",
                                   (since,)).fetchone()[0])
        finally:
            con.close()

    def record(self, plan_id: str, now: float, source: str, result: Dict[str, Any],
               raw: Any) -> None:
        from src import analyst_pair_book

        plan, rows = result["plan"], result["setups"]
        con = self._connect()
        try:
            with con:
                con.execute(
                    "INSERT INTO plans (plan_id, submitted_at, source, bias, notes, "
                    "n_setups, n_accepted, macro, plan_schema, raw_json, prompt_version, "
                    "forecast_json, btc_at_submit) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (plan_id, now, source, plan["bias"], plan["notes"], len(rows),
                     sum(r["status"] == "accepted" for r in rows), "unknown",
                     PLAN_SCHEMA, json.dumps(raw, default=str)[:20000],
                     plan.get("prompt_version"),
                     json.dumps(plan["forecast"]) if plan.get("forecast") else None,
                     plan.get("btc_at_submit")))
                for r in rows:
                    con.execute(
                        "INSERT INTO setups (setup_id, plan_id, idx, symbol, side, "
                        "archetype, status, reason, detail, price_at_submit, atr_1h, "
                        "entries_json, stop_level_price, stop_price, targets_json, "
                        "stop_atr, tp1_pct, invalidation, expires_at, submitted_at, "
                        "menu_json, scenario, p_target, plan_mode, pos_in_7d, "
                        "entry_dist_atr, book_same_side, book_opposite_side, p_stop, "
                        "reads_json, profile_json, entry_type, watch_json, size) VALUES "
                        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (f"{plan_id}:{r['idx']}", plan_id, r["idx"], r.get("symbol"),
                         r.get("side"), r.get("archetype"), r["status"], r.get("reason"),
                         r.get("detail"), r.get("price_at_submit"), r.get("atr_1h"),
                         r.get("entries_json"), r.get("stop_level_price"),
                         r.get("stop_price"), r.get("targets_json"), r.get("stop_atr"),
                         r.get("tp1_pct"), r.get("invalidation"), r.get("expires_at"),
                         r["submitted_at"], r.get("menu_json"), r.get("scenario"),
                         r.get("p_target"), r.get("plan_mode"), r.get("pos_in_7d"),
                         r.get("entry_dist_atr"), r.get("book_same_side"),
                         r.get("book_opposite_side"), r.get("p_stop"),
                         r.get("reads_json"), r.get("profile_json"),
                         r.get("entry_type"), r.get("watch_json"), r.get("size")))
                prices = {r.get("symbol"): r.get("price_at_submit") for r in rows
                          if r.get("symbol")}
                analyst_pair_book.record_notes(con, plan_id, now,
                                               plan.get("pair_notes") or {}, prices)
        finally:
            con.close()

    def recent(self, limit: int = 5) -> Dict[str, Any]:
        if not os.path.exists(self.path):
            return {"readable": False, "reason": "no_file_yet", "plans": []}
        con = self._connect()
        try:
            plans = [dict(r) for r in con.execute(
                "SELECT plan_id, submitted_at, source, bias, notes, n_setups, n_accepted, "
                "macro, prompt_version FROM plans ORDER BY submitted_at DESC LIMIT ?", (int(limit),))]
            for p in plans:
                p["setups"] = [dict(r) for r in con.execute(
                    "SELECT idx, symbol, side, archetype, status, reason, detail, "
                    "price_at_submit, stop_price, stop_atr, tp1_pct, entries_json, "
                    "targets_json, expires_at, scenario, p_target, p_stop, plan_mode, "
                    "pos_in_7d, entry_dist_atr, book_same_side, entry_type, watch_json, size "
                    "FROM setups WHERE plan_id = ? ORDER BY idx",
                    (p["plan_id"],))]
            totals = dict(con.execute(
                "SELECT COUNT(*) AS setups, SUM(status='accepted') AS accepted "
                "FROM setups").fetchone())
            reasons = {r[0]: r[1] for r in con.execute(
                "SELECT reason, COUNT(*) FROM setups WHERE status='rejected' "
                "GROUP BY reason")}
        finally:
            con.close()
        return {"readable": True, "plans": plans, "totals": totals,
                "rejections_by_reason": reasons}


_ledger: Optional[Ledger] = None


def get_ledger() -> Ledger:
    global _ledger
    if _ledger is None:
        _ledger = Ledger()
    return _ledger


def _stamp_setups(rows: List[Dict[str, Any]], engine: Any, now: float) -> None:
    """Phase 1e: what the analyst had read, and the coin's profile, per setup.

    Stamped at submit because neither is knowable later. A failure stamps the
    reason and never blocks the plan.
    """
    from src import analyst_pair_book, fail_open

    for r in rows:
        sym = r.get("symbol")
        if r.get("status") != "accepted" or not sym:
            continue
        r["reads_json"] = json.dumps(analyst_pair_book.reads_for(sym, now))
        try:
            r["profile_json"] = json.dumps(analyst_pair_book.profile_stamp(engine, sym),
                                           default=str)
        except Exception as exc:  # noqa: BLE001 — a stamp never blocks a plan
            fail_open.record("analyst_plan.profile_stamp", exc)
            r["profile_json"] = json.dumps({"readable": False,
                                            "reason": f"error: {type(exc).__name__}"})


def submit(raw: Any, engine: Any, *, source: str = "unknown",
           now: Optional[float] = None, admission=_default_admission) -> Dict[str, Any]:
    """Validate and record one plan. The return is what the analyst reads back."""
    now = time.time() if now is None else now
    led = get_ledger()
    with _lock:
        if led.plans_since(now - 3600.0) >= MAX_PLANS_PER_HOUR:
            return {"accepted": False, "reason": "rate_limited",
                    "detail": f"more than {MAX_PLANS_PER_HOUR} plans in the last hour"}
        try:
            result = validate_plan(raw, engine, now=now, admission=admission,
                                   open_book=led.open_book(now))
        except Reject as rj:
            return {"accepted": False, "reason": rj.reason, "detail": rj.detail}
        _stamp_setups(result["setups"], engine, now)
        if result["plan"].get("forecast"):
            from src import analyst_judgement

            result["plan"]["btc_at_submit"] = analyst_judgement.btc_last_price(engine)
        plan_id = f"p_{int(now)}_{uuid.uuid4().hex[:6]}"
        led.record(plan_id, now, _text(source)[:40], result, raw)
    rows = result["setups"]
    return {
        "accepted": True, "plan_id": plan_id, "macro": "unknown — no macro feed is wired",
        "setups": [{k: r.get(k) for k in ("idx", "symbol", "side", "status", "reason",
                                           "detail", "stop_price", "stop_atr", "tp1_pct",
                                           "entry_dist_atr", "pos_in_7d", "book_same_side")}
                   for r in rows],
        "n_accepted": sum(r["status"] == "accepted" for r in rows),
        "open_book_after": result.get("open_book"),
        "pair_notes_stored": sorted((result["plan"].get("pair_notes") or {})),
        "pair_notes_dropped": result["plan"].get("pair_notes_dropped") or [],
        "forecast_stored": sorted(result["plan"].get("forecast") or {}),
        "forecast_dropped": result["plan"].get("forecast_dropped") or [],
        "note": "Recorded and measured dark. Nothing here reaches a subscriber or an order.",
    }
