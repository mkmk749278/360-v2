"""Market brain — an AI's forecasts and imaginary actions, scored, never obeyed.

Owner, 2026-12-24: an AI should read the market, news and events, remember what
happened before, and tune the engine to raise profits and cut losses. Approved
the same day as a HIDDEN build, run like the earlier analyst: scheduled Claude
sessions on the owner's subscription, no paid API.

**Nothing here changes a signal, a size or an order.** An action is a row in a
SQLite file. No scanner, router, dispatcher or worker imports this module, and
``tests/test_market_brain.py`` fails if one ever does. Turning an action into an
effect is a separate, owner-signed change.

One review (:func:`submit`) is all-or-nothing and holds:

* **forecasts**, locked at the moment they arrive. Bitcoin at 4, 12 and 24 hours
  is compulsory in every review, so the AI cannot skip the hard hours.
* **events** for the diary. Our clock stamps when each was first seen.
* **actions** from a fixed list with fixed limits, or none.

How it stays honest:

* rows are never edited; a second look at an event is a new row;
* the price a forecast starts from is ours, read when it arrived;
* bands for "flat" and "large" are fixed below and stamped on each row;
* a changed model or prompt version starts a new test (a *cohort*);
* an hour without a review is counted as missed, never filled in;
* a price we cannot read makes a forecast ``insufficient``, never a guess.

Two scores (:func:`report`): was the forecast better than always quoting the
base rate, and did the action beat the same engine signals without it, a simple
calendar rule, and random actions of the same kind and length.

There is no background loop. Outcomes are filled in on each submit and each
read, from bars the engine already holds (5m bars reach back ~41 hours).
"""
from __future__ import annotations

import json
import os
import re
import sqlite3
import threading
import time
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple
from urllib.parse import urlsplit

import numpy as np

from src import macro_calendar
from src.bar_clock import TF_MS, bar_freshness, closed_bars

DEFAULT_PATH = os.getenv("MARKET_BRAIN_PATH", "data/market_brain_v1.sqlite")
HOUR = 3600.0
DAY = 86400.0
BTC = "BTCUSDT"
FEE_PCT = 0.07

#: One review per hour is expected; two closer than MIN_GAP_S are not two looks.
CADENCE_S = HOUR
MIN_GAP_S = 30 * 60.0
HORIZONS_H = (4, 12, 24)
EVENT_HORIZONS_H = (1, 4, 12, 24)
#: Bitcoin: hours -> (flat band %, large move %). Chosen before any forecast.
BTC_BANDS: Dict[int, Tuple[float, float]] = {4: (0.7, 2.0), 12: (1.2, 3.5), 24: (1.7, 5.0)}
#: A coin's bands scale with its own 1h ATR: these multiples x ATR% x sqrt(hours).
COIN_FLAT_ATR, COIN_LARGE_ATR = 0.5, 1.5
MAX_COIN_FORECASTS = 5
MAX_EVENTS = 10
MAX_ACTIONS = 3
TEXT_MAX = 500

EVENT_KINDS = ("macro", "regulation", "exchange", "hack", "listing", "unlock",
               "geopolitics", "market", "other")
#: kind -> (direction, longest allowed in hours, what it is aimed at)
ACTIONS: Dict[str, Tuple[str, float, str]] = {
    "pause_market": ("cut", 4.0, "none"),
    "pause_coin": ("cut", 24.0, "symbol"),
    "block_side": ("cut", 12.0, "side"),
    "halve_size": ("cut", 12.0, "none"),
    "raise_size": ("raise", 8.0, "none"),
    "release_strategy": ("raise", 12.0, "strategy"),
}
RAISE_FACTOR = 1.25
MAX_MARKET_PAUSE_H_PER_DAY = 12.0
#: The simple rival: pause around every scheduled release, no judgement needed.
SIMPLE_BEFORE_H, SIMPLE_AFTER_H = 1.0, 1.0

RANDOM_DRAWS = 200
BOOT_N, SEED = 2000, 20261224
MIN_DAYS_FOR_CI = 10
MISSED_STOP_SHARE = 0.10
#: Pass marks, fixed 2026-12-24 before the first forecast.
PASS = {"cut": {"days": 60, "affected": 200, "episodes": 30, "max_dd_ratio": 1.0},
        "raise": {"days": 120, "affected": 200, "episodes": 40, "max_dd_ratio": 1.1}}

_SYMBOL = re.compile(r"^[A-Z0-9]{2,20}USDT$")
_KEY = re.compile(r"^[a-z0-9][a-z0-9_-]{2,59}$")
_LOCK = threading.RLock()

_SCHEMA = """
CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY, at REAL NOT NULL, status TEXT NOT NULL, errors TEXT,
  model TEXT, prompt_version TEXT, source TEXT, summary TEXT, raw TEXT);
CREATE TABLE IF NOT EXISTS forecasts (
  id INTEGER PRIMARY KEY, review_id INTEGER NOT NULL, at REAL NOT NULL,
  symbol TEXT NOT NULL, horizon_h INTEGER NOT NULL,
  p_up REAL, p_flat REAL, p_down REAL, p_large REAL, reason TEXT,
  flat_band REAL, large_band REAL, price REAL,
  status TEXT NOT NULL DEFAULT 'open', ret_pct REAL, outcome TEXT, large INTEGER);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY, review_id INTEGER NOT NULL, first_seen_at REAL NOT NULL,
  event_key TEXT NOT NULL, kind TEXT NOT NULL, title TEXT NOT NULL,
  happened_at REAL, urls TEXT, symbols TEXT, expected TEXT,
  btc_price REAL, coin_price REAL, moves TEXT, done INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS actions (
  id INTEGER PRIMARY KEY, review_id INTEGER NOT NULL, kind TEXT NOT NULL,
  direction TEXT NOT NULL, symbol TEXT, side TEXT, strategy TEXT,
  started_at REAL NOT NULL, expires_at REAL NOT NULL, ended_at REAL, ended_by TEXT,
  basis TEXT, reason TEXT);
CREATE INDEX IF NOT EXISTS ix_forecasts_open ON forecasts(status);
CREATE INDEX IF NOT EXISTS ix_events_key ON events(event_key);
"""


class Rejected(Exception):
    """A review that broke a rule. ``errors`` names every one, not the first."""

    def __init__(self, errors: List[str]) -> None:
        super().__init__("; ".join(errors))
        self.errors = errors


def _connect(path: Optional[str] = None) -> sqlite3.Connection:
    path = path or DEFAULT_PATH
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    con = sqlite3.connect(path, timeout=10)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.executescript(_SCHEMA)
    return con


def _num(v: Any) -> Optional[float]:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v) if np.isfinite(v) else None


# ── what the engine hands over (event loop: copies only) ────────────────────


def snapshot(engine: Any, *, now: Optional[float] = None) -> Dict[str, Any]:
    """Copies of everything a review or a report needs. No I/O, no arithmetic.

    Taken on the event loop so nothing below touches a live buffer from another
    thread.
    """
    now = time.time() if now is None else now
    store = getattr(getattr(engine, "data_store", None), "candles", None) or {}
    bars: Dict[str, Dict[str, Dict[str, np.ndarray]]] = {}
    for sym, by_tf in list(store.items()):
        out: Dict[str, Dict[str, np.ndarray]] = {}
        for tf, cols in (("1m", ("open_time", "close")), ("5m", ("open_time", "close")),
                         ("1h", ("open_time", "high", "low", "close", "volume"))):
            cd = (by_tf or {}).get(tf)
            if not isinstance(cd, dict) or any(cd.get(c) is None for c in cols):
                continue
            tail = 30 if tf == "1m" else None
            arrs = {c: np.array(cd[c], dtype=np.float64) for c in cols}
            if len({len(a) for a in arrs.values()}) != 1 or not len(arrs["close"]):
                continue
            out[tf] = {c: (a[-tail:] if tail else a) for c, a in arrs.items()}
        if out:
            bars[str(sym)] = out
    pairs = getattr(getattr(engine, "pair_mgr", None), "pairs", None) or {}
    return {"now": now, "bars": bars, "universe": sorted(str(s) for s in pairs)}


def _last_price(snap: Dict[str, Any], symbol: str) -> Optional[float]:
    """Newest print, forming bar included. None when it is over ten minutes old."""
    best: Tuple[float, Optional[float]] = (0.0, None)
    for tf in ("1m", "5m"):
        cd = snap["bars"].get(symbol, {}).get(tf)
        if cd is None or not np.isfinite(cd["open_time"][-1]):
            continue
        end = min(float(cd["open_time"][-1]) + TF_MS[tf], snap["now"] * 1000.0)
        if end > best[0]:
            best = (end, float(cd["close"][-1]))
    if best[1] is None or best[1] <= 0 or snap["now"] * 1000.0 - best[0] > 600_000:
        return None
    return best[1]


def _price_at(snap: Dict[str, Any], symbol: str, at: float) -> Optional[float]:
    """Close of the last bar that had closed by ``at``; None if we do not hold it."""
    for tf in ("5m", "1h"):
        cd = snap["bars"].get(symbol, {}).get(tf)
        if cd is None:
            continue
        t = cd["open_time"]
        # A gap or a straggler leaves the index undefined, so refuse the series.
        if not np.all(np.isfinite(t)) or not np.all(np.diff(t) > 0):
            continue
        step = TF_MS[tf]
        i = int(np.searchsorted(t + step, at * 1000.0, side="right")) - 1
        # 1h bars are too coarse to stand in for a missing 5m close mid-hour.
        slack = 600_000 if tf == "5m" else 900_000
        if i >= 0 and at * 1000.0 - (t[i] + step) <= slack and cd["close"][i] > 0:
            return float(cd["close"][i])
    return None


def _atr_pct(cd: Optional[Dict[str, np.ndarray]], period: int = 14) -> Optional[float]:
    if cd is None or "high" not in cd or len(cd["close"]) < period + 1:
        return None
    h, lo, c = cd["high"][-period:], cd["low"][-period:], cd["close"]
    prev = c[-period - 1:-1]
    tr = np.maximum(h - lo, np.maximum(np.abs(h - prev), np.abs(lo - prev)))
    return float(tr.mean() / c[-1] * 100.0) if c[-1] > 0 else None


# ── outcomes ────────────────────────────────────────────────────────────────


def classify(ret_pct: float, flat_band: float) -> str:
    return "up" if ret_pct > flat_band else "down" if ret_pct < -flat_band else "flat"


#: After this long past its horizon a price is not going to appear.
GIVE_UP_S = 6 * HOUR


def resolve(con: sqlite3.Connection, snap: Dict[str, Any]) -> int:
    """Fill in every outcome whose waiting time has ended. Idempotent."""
    now, done = snap["now"], 0
    for r in con.execute("SELECT * FROM forecasts WHERE status='open'").fetchall():
        end = r["at"] + r["horizon_h"] * HOUR
        if now < end:
            continue
        px = _price_at(snap, r["symbol"], end)
        if px is None:
            if now > end + GIVE_UP_S:
                con.execute("UPDATE forecasts SET status='insufficient' WHERE id=?", (r["id"],))
                done += 1
            continue
        ret = (px / r["price"] - 1.0) * 100.0
        con.execute("UPDATE forecasts SET status='scored', ret_pct=?, outcome=?, large=? "
                    "WHERE id=?", (round(ret, 4), classify(ret, r["flat_band"]),
                                   int(abs(ret) >= r["large_band"]), r["id"]))
        done += 1
    for r in con.execute("SELECT * FROM events WHERE done=0").fetchall():
        moves = json.loads(r["moves"] or "{}")
        syms = json.loads(r["symbols"] or "[]")
        for h in EVENT_HORIZONS_H:
            end = r["first_seen_at"] + h * HOUR
            if str(h) in moves or now < end:
                continue
            cell = {}
            for name, sym, p0 in (("btc", BTC, r["btc_price"]),
                                  ("coin", syms[0] if syms else None, r["coin_price"])):
                px = _price_at(snap, sym, end) if sym and p0 else None
                cell[name] = None if px is None else round((px / p0 - 1.0) * 100.0, 3)
            if cell["btc"] is not None or now > end + GIVE_UP_S:
                moves[str(h)] = cell
        con.execute("UPDATE events SET moves=?, done=? WHERE id=?",
                    (json.dumps(moves), int(len(moves) == len(EVENT_HORIZONS_H)), r["id"]))
    return done


# ── a review: parse every rule, then write all of it or none of it ──────────


def _text(v: Any) -> str:
    return " ".join(str(v or "").split())[:TEXT_MAX]


def _site(url: Any) -> Optional[str]:
    """Rough publisher identity: the last two host labels (three for co.uk style)."""
    try:
        parts = urlsplit(str(url))
        host = (parts.hostname or "").lower().strip(".")
    except ValueError:
        return None
    labels = host.split(".")
    if parts.scheme not in ("http", "https") or len(labels) < 2:
        return None
    n = 3 if len(labels) > 2 and len(labels[-1]) == 2 and len(labels[-2]) <= 3 else 2
    return ".".join(labels[-n:])


def _parse_forecasts(raw: Any, snap: Dict[str, Any], errs: List[str]) -> List[Dict[str, Any]]:
    if not isinstance(raw, list):
        errs.append("forecasts must be a list")
        return []
    rows: List[Dict[str, Any]] = []
    seen = set()
    for i, f in enumerate(raw):
        tag = f"forecasts[{i}]"
        if not isinstance(f, dict):
            errs.append(f"{tag} must be an object")
            continue
        sym, h = str(f.get("symbol") or "").upper(), f.get("horizon_h")
        if isinstance(h, bool) or h not in HORIZONS_H:
            errs.append(f"{tag}.horizon_h must be one of {list(HORIZONS_H)}")
            continue
        if not _SYMBOL.match(sym) or (sym != BTC and sym not in snap["universe"]):
            errs.append(f"{tag}.symbol must be a coin in the pack")
            continue
        if (sym, h) in seen:
            errs.append(f"{tag} repeats {sym} at {h}h")
            continue
        seen.add((sym, h))
        p = {k: _num(f.get(k)) for k in ("p_up", "p_flat", "p_down", "p_large")}
        if any(v is None or not 0.0 <= v <= 1.0 for v in p.values()):
            errs.append(f"{tag}: p_up, p_flat, p_down and p_large must be between 0 and 1")
            continue
        if abs(p["p_up"] + p["p_flat"] + p["p_down"] - 1.0) > 0.011:  # type: ignore[operator]
            errs.append(f"{tag}: p_up + p_flat + p_down must equal 1")
            continue
        price = _last_price(snap, sym)
        if price is None:
            errs.append(f"{tag}: no fresh price for {sym}, leave it out" if sym != BTC
                        else "no fresh Bitcoin price: this review cannot be scored")
            continue
        if sym == BTC:
            flat, large = BTC_BANDS[h]
        else:
            atr = _atr_pct(snap["bars"].get(sym, {}).get("1h"))
            if atr is None:
                errs.append(f"{tag}: no 1h history for {sym}, leave it out")
                continue
            flat = COIN_FLAT_ATR * atr * h ** 0.5
            large = COIN_LARGE_ATR * atr * h ** 0.5
        rows.append(dict(p, symbol=sym, horizon_h=h, price=price, reason=_text(f.get("reason")),
                         flat_band=round(flat, 4), large_band=round(large, 4)))
    missing = [h for h in HORIZONS_H if (BTC, h) not in seen]
    if missing:
        errs.append(f"{BTC} needs a forecast at every horizon; missing or invalid: {missing}")
    if len({r["symbol"] for r in rows} - {BTC}) > MAX_COIN_FORECASTS:
        errs.append(f"at most {MAX_COIN_FORECASTS} coins besides {BTC}")
    return rows


def _parse_events(raw: Any, snap: Dict[str, Any], errs: List[str]) -> List[Dict[str, Any]]:
    if not isinstance(raw, list) or len(raw) > MAX_EVENTS:
        errs.append(f"events must be a list of at most {MAX_EVENTS}")
        return []
    rows = []
    for i, e in enumerate(raw):
        tag = f"events[{i}]"
        if not isinstance(e, dict):
            errs.append(f"{tag} must be an object")
            continue
        key, title = str(e.get("key") or ""), _text(e.get("title"))
        urls = e.get("urls")
        syms = e.get("symbols") or []
        happened = e.get("happened_at")
        if not _KEY.match(key):
            errs.append(f"{tag}.key must be a short lower-case-with-dashes name")
        elif e.get("kind") not in EVENT_KINDS:
            errs.append(f"{tag}.kind must be one of {list(EVENT_KINDS)}")
        elif not title:
            errs.append(f"{tag}.title is required")
        elif not isinstance(urls, list) or not 1 <= len(urls) <= 5 or not all(map(_site, urls)):
            errs.append(f"{tag}.urls must be one to five web links")
        elif (not isinstance(syms, list) or len(syms) > 5
              or not all(_SYMBOL.match(str(s)) for s in syms)):
            errs.append(f"{tag}.symbols must be at most five names like ETHUSDT")
        elif happened is not None and (_num(happened) is None or happened > snap["now"] + 300):
            errs.append(f"{tag}.happened_at must be a past time in epoch seconds")
        else:
            rows.append({"event_key": key, "kind": e["kind"], "title": title,
                         "happened_at": _num(happened),
                         "urls": [str(u)[:300] for u in urls], "symbols": [str(s) for s in syms],
                         "expected": _text(e.get("expected")),
                         "btc_price": _last_price(snap, BTC),
                         "coin_price": _last_price(snap, str(syms[0])) if syms else None})
    return rows


def _active(con: sqlite3.Connection, now: float) -> List[sqlite3.Row]:
    return con.execute("SELECT * FROM actions WHERE started_at<=? AND expires_at>? "
                       "AND ended_at IS NULL", (now, now)).fetchall()


def _check_basis(con: sqlite3.Connection, b: Any, events: List[Dict[str, Any]],
                 now: float) -> Optional[str]:
    """None when the stated reason for acting holds up, else what is wrong with it."""
    if not isinstance(b, dict) or b.get("type") not in ("calendar", "news", "forecast"):
        return "basis.type must be calendar, news or forecast"
    if b["type"] == "calendar":
        near = macro_calendar.window(now, back_h=4, ahead_h=24)["events"]
        if b.get("id") not in {e["id"] for e in near}:
            return "basis.id must be a release within the next 24 or last 4 hours"
    if b["type"] == "news":
        urls = [u for e in events if e["event_key"] == b.get("key") for u in e["urls"]]
        for r in con.execute("SELECT urls FROM events WHERE event_key=? AND first_seen_at>=?",
                             (str(b.get("key")), now - DAY)):
            urls += json.loads(r["urls"] or "[]")
        if len({_site(u) for u in urls}) < 2:
            return "news needs two independent sites for the same event key within 24 hours"
    return None


def _parse_actions(con: sqlite3.Connection, raw: Any, events: List[Dict[str, Any]],
                   snap: Dict[str, Any], held_back: Sequence[Tuple[str, str]],
                   errs: List[str]) -> List[Dict[str, Any]]:
    now = snap["now"]
    if not isinstance(raw, list) or len(raw) > MAX_ACTIONS:
        errs.append(f"actions must be a list of at most {MAX_ACTIONS} (empty = do nothing)")
        return []
    rows: List[Dict[str, Any]] = []
    for i, a in enumerate(raw):
        tag = f"actions[{i}]"
        if not isinstance(a, dict) or a.get("kind") not in ACTIONS:
            errs.append(f"{tag}.kind must be one of {list(ACTIONS)}")
            continue
        direction, longest, target = ACTIONS[a["kind"]]
        hours = _num(a.get("hours"))
        if hours is None or not 1.0 <= hours <= longest:
            errs.append(f"{tag}.hours must be 1 to {longest:g} for {a['kind']}")
            continue
        row = {"kind": a["kind"], "direction": direction, "symbol": None, "side": None,
               "strategy": None, "started_at": now, "expires_at": now + hours * HOUR,
               "basis": json.dumps(a.get("basis")), "reason": _text(a.get("reason"))}
        side = str(a.get("side") or "").upper()
        if target == "symbol":
            row["symbol"] = str(a.get("symbol") or "").upper()
            if row["symbol"] not in snap["universe"]:
                errs.append(f"{tag}.symbol must be a coin in the pack")
                continue
        elif target == "side":
            row["side"] = side
            if side not in ("LONG", "SHORT"):
                errs.append(f"{tag}.side must be LONG or SHORT")
                continue
        elif target == "strategy":
            row["strategy"], row["side"] = str(a.get("strategy") or "").upper(), side
            if side not in ("LONG", "SHORT") or not any(
                    s == row["strategy"] and d in ("*", side) for s, d in held_back):
                errs.append(f"{tag}: strategy and side must be one now held back from users")
                continue
        if not row["reason"]:
            errs.append(f"{tag}.reason is required")
        why = _check_basis(con, a.get("basis"), events, now)
        if why:
            errs.append(f"{tag}: {why}")
        rows.append(row)

    dirs = [r["direction"] for r in rows]
    active = _active(con, now)
    if len({(r["kind"], r["symbol"], r["side"], r["strategy"]) for r in rows}) != len(rows):
        errs.append("the same action appears twice")
    if "raise" in dirs and ("cut" in dirs or any(a["direction"] == "cut" for a in active)):
        errs.append("a raise is not allowed while a cut is running")
    if dirs.count("raise") > 1:
        errs.append("only one raise at a time")
    sides = {r["side"] for r in rows if r["kind"] == "block_side"}
    sides |= {a["side"] for a in active if a["kind"] == "block_side"} if sides else set()
    if len(sides) > 1:
        errs.append("only one side can be blocked at a time")
    for r in rows:
        if r["kind"] == "pause_market":
            # Any 24 hours that contain the new pause; its own end is the worst case.
            since = r["expires_at"] - DAY
            used = sum(max(0.0, min(e["ended_at"] or e["expires_at"], now)
                           - max(e["started_at"], since))
                       for e in con.execute("SELECT * FROM actions WHERE kind='pause_market' "
                                            "AND expires_at>?", (since,)))
            if used + r["expires_at"] - now > MAX_MARKET_PAUSE_H_PER_DAY * HOUR + 1:
                errs.append(f"market pauses are capped at {MAX_MARKET_PAUSE_H_PER_DAY:g} "
                            f"hours in any 24; {used / HOUR:.1f} already used")
    return rows


def submit(raw: Any, snap: Dict[str, Any], *, held_back: Sequence[Tuple[str, str]] = (),
           source: str = "", path: Optional[str] = None) -> Dict[str, Any]:
    """Record one review. Returns what was written, or every rule it broke."""
    now = snap["now"]
    with _LOCK:
        con = _connect(path)
        try:
            resolve(con, snap)
            con.commit()
            try:
                out = _accept(con, raw, snap, held_back, source)
                con.commit()
                return out
            except Rejected as rj:
                con.rollback()
                body = raw if isinstance(raw, dict) else {}
                con.execute("INSERT INTO reviews(at,status,errors,model,prompt_version,source,raw) "
                            "VALUES(?,?,?,?,?,?,?)",
                            (now, "rejected", json.dumps(rj.errors), _text(body.get("model"))[:60],
                             _text(body.get("prompt_version"))[:40], source,
                             json.dumps(raw, default=str)[:20_000]))
                con.commit()
                return {"accepted": False, "errors": rj.errors,
                        "note": "Nothing was recorded. Fix every error and send it again."}
        finally:
            con.close()


def _accept(con: sqlite3.Connection, raw: Any, snap: Dict[str, Any],
            held_back: Sequence[Tuple[str, str]], source: str) -> Dict[str, Any]:
    now = snap["now"]
    if not isinstance(raw, dict):
        raise Rejected(["the review must be an object"])
    errs: List[str] = []
    unknown = set(raw) - {"model", "prompt_version", "summary", "forecasts", "events", "actions"}
    if unknown:
        errs.append(f"unknown fields: {sorted(unknown)}")
    model = _text(raw.get("model"))[:60]
    version = _text(raw.get("prompt_version"))[:40]
    if not model or not version:
        errs.append("model and prompt_version are required")
    last = con.execute("SELECT MAX(at) FROM reviews WHERE status='accepted'").fetchone()[0]
    if last is not None and now - last < MIN_GAP_S:
        raise Rejected([f"a review was recorded {int((now - last) / 60)} minutes ago; "
                        "one per hour is enough, stop here"])
    if "actions" not in raw:
        errs.append("actions is required; send an empty list to do nothing")
    forecasts = _parse_forecasts(raw.get("forecasts"), snap, errs)
    events = _parse_events(raw.get("events", []), snap, errs)
    actions = _parse_actions(con, raw.get("actions", []), events, snap, held_back, errs)
    if errs:
        raise Rejected(errs)

    rid = con.execute(
        "INSERT INTO reviews(at,status,model,prompt_version,source,summary,raw) "
        "VALUES(?,?,?,?,?,?,?)", (now, "accepted", model, version, source,
                                  _text(raw.get("summary")), json.dumps(raw)[:20_000])).lastrowid
    for f in forecasts:
        con.execute("INSERT INTO forecasts(review_id,at,symbol,horizon_h,p_up,p_flat,p_down,"
                    "p_large,reason,flat_band,large_band,price) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                    (rid, now, f["symbol"], f["horizon_h"], f["p_up"], f["p_flat"], f["p_down"],
                     f["p_large"], f["reason"], f["flat_band"], f["large_band"], f["price"]))
    for e in events:
        con.execute("INSERT INTO events(review_id,first_seen_at,event_key,kind,title,happened_at,"
                    "urls,symbols,expected,btc_price,coin_price,moves) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,'{}')",
                    (rid, now, e["event_key"], e["kind"], e["title"], e["happened_at"],
                     json.dumps(e["urls"]), json.dumps(e["symbols"]), e["expected"],
                     e["btc_price"], e["coin_price"]))
    for a in actions:
        # A new cut ends any raise; a repeat of a running action replaces it, so
        # the two never count twice and an extension always has its own forecast.
        con.execute(
            "UPDATE actions SET ended_at=?, ended_by=? WHERE ended_at IS NULL AND expires_at>? "
            "AND ((kind=? AND symbol IS ? AND side IS ? AND strategy IS ?) "
            "     OR direction='raise')",
            (now, f"review {rid}", now, a["kind"], a["symbol"], a["side"], a["strategy"]))
    for a in actions:
        con.execute("INSERT INTO actions(review_id,kind,direction,symbol,side,strategy,started_at,"
                    "expires_at,basis,reason) VALUES(?,?,?,?,?,?,?,?,?,?)",
                    (rid, a["kind"], a["direction"], a["symbol"], a["side"], a["strategy"],
                     a["started_at"], a["expires_at"], a["basis"], a["reason"]))
    return {"accepted": True, "review_id": rid, "forecasts": len(forecasts),
            "events": len(events), "actions": len(actions),
            "note": "Recorded and locked. The live engine ignores the actions."}


# ── forecast score ──────────────────────────────────────────────────────────


def _boot_mean(vals: Sequence[float], days: Sequence[int]) -> Dict[str, Any]:
    """Mean with a 95% range from resampling whole UTC days."""
    v = np.asarray(vals, dtype=np.float64)
    out: Dict[str, Any] = {"n": len(v), "days": len(set(days)),
                           "mean": round(float(v.mean()), 5) if len(v) else None,
                           "ci_low": None, "ci_high": None}
    if out["days"] < MIN_DAYS_FOR_CI:
        return out
    _, idx = np.unique(np.asarray(days), return_inverse=True)
    k = int(idx.max()) + 1
    s, c = np.bincount(idx, weights=v, minlength=k), np.bincount(idx, minlength=k)
    picks = np.random.default_rng(SEED).integers(0, k, (BOOT_N, k))
    lo, hi = np.percentile(s[picks].sum(1) / c[picks].sum(1), [2.5, 97.5])
    out["ci_low"], out["ci_high"] = round(float(lo), 5), round(float(hi), 5)
    return out


def score_forecasts(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Brier error against always quoting how often each outcome happened.

    The base rate is taken from the same scored rows, so it has hindsight the
    AI did not: a harder rival than any guess that could have been made live.
    ``edge`` above zero means the AI was better. Hourly forecasts overlap, so
    the range resamples days, never rows.
    """
    out: Dict[str, Any] = {}
    pooled: List[Tuple[float, int]] = []
    for group in [f"btc_{h}h" for h in HORIZONS_H] + ["coins"]:
        sel = [r for r in rows if r["status"] == "scored" and (
            r["symbol"] != BTC if group == "coins"
            else r["symbol"] == BTC and group == f"btc_{r['horizon_h']}h")]
        if not sel:
            out[group] = {"n": 0}
            continue
        p = np.array([[r["p_up"], r["p_flat"], r["p_down"]] for r in sel])
        y = np.array([[r["outcome"] == o for o in ("up", "flat", "down")] for r in sel], float)
        pl = np.array([r["p_large"] for r in sel])
        yl = np.array([float(r["large"]) for r in sel])
        days = [int(r["at"] // DAY) for r in sel]
        err, base = ((p - y) ** 2).sum(1), ((y.mean(0) - y) ** 2).sum(1)
        edge = base - err
        out[group] = {
            "n": len(sel), "error": round(float(err.mean()), 4),
            "plain_guess_error": round(float(base.mean()), 4),
            "edge": _boot_mean(edge, days),
            "large_move_edge": _boot_mean((yl.mean() - yl) ** 2 - (pl - yl) ** 2, days),
            "happened": {o: round(float(y[:, i].mean()), 3)
                         for i, o in enumerate(("up", "flat", "down"))},
            "large_share": round(float(yl.mean()), 3),
        }
        if group != "coins":
            pooled += list(zip(edge.tolist(), days))
    out["btc_all"] = (_boot_mean([e for e, _ in pooled], [d for _, d in pooled])
                      if pooled else {"n": 0, "days": 0, "mean": None,
                                      "ci_low": None, "ci_high": None})
    return out


# ── action score ────────────────────────────────────────────────────────────


def trades_from(delivered: Iterable[Dict[str, Any]],
                held_back: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """Closed signals as plain rows, net of the round trip.

    Delivered signals are priced from what a user could get
    (``entry_fidelity.rebase``). Held-back rows were never sent, so they carry
    the engine's own price and are kept apart.
    """
    from src.entry_fidelity import rebase

    out: List[Dict[str, Any]] = []
    skipped = {"undated": 0, "no_fill_price": 0, "held_back_unscored": 0}
    for r in delivered:
        opened, closed = _num(r.get("dispatch_timestamp")), _num(r.get("terminal_outcome_timestamp"))
        pnl = _num(r.get("pnl_pct"))
        if not opened or not closed or pnl is None:
            skipped["undated"] += 1
            continue
        rb = rebase(entry=_num(r.get("entry")) or 0.0, pnl_pct=pnl,
                    direction=r.get("direction"), observed_entry=r.get("first_observed_price"),
                    observation_stale=bool(r.get("first_observed_stale")),
                    outcome_label=r.get("outcome_label"), averaged=r.get("averaged"),
                    first_entry_price=r.get("first_entry_price"))
        if not rb.ok or rb.rebased_be_at_fill_pct is None:
            skipped["no_fill_price"] += 1
            continue
        out.append({"at": opened, "symbol": str(r.get("symbol") or "").upper(),
                    "side": _side(r.get("direction")), "strategy": "", "held": False,
                    "net": rb.rebased_be_at_fill_pct - FEE_PCT})
    for r in held_back:
        at, pnl = _num(r.get("emitted_at")), _num(r.get("pnl_pct"))
        if at is None or pnl is None or r.get("closed_at") is None:
            skipped["held_back_unscored"] += 1
            continue
        out.append({"at": at, "symbol": str(r.get("symbol") or "").upper(),
                    "side": _side(r.get("side")),
                    "strategy": str(r.get("setup_class") or "").upper(), "held": True,
                    "net": pnl - FEE_PCT})
    out.sort(key=lambda x: x["at"])
    return {"rows": out, "skipped": skipped}


def _side(v: Any) -> str:
    return str(getattr(v, "value", v) or "").upper().rsplit(".", 1)[-1]


class _Book:
    """Trades as arrays, so a few hundred random replays stay cheap."""

    def __init__(self, rows: Sequence[Dict[str, Any]]) -> None:
        self.at = np.array([r["at"] for r in rows], dtype=np.float64)
        self.net = np.array([r["net"] for r in rows], dtype=np.float64)
        self.symbol = np.array([r["symbol"] for r in rows], dtype=object)
        self.side = np.array([r["side"] for r in rows], dtype=object)
        self.strategy = np.array([r["strategy"] for r in rows], dtype=object)
        self.held = np.array([r["held"] for r in rows], dtype=bool)

    def weights(self, actions: Sequence[Dict[str, Any]],
                starts: Optional[Sequence[float]] = None) -> np.ndarray:
        """Size each trade would have had: 1 as sent, 0 skipped, 0 if held back.

        Cuts combine by the smallest size and always beat a raise.
        """
        cut = np.ones(len(self.at))
        up = np.where(self.held, 0.0, 1.0)
        for i, a in enumerate(actions):
            t0 = a["started_at"] if starts is None else starts[i]
            t1 = t0 + (a["ended_at"] or a["expires_at"]) - a["started_at"]
            m = np.zeros(len(self.at), dtype=bool)
            m[np.searchsorted(self.at, t0):np.searchsorted(self.at, t1)] = True
            k = a["kind"]
            if k == "pause_coin":
                m &= self.symbol == a["symbol"]
            elif k in ("block_side", "release_strategy"):
                m &= self.side == a["side"]
            if k == "release_strategy":
                up[m & self.held & (self.strategy == a["strategy"])] = 1.0
            elif k == "raise_size":
                up[m & ~self.held] = RAISE_FACTOR
            else:
                cut[m] = np.minimum(cut[m], 0.5 if k == "halve_size" else 0.0)
        return np.where(cut < 1.0, cut * np.where(self.held, 0.0, 1.0), up)


def _drawdown(vals: np.ndarray) -> float:
    if not len(vals):
        return 0.0
    c = np.concatenate([[0.0], np.cumsum(vals)])
    return float((np.maximum.accumulate(c) - c).max())


def simple_rule(start: float, now: float) -> List[Dict[str, Any]]:
    """The rival that needs no AI: pause around every scheduled release."""
    return [{"kind": "pause_market", "symbol": None, "side": None, "strategy": None,
             "started_at": e["at"] - SIMPLE_BEFORE_H * HOUR,
             "expires_at": e["at"] + SIMPLE_AFTER_H * HOUR, "ended_at": None}
            for e in macro_calendar.all_events() if start <= e["at"] <= now]


def _episodes(actions: Sequence[Dict[str, Any]]) -> int:
    """Actions that overlap or touch are one episode, not several proofs."""
    n, end = 0, -1.0
    for a in sorted(actions, key=lambda x: x["started_at"]):
        if a["started_at"] > end:
            n += 1
        end = max(end, a["ended_at"] or a["expires_at"])
    return n


def score_actions(rows: Sequence[Dict[str, Any]], actions: Sequence[Dict[str, Any]],
                  direction: str, start: float, now: float) -> Dict[str, Any]:
    """What one direction's actions did to the engine's own signals."""
    acts = [a for a in actions if a["direction"] == direction]
    book = _Book([r for r in rows if start <= r["at"] <= now])
    base = np.where(book.held, 0.0, 1.0)
    w = book.weights(acts)
    hit, kept = w != base, (w == base) & ~book.held
    day = (book.at // DAY).astype(int)
    out: Dict[str, Any] = {
        "actions": len(acts), "episodes": _episodes(acts),
        "signals": int((~book.held).sum()), "affected": int(hit.sum()),
        "change_total_pct": round(float(((w - base) * book.net).sum()), 2),
        "affected_avg_net_pct": _boot_mean(book.net[hit], day[hit].tolist()),
        "kept_avg_net_pct": round(float(book.net[kept].mean()), 4) if kept.any() else None,
        "gap": {"mean": None, "ci_low": None, "ci_high": None},
        "worst_fall_engine_pct": round(_drawdown(base * book.net), 2),
        "worst_fall_with_ai_pct": round(_drawdown(w * book.net), 2),
        "simple_rule": None, "random": None,
    }
    if hit.any() and kept.any():
        out["gap"] = _gap(book.net, hit, kept, day)
    if not acts or not hit.any():
        return out
    sign = 1.0 if direction == "raise" else -1.0  # a good cut hits bad trades
    mine = float(book.net[hit].mean())
    if direction == "cut":
        sm = book.weights(simple_rule(start, now)) != base
        out["simple_rule"] = {
            "affected": int(sm.sum()),
            "avg_net_pct": round(float(book.net[sm].mean()), 4) if sm.any() else None,
            "beaten": bool(mine < book.net[sm].mean()) if sm.any() else None}
    else:
        everyone = float(book.net[~book.held].mean()) if (~book.held).any() else None
        out["simple_rule"] = {
            "affected": int((~book.held).sum()),
            "avg_net_pct": None if everyone is None else round(everyone, 4),
            "beaten": None if everyone is None else bool(mine > everyone)}
    # Same actions at the same hour of other days. Fewer than a week of days
    # gives too few other days to draw from.
    span = int((now - start) // DAY)
    if span >= 7:
        rng, draws = np.random.default_rng(SEED), []
        for _ in range(RANDOM_DRAWS):
            starts = [start + (a["started_at"] - start + int(rng.integers(1, span)) * DAY)
                      % (span * DAY) for a in acts]
            m = book.weights(acts, starts) != base
            if m.any():
                draws.append(float(book.net[m].mean()))
        if len(draws) >= RANDOM_DRAWS // 2:
            d = np.array(draws)
            as_good = float((sign * d >= sign * mine).mean())
            out["random"] = {"draws": len(d), "avg_net_pct": round(float(d.mean()), 4),
                             "share_as_good": round(as_good, 3), "beaten": as_good <= 0.05}
    return out


def _gap(net: np.ndarray, hit: np.ndarray, kept: np.ndarray, day: np.ndarray) -> Dict[str, Any]:
    """Affected average minus kept average, resampling whole days together."""
    out: Dict[str, Any] = {"mean": round(float(net[hit].mean() - net[kept].mean()), 4),
                           "ci_low": None, "ci_high": None}
    if len(np.unique(day[hit])) < MIN_DAYS_FOR_CI:
        return out
    _, idx = np.unique(day, return_inverse=True)
    k = int(idx.max()) + 1
    cells = np.stack([np.bincount(idx, weights=x, minlength=k) for x in
                      (net * hit, hit.astype(float), net * kept, kept.astype(float))], axis=1)
    s = cells[np.random.default_rng(SEED).integers(0, k, (BOOT_N, k))].sum(1)
    ok = (s[:, 1] > 0) & (s[:, 3] > 0)
    lo, hi = np.percentile(s[ok, 0] / s[ok, 1] - s[ok, 2] / s[ok, 3], [2.5, 97.5])
    out["ci_low"], out["ci_high"] = round(float(lo), 4), round(float(hi), 4)
    return out


# ── the report: scores, pass marks, stop rules ──────────────────────────────


def coverage(times: Sequence[float], start: float, now: float) -> Dict[str, Any]:
    """Hours that got a review, over the last two weeks or since the start."""
    since = max(start, now - 14 * DAY)
    first, last = int(since // CADENCE_S), int(now // CADENCE_S)
    # The hour in progress is not missed yet.
    due = max(0, last - first)
    got = len({int(t // CADENCE_S) for t in times if first <= int(t // CADENCE_S) < last})
    missed = due - got
    return {"due": due, "done": got, "missed": missed,
            "missed_share": round(missed / due, 4) if due else None,
            "full_window": now - start >= 14 * DAY}


def _marks(direction: str, days: float, fc: Dict[str, Any],
           ac: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Each pass mark as value / needed / ok. ``None`` means not enough data yet."""
    need = PASS[direction]
    edge, gap, avg = fc["btc_all"], ac["gap"], ac["affected_avg_net_pct"]
    if direction == "cut":
        result = {"name": "Skipped trades did worse than kept trades",
                  "value": gap["mean"], "needed": "95% range below 0",
                  "ok": None if gap["ci_high"] is None else gap["ci_high"] < 0}
    else:
        result = {"name": "Added or enlarged trades made money", "value": avg["mean"],
                  "needed": "95% range above 0",
                  "ok": None if avg["ci_low"] is None else avg["ci_low"] > 0}
    simple, rnd = ac["simple_rule"] or {}, ac["random"] or {}
    fall = ac["worst_fall_with_ai_pct"]
    limit = round(ac["worst_fall_engine_pct"] * need["max_dd_ratio"], 2)
    return [
        {"name": "Days", "value": round(days, 1), "needed": need["days"],
         "ok": days >= need["days"]},
        {"name": "Affected signals", "value": ac["affected"], "needed": need["affected"],
         "ok": ac["affected"] >= need["affected"]},
        {"name": "Separate episodes", "value": ac["episodes"], "needed": need["episodes"],
         "ok": ac["episodes"] >= need["episodes"]},
        {"name": "Forecasts beat the plain guess", "value": edge["mean"],
         "needed": "95% range above 0",
         "ok": None if edge["ci_low"] is None else edge["ci_low"] > 0},
        result,
        {"name": "Beats the simple rule", "value": simple.get("avg_net_pct"),
         "needed": "better average", "ok": simple.get("beaten")},
        {"name": "Beats random actions", "value": rnd.get("share_as_good"),
         "needed": "at most 5% as good", "ok": rnd.get("beaten")},
        {"name": "Worst fall", "value": fall, "needed": f"at most {limit}",
         "ok": fall <= limit + 1e-9 if ac["affected"] else None},
    ]


def report(snap: Dict[str, Any], delivered: Iterable[Dict[str, Any]],
           held_back: Iterable[Dict[str, Any]], *, path: Optional[str] = None,
           recent: int = 30) -> Dict[str, Any]:
    now = snap["now"]
    with _LOCK:
        con = _connect(path)
        try:
            resolve(con, snap)
            con.commit()
            reviews = [dict(r) for r in con.execute(
                "SELECT id,at,status,errors,model,prompt_version,summary FROM reviews ORDER BY at")]
            fcs = [dict(r) for r in con.execute("SELECT * FROM forecasts ORDER BY at")]
            acts = [dict(r) for r in con.execute("SELECT * FROM actions ORDER BY started_at")]
            events = [_event_out(r) for r in con.execute(
                "SELECT * FROM events ORDER BY first_seen_at DESC LIMIT ?", (recent,))]
        finally:
            con.close()
    good = [r for r in reviews if r["status"] == "accepted"]
    out: Dict[str, Any] = {
        "applied": False,
        "what": "Hidden test. The live engine ignores every action listed here.",
        "as_of": now, "fee_pct": FEE_PCT, "reviews": len(good),
        "rejected": len(reviews) - len(good), "test": None, "earlier_tests": [],
        "recent_events": events,
    }
    if not good:
        return out
    trades = trades_from(delivered, held_back)
    # A cohort is an unbroken run of one model and one prompt version: going back
    # to an old version starts again, because the reader has seen results since.
    runs: List[List[Dict[str, Any]]] = []
    for r in good:
        if runs and all(runs[-1][-1][k] == r[k] for k in ("model", "prompt_version")):
            runs[-1].append(r)
        else:
            runs.append([r])
    for i, run in enumerate(runs):
        end = runs[i + 1][0]["at"] if i + 1 < len(runs) else now
        out["earlier_tests"].append(_cohort(run, end, fcs, acts, trades["rows"]))
    out["test"] = test = out["earlier_tests"].pop()
    test["stop"] = _stop_reasons(test)
    test["skipped_signals"] = trades["skipped"]
    names = {r["id"]: r for r in good}
    out["running_actions"] = [a for a in acts if a["ended_at"] is None and a["expires_at"] > now]
    out["recent_actions"] = acts[::-1][:recent]
    out["recent_reviews"] = [
        dict(r, forecasts=[f for f in fcs if f["review_id"] == r["id"]])
        for r in list(names.values())[::-1][:recent]]
    out["recent_rejections"] = [dict(r, errors=json.loads(r["errors"] or "[]"))
                                for r in reviews[::-1] if r["status"] == "rejected"][:5]
    return out


def _cohort(run: List[Dict[str, Any]], end: float, fcs: List[Dict[str, Any]],
            acts: List[Dict[str, Any]], trades: List[Dict[str, Any]]) -> Dict[str, Any]:
    ids, start = {r["id"] for r in run}, run[0]["at"]
    mine = [f for f in fcs if f["review_id"] in ids]
    own = [a for a in acts if a["review_id"] in ids]
    days = (end - start) / DAY
    fc = score_forecasts(mine)
    out: Dict[str, Any] = {
        "model": run[0]["model"], "prompt_version": run[0]["prompt_version"],
        "started_at": start, "last_review_at": run[-1]["at"], "days": round(days, 2),
        "reviews": len(run), "coverage": coverage([r["at"] for r in run], start, end),
        "forecast_status": {s: sum(f["status"] == s for f in mine)
                            for s in ("open", "scored", "insufficient")},
        "forecasts": fc,
    }
    for d in ("cut", "raise"):
        res = score_actions(trades, own, d, start, end)
        res["pass_marks"] = _marks(d, days, fc, res)
        res["passed"] = all(m["ok"] is True for m in res["pass_marks"])
        out[d] = res
    return out


def _stop_reasons(test: Dict[str, Any]) -> List[str]:
    out = []
    edge = test["forecasts"]["btc_all"]
    if test["days"] >= 60 and edge["ci_high"] is not None and edge["ci_high"] < 0:
        out.append("After 60 days the forecasts are clearly worse than the plain guess.")
    cov = test["coverage"]
    if cov["full_window"] and (cov["missed_share"] or 0.0) > MISSED_STOP_SHARE:
        out.append(f"{cov['missed']} of {cov['due']} hourly reviews were missed in two weeks.")
    return out


# ── what the AI reads ───────────────────────────────────────────────────────


def _event_out(r: sqlite3.Row) -> Dict[str, Any]:
    d = dict(r)
    for k in ("urls", "symbols", "moves"):
        d[k] = json.loads(d[k] or "null")
    return d


def memory(snap: Dict[str, Any], *, kind: Optional[str] = None, symbol: Optional[str] = None,
           text: Optional[str] = None, limit: int = 20,
           path: Optional[str] = None) -> Dict[str, Any]:
    """The diary, filtered then cut, newest first, with what the market did next."""
    with _LOCK:
        con = _connect(path)
        try:
            resolve(con, snap)
            con.commit()
            rows = [_event_out(r) for r in con.execute(
                "SELECT * FROM events ORDER BY first_seen_at DESC")]
        finally:
            con.close()
    want = (text or "").lower()
    rows = [r for r in rows if (not kind or r["kind"] == kind)
            and (not symbol or symbol in (r["symbols"] or []))
            and (not want or want in (r["title"] + " " + r["event_key"]).lower())]
    limit = max(1, min(int(limit), 100))
    return {"matches": len(rows), "events": rows[:limit],
            "note": "moves: % change 1, 4, 12 and 24 hours after we first saw it. An hour "
                    "not listed has not ended yet; null means we hold no price for it."}


def _chg(c: np.ndarray, n: int) -> Optional[float]:
    return round(float(c[-1] / c[-1 - n] - 1.0) * 100.0, 2) if len(c) > n and c[-1 - n] > 0 else None


def pack(snap: Dict[str, Any], *, delivered: Sequence[Dict[str, Any]],
         open_signals: Sequence[Dict[str, Any]], unlocks: Dict[str, Any],
         held_back: Sequence[Tuple[str, str]], deriv: Dict[str, Dict[str, Any]],
         path: Optional[str] = None) -> Dict[str, Any]:
    """Everything a review needs in one read, so a run stays short."""
    now = snap["now"]
    coins, stale = [], []
    for sym in sorted(set(snap["universe"]) | {BTC}):
        h1 = closed_bars(snap["bars"].get(sym, {}).get("1h"), "1h", now * 1000.0)
        fr = bar_freshness(h1, "1h", now * 1000.0)
        if not fr.get("readable") or fr.get("stale") or len(h1["close"]) < 169:  # type: ignore[index]
            stale.append(sym)
            continue
        c, v = h1["close"], h1["volume"]  # type: ignore[index]
        week = float(v[-168:].mean())
        d = deriv.get(sym) or {}
        coins.append({"symbol": sym, "price": float(c[-1]),
                      "chg_1h": _chg(c, 1), "chg_4h": _chg(c, 4), "chg_24h": _chg(c, 24),
                      "chg_7d": _chg(c, 168),
                      "atr_1h_pct": None if (a := _atr_pct(h1)) is None else round(a, 3),
                      "volume_24h_vs_7d": round(float(v[-24:].mean()) / week, 2) if week > 0 else None,
                      "funding": d.get("funding"), "oi_chg_24h_pct": d.get("oi_chg_24h_pct")})
    coins.sort(key=lambda r: (r["symbol"] != BTC, -abs(r["chg_24h"] or 0.0)))
    alts = [r["chg_24h"] for r in coins if r["symbol"] != BTC and r["chg_24h"] is not None]
    with _LOCK:
        con = _connect(path)
        try:
            resolve(con, snap)
            con.commit()
            last = [dict(r) for r in con.execute(
                "SELECT symbol,horizon_h,at,p_up,p_flat,p_down,p_large,status,ret_pct,outcome,large "
                "FROM forecasts WHERE symbol=? AND status='scored' ORDER BY at DESC LIMIT 24", (BTC,))]
            scored = [dict(r) for r in con.execute("SELECT * FROM forecasts WHERE status='scored'")]
            running = [dict(r) for r in _active(con, now)]
            events = [_event_out(r) for r in con.execute(
                "SELECT * FROM events WHERE first_seen_at>=? ORDER BY first_seen_at DESC LIMIT 40",
                (now - 7 * DAY,))]
        finally:
            con.close()
    rows = trades_from(delivered, [])["rows"]

    def _book(hours: float) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for side in ("LONG", "SHORT"):
            net = [r["net"] for r in rows if r["side"] == side and r["at"] >= now - hours * HOUR]
            out[side] = {"closed": len(net), "avg_net_pct": round(sum(net) / len(net), 3)
                         if net else None}
        return out

    return {
        "as_of": now, "as_of_utc": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(now)),
        "bitcoin_live_price": _last_price(snap, BTC),
        "alts_up_24h_share": round(sum(x > 0 for x in alts) / len(alts), 3) if alts else None,
        "coins": coins, "coins_without_fresh_data": stale,
        "us_calendar": macro_calendar.window(now, back_h=24, ahead_h=7 * 24),
        "insider_unlocks": unlocks,
        "engine": {"open_signals": list(open_signals), "last_24h": _book(24), "last_7d": _book(168),
                   "held_back_strategies": [{"strategy": s, "side": d} for s, d in held_back]},
        "running_actions": running, "diary_last_7_days": events,
        "your_last_scored_bitcoin_forecasts": last,
        "your_record": score_forecasts(scored),
        "rules": {"btc_flat_and_large_pct": {f"{h}h": BTC_BANDS[h] for h in HORIZONS_H},
                  "actions": {k: {"direction": d, "max_hours": h, "needs": t}
                              for k, (d, h, t) in ACTIONS.items()},
                  "event_kinds": EVENT_KINDS, "max_events": MAX_EVENTS,
                  "max_actions": MAX_ACTIONS, "max_coins": MAX_COIN_FORECASTS},
    }


def deriv_rows(now: float) -> Dict[str, Dict[str, Any]]:
    """Latest funding and 24h open-interest change from the hourly recorder's file."""
    from src import derivatives_recorder

    path = derivatives_recorder.get_recorder().path
    if not os.path.exists(path):
        return {}
    hist: Dict[str, List[Tuple[int, Any, Any]]] = {}
    con = sqlite3.connect(path, timeout=5)
    try:
        for s, h, oi, f in con.execute(
                "SELECT symbol, hour_ms, oi_coin, funding_rate FROM deriv_hourly "
                "WHERE hour_ms>=? ORDER BY hour_ms", (int((now - 26 * HOUR) * 1000),)):
            hist.setdefault(s, []).append((h, oi, f))
    finally:
        con.close()
    out = {}
    for s, pts in hist.items():
        oi = [(h, v) for h, v, _ in pts if v]
        # Under 20 hours apart is not a day's change: unknown, not zero.
        full = len(oi) > 1 and oi[-1][0] - oi[0][0] >= 20 * 3_600_000
        out[s] = {"funding": pts[-1][2],
                  "oi_chg_24h_pct": round((oi[-1][1] / oi[0][1] - 1) * 100, 2) if full else None}
    return out


# ── liveness ────────────────────────────────────────────────────────────────


def health(path: Optional[str] = None, *, now: Optional[float] = None) -> Tuple[bool, str]:
    """Reviews were arriving and stopped. Never started, or idle two days, is a choice."""
    path = path or DEFAULT_PATH
    now = time.time() if now is None else now
    if not os.path.exists(path):
        return True, "no review yet"
    con = sqlite3.connect(path, timeout=5)
    try:
        times = [r[0] for r in con.execute(
            "SELECT at FROM reviews WHERE status='accepted' ORDER BY at DESC LIMIT 1")]
    finally:
        con.close()
    if not times:
        return True, "no review yet"
    age = (now - times[0]) / HOUR
    if age > 48:
        return True, f"idle for {age:.0f}h: treated as switched off"
    return age <= 3.0, f"last review {age:.1f}h ago, one expected every hour"
