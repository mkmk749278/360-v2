"""A NAMED catalog of engine diagnostics and safe actions — never a shell.

Owner, 2026-08-19: *"what amount send commands to vps from ops, then you can
directly interact with engine send commands accordingly fix problems"*.

The answer is a catalog, not a command line, and the reason is specific rather
than general caution. The owner's own security argument is that the Binance key
is IP-whitelisted to this box, futures-only, and cannot withdraw — which is
correct against a **stolen** key used from anywhere else, and does not apply to
code executing *on* the whitelisted host. Futures permission is not
symbol-scoped either. So arbitrary execution here does not risk a withdrawal; it
risks a position. A fixed catalog with no shell, no eval and no interpolated
arguments is what keeps a leaked read-only code to disclosure and disruption.

**Two kinds, and the split is the whole safety argument:**

* ``read`` — observes and returns. No mutation, anywhere.
* ``action`` — mutates something **reversible and off the money path**: flush a
  measurement ledger, drop a rebuildable cache, force a snapshot publish,
  re-seed one symbol's candles from REST.

**What is deliberately absent, and must stay absent.** Nothing here places,
cancels or modifies an order; reads a key or any secret; touches the kill
switch, auto-execution mode, position FSM or per-user settings; or writes
anything a subscriber sees. Those live in ``/control`` behind the owner's own
login with a PRG confirm and an audit row, and that is not an accident of
layering — it is the audit trail. ``tests/test_diag_catalog.py`` asserts the
absence structurally rather than trusting this paragraph.

Every entry fails open with a NAMED reason: a diagnostic that raises must not
take down the loop it is describing, and "could not read" must never render as
a zero.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional

from src.utils import get_logger

log = get_logger(__name__)

#: Substrings that may never appear in an entry key. Not a security control on
#: their own — the catalog is an allow-list, which is the control — but a
#: tripwire for the next person adding an entry, asserted in the test suite.
FORBIDDEN_IN_KEY = ("order", "key", "secret", "withdraw", "kill", "mode", "close")


@dataclass
class Entry:
    key: str
    label: str
    kind: str                      # "read" | "action"
    summary: str
    fn: Callable[["Ctx"], Dict[str, Any]]
    #: What this changes, in the operator's words. Empty for a read — and the
    #: test asserts every action has one, because "reversible" is a claim
    #: somebody has to have written down and be accountable for.
    effect: str = ""
    needs: List[str] = field(default_factory=list)
    #: Slow, pure work on the entry's payload, run in a worker thread by
    #: :func:`run_async`. ``fn`` runs in the event loop and must stay cheap: it
    #: copies what it needs out of engine state, and ``offload`` does the rest
    #: (e.g. rendering a chart) without blocking the loop or touching live
    #: buffers from another thread.
    offload: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None


@dataclass
class Ctx:
    """Everything an entry may touch, passed in rather than imported.

    Entries take the engine through this object so a missing collaborator is a
    named refusal rather than an AttributeError halfway through a mutation.
    """
    engine: Any
    args: Dict[str, Any]

    def need(self, *path: str) -> Any:
        obj = self.engine
        for part in path:
            obj = getattr(obj, part, None)
            if obj is None:
                raise LookupError(f"engine has no {'.'.join(path)}")
        return obj


def actions_enabled() -> bool:
    """Read the switch at CALL time, never at import.

    A module-level snapshot would freeze whatever the process booted with, and
    the point of the switch is that the owner can close the action half without
    a redeploy.
    """
    from config import DIAG_ACTIONS_ENABLED

    return bool(DIAG_ACTIONS_ENABLED)


_REGISTRY: Dict[str, Entry] = {}


def register(entry: Entry) -> None:
    if entry.key in _REGISTRY:
        raise ValueError(f"duplicate diag catalog key: {entry.key}")
    _REGISTRY[entry.key] = entry


def catalog() -> List[Dict[str, Any]]:
    """The catalog as data, for ops to render. One writer, one reader.

    Ops never keeps its own list of what exists — that is the drifting-mirror
    defect this system has paid for under several names. A page renders what
    this returns, and an entry ops has never heard of still appears.
    """
    on = actions_enabled()
    return [
        {"key": e.key, "label": e.label, "kind": e.kind,
         "summary": e.summary, "effect": e.effect, "needs": e.needs,
         # Rendered so a switched-off action reads as OFF rather than as
         # missing: "not on offer" and "not available today" have different
         # next moves, and a vanished entry looks like a deploy problem.
         "enabled": True if e.kind == "read" else on}
        for e in sorted(_REGISTRY.values(), key=lambda e: (e.kind != "read", e.key))
    ]


def run(key: str, engine: Any, args: Optional[Dict[str, Any]] = None, *,
        _offload: bool = True) -> Dict[str, Any]:
    """Execute one catalog entry by name. Unknown names are refused, not guessed.

    An entry's ``offload`` runs inline here, which blocks the caller. The
    queue consumer uses :func:`run_async`, which runs it in a thread.
    """
    entry = _REGISTRY.get(key)
    if entry is None:
        return {"ok": False, "key": key, "error": "unknown catalog entry",
                "known": sorted(_REGISTRY)}
    # The action switch is enforced HERE, at the only place an entry can run —
    # never only where the list is rendered. A control that hides a button and
    # still honours the request is a control in appearance only, and this path
    # is reachable by anything holding the endpoint.
    if entry.kind == "action" and not actions_enabled():
        return {"ok": False, "key": key, "kind": entry.kind, "label": entry.label,
                "error": "actions are switched off (DIAG_ACTIONS_ENABLED=false)",
                "result": {}}
    t0 = time.perf_counter()
    try:
        payload = entry.fn(Ctx(engine=engine, args=dict(args or {})))
        if _offload and entry.offload is not None:
            payload = entry.offload(payload)
        ok, err = True, ""
    except LookupError as exc:          # a collaborator this process does not have
        payload, ok, err = {}, False, f"unavailable: {exc}"
    except Exception as exc:            # noqa: BLE001 — reported, never raised at the loop
        log.exception("diag catalog entry {} failed", key)
        payload, ok, err = {}, False, f"{type(exc).__name__}: {exc}"
    return {
        "ok": ok, "key": key, "kind": entry.kind, "label": entry.label,
        "error": err, "result": payload,
        "took_sec": round(time.perf_counter() - t0, 3),
        "ran_at": time.time(),
    }


async def run_async(key: str, engine: Any,
                    args: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """:func:`run`, with the entry's ``offload`` in a worker thread.

    The cheap half (``fn``) still runs in the loop, so engine state is only
    ever read from the loop's own thread. A failure in the threaded half is
    reported the same way as one in ``fn``.
    """
    import asyncio

    out = run(key, engine, args, _offload=False)
    # Time this entry held the event loop. Everything else in the engine waits
    # on it, so it is published apart from the total (2026-12-05).
    out["loop_sec"] = out.get("took_sec")
    entry = _REGISTRY.get(key)
    if not out.get("ok") or entry is None or entry.offload is None:
        return out
    t0 = time.perf_counter()
    try:
        out["result"] = await asyncio.to_thread(entry.offload, out["result"])
    except Exception as exc:            # noqa: BLE001 — reported, never raised at the loop
        log.exception("diag catalog entry {} offload failed", key)
        out.update(ok=False, result={}, error=f"{type(exc).__name__}: {exc}")
    out["took_sec"] = round(float(out.get("took_sec") or 0.0)
                            + time.perf_counter() - t0, 3)
    return out


# ---------------------------------------------------------------------------
# READ entries — observe and return. No mutation anywhere below this line.
# ---------------------------------------------------------------------------

def _scan_executor(ctx: Ctx) -> Dict[str, Any]:
    """Is the scan executor queued, and can its workers actually run?

    The engine breached a 120s deadline on 2026-08-19 while using 1.2 of a 3.2
    core quota. Capacity was not the constraint, and the two candidates —
    GIL-bound Python across the workers, or I/O waits inside a timed stage —
    are told apart by whether work is QUEUED while cores sit idle.
    """
    ex = ctx.need("_scanner", "_scan_executor")
    q = getattr(ex, "_work_queue", None)
    threads = getattr(ex, "_threads", None)
    return {
        "max_workers": getattr(ex, "_max_workers", None),
        "threads_alive": sum(1 for t in (threads or []) if t.is_alive()) if threads else None,
        "queue_depth": q.qsize() if q is not None else None,
        "note": (
            "queue_depth persistently > 0 with CPU well under quota is the "
            "GIL-bound signature; a shallow queue with long stages points at I/O"
        ),
    }


def _firestore_reads(ctx: Ctx) -> Dict[str, Any]:
    """Which call sites are spending the Firestore daily read allowance.

    Documents, not calls — Firestore bills per document returned, so a
    collection-group query is not one read.  ``per_day`` extrapolates from this
    process's uptime against the 50,000/day no-cost quota that ran out at
    00:41 UTC on 2026-09-02 and took auto-trade down for every user.

    Reports which PROCESS it describes: in isolated mode the engine and the api
    container keep separate counters, and the api one serves every surface the
    owner reads.
    """
    from src import firestore_reads as _fsr

    out = dict(_fsr.snapshot())
    out["project"] = _fsr.project_total_per_day()
    # The read gates added for the 1,000-member target (2026-09-24), each
    # with its own counters so "it is saving reads" is a reading, not a
    # claim.  Assembled by the census module from what each gate registered,
    # so this entry names no money-path module.
    out["read_gates"] = _fsr.read_gates()
    return out


def _ip_weight(ctx: Ctx) -> Dict[str, Any]:
    """Binance per-IP request weight: peaks, and which signed calls spend it.

    USDⓈ-M futures allows 2,400 weight/min per IP and this engine has exactly
    one whitelisted IP. The 2026-09-01 outage was that budget spent on
    per-user GETs. New orders (``POST /fapi/v1/order``) cost 0 IP weight per
    Binance's docs; the reconciler's per-user ``positionRisk`` poll does not,
    so this is the number that grows with live subscribers. Measurement only.
    """
    from src import ip_weight_census as _ipw

    return _ipw.snapshot()


def _firestore_projection(ctx: Ctx) -> Dict[str, Any]:
    """What today's reads cost at the 1,000-member auto-trade target.

    Every per-user read is invisible at one user.  ``worker_manager``'s roster
    scan cost 1,440 reads a day on this account and 1.44 MILLION at the target,
    and nothing in the console, the bill or the census said so — a cost model
    that only describes today cannot stop the bill it exists to stop.

    Arithmetic on a measurement, not a measurement.  Each site is marked
    ``scales_with_members`` from what the CODE does, and an unrecognised site is
    assumed to scale, which is the safe direction: a flat site wrongly scaled
    overstates a bill somebody then checks, while a per-user site wrongly called
    flat is invisible until the subscribers arrive.

    ``current_members`` defaults to 1.  Pass the real connected-key count for a
    reading that is not an upper bound.
    """
    from src import firestore_reads as _fsr

    try:
        members = int(ctx.args.get("members") or _fsr.TARGET_MEMBERS)
    except (TypeError, ValueError):
        members = _fsr.TARGET_MEMBERS
    try:
        current = int(ctx.args.get("current_members") or 1)
    except (TypeError, ValueError):
        current = 1
    out = _fsr.project(members=members, current_members=current)
    # Other processes that publish their census (the signing service), each
    # projected by the same rule; ``peers_readable`` False means Redis could
    # not be asked — not that nothing else reads.
    peers = _fsr.peers()
    readable = bool(peers.pop("_readable", False))
    own_role = out.get("process_role")
    out["other_processes"] = {
        role: _fsr.project_snapshot(snap, members, current)
        for role, snap in peers.items()
        if isinstance(snap, dict) and role != own_role
    }
    out["peers_readable"] = readable
    out["project_projected_per_day"] = out["projected_per_day"] + sum(
        int(v.get("projected_per_day") or 0)
        for v in out["other_processes"].values()
    )
    return out


def _control_generation(ctx: Ctx) -> Dict[str, Any]:
    """Is the cross-process invalidation channel alive?

    The three control documents are no longer re-read on a TTL; a write bumps a
    Redis generation and every reader drops its cache on the next tick.  That
    makes a dead channel invisible in the ordinary case — the defensive TTL
    still converges, just minutes late — so the counters are the only thing
    that can say the kill switch is converging on the slow path.

    ``bumps`` climbing with ``polls`` at zero means the readers are not
    listening; ``poll_failures`` climbing means Redis is refusing, and every
    flip is then bounded by the TTL rather than by the tick.
    """
    from src import control_generation as _gen

    return _gen.stats()


def _edge_store_internals(ctx: Ctx) -> Dict[str, Any]:
    """What is actually inside an edge-store cell, and what does it cost to write?

    Measured 2026-08-19: the file is ~39 MB over ~11,261 cells, so the average
    cell is ~3.5 KB — about 7x a synthetic cell of 50 floats. Serialising it
    holds the GIL for ~1.85s, and `asyncio.to_thread` does not free the loop for
    that, so payload size is the direct lever. This says where the bytes are.
    """
    from src.strategy_edge import get_strategy_edge_store

    store = get_strategy_edge_store()
    with getattr(store, "_lock"):
        records = dict(getattr(store, "_records"))
    lens = sorted((len(v) for v in records.values()), reverse=True)
    biggest = sorted(records.items(), key=lambda kv: -len(kv[1]))[:10]
    return {
        "cells": len(records),
        "records_total": sum(lens),
        "window": getattr(store, "_window", None),
        "cell_len_max": lens[0] if lens else 0,
        "cell_len_median": lens[len(lens) // 2] if lens else 0,
        "cells_at_window": sum(1 for n in lens if n >= (getattr(store, "_window", 0) or 0)),
        "biggest_cells": [{"cell": " | ".join(map(str, k)), "records": len(v)} for k, v in biggest],
        "flush_health": store.flush_health(),
    }


def _path_scorecard(ctx: Ctx) -> Dict[str, Any]:
    """Every ``(setup_class, side)`` of the DELIVERED book, graded.

    The 2026-08-13 retirements were decided off exactly this analysis and it
    was run by hand, once. Between then and now the only per-path number
    anywhere was an unqualified mean on a page — which is what made the
    2026-08-30 regression unreadable: the delivered book went from
    +0.506%/trade to -0.113%/trade with no surface able to say which path, if
    any, was responsible.

    Read ``cells_drawn`` and the floor before any interval. The floor is
    applied BEFORE the interval on purpose: the worst-looking cell in the
    current window is three trades with an interval excluding zero, and
    ranking on the interval would put a path one click from retirement on the
    strength of three bad days.

    Names retirement candidates; retires nothing. `path_retirement` is the
    arming surface and it stays the owner's.
    """
    from dataclasses import asdict

    from src import path_scorecard

    tracker = ctx.need("_performance_tracker")
    rows = [asdict(r) for r in list(getattr(tracker, "_records", []))]
    return path_scorecard.summarise(rows)


def _entry_fidelity(ctx: Ctx) -> Dict[str, Any]:
    """The stamped entry against the price that actually existed at dispatch.

    ``Signal.entry`` is the close of the candle the evaluator triggered on, and
    every number this engine publishes about a trade divides by it. The order
    goes out seconds later, and on a continuation setup price has usually kept
    moving in the signal's direction over those seconds — so the stamped entry
    is systematically better than the price available, and the difference is
    booked as profit.

    Measured against Binance's own 1m tape (2026-09-07, 605 of the 652 rows
    closed in the 30 days to 09-06): mean drift **+0.226%**, already moved with
    the trade on **67%** of rows, and the book's **+0.342%/trade** is
    **+0.118%** when the same exits are priced from the tape. This entry is
    that measurement, live and continuous, from the engine's own stamps.

    Read COVERAGE first. The observation is knowable exactly once, so rows
    closed before the stamp shipped can never be rebased — they are counted
    under ``refusals``, never averaged in as zero drift, and until the window
    behind the stamp fills, ``priced`` being small is the honest state rather
    than a fault.

    Changes nothing: the rebased book is published beside the recorded one and
    no gate reads either. One obvious action was priced and withdrawn the same
    day — refusing signals whose mark had already moved past the stamped entry
    drops rows carrying −91.4% of BOOK PnL and **+20.0% of REAL PnL**.
    """
    from dataclasses import asdict

    from src import entry_fidelity

    tracker = ctx.need("_performance_tracker")
    records = list(getattr(tracker, "_records", []))
    rows = [asdict(r) for r in records]
    recent = rows[-500:]
    clamped = sum(
        1 for r in rows if float(r.get("max_favorable_excursion_pct") or 0.0) == 0.0
    )
    # The floor, in one number: rows whose clamped MFE reads exactly 0.00 while
    # the unclamped peak beside it is negative are rows where "+0.00%" was
    # never a measurement. Only stamped rows can answer, so it is reported
    # against its own denominator rather than against the book.
    stamped_peak = [r for r in rows if r.get("peak_pnl_pct") is not None]
    floor_rows = sum(
        1
        for r in stamped_peak
        if float(r.get("max_favorable_excursion_pct") or 0.0) == 0.0
        and float(r.get("peak_pnl_pct") or 0.0) < 0.0
    )
    return {
        "all_time": entry_fidelity.summarise(rows),
        "last_500": entry_fidelity.summarise(recent),
        "mfe_clamp": {
            "rows": len(rows),
            "mfe_exactly_zero": clamped,
            "mfe_exactly_zero_pct": (
                round(100.0 * clamped / len(rows), 1) if rows else 0.0
            ),
            "rows_with_unclamped_peak": len(stamped_peak),
            "zero_mfe_with_negative_peak": floor_rows,
            "note": (
                "A row with MFE 0.00 and a negative peak never went favourable "
                "at all — the 0.00 was the floor, not a reading. Rows without "
                "an unclamped peak predate the stamp and cannot say."
            ),
        },
    }


def _dispatch_refinement(ctx: Ctx) -> Dict[str, Any]:
    """Refinement rules, their live modes and counters; rows copied for the join.

    The join (``offload``) reads the closed-signal record and scores each rule's
    flagged rows against the rows on its paths it kept — at the record and at
    the user's fill. ``fn`` only copies, so the loop never pays for the join.
    Also carries the chase gate's counters from the scanner, because the two
    halves of the 2026-12-10 change are read together.
    """
    from dataclasses import asdict

    from src import dispatch_refinement

    out: Dict[str, Any] = dispatch_refinement.snapshot()
    # The scanner's ``_suppression_counters`` is cleared every scan cycle, so
    # these come from ``dispatch_refinement.gate_counts`` — per boot, written
    # at the same reject sites. The first cut read the scanner's dict and
    # showed 0 in production (2026-12-10).
    counters = dispatch_refinement.gate_counts()
    from src.staleness_v2 import StalenessV2Params

    out["chase_gate"] = {
        "reported": True,
        # The value the gate is using now: a value stored from ops outlives a
        # changed default, and nothing else on this page would show it.
        "max_frac_in_force": StalenessV2Params.from_config().toward_tp_max_frac,
        "rejected_by_setup": {
            k.split(":", 1)[1]: v for k, v in counters.items()
            if k.startswith("dispatch_chase:")
        },
        "adverse_drift_rejected_by_setup": {
            k.split(":", 1)[1]: v for k, v in counters.items()
            if k.startswith("dispatch_staleness_v2:")
        },
        "v1_rejected_by_setup": {
            k.split(":", 1)[1]: v for k, v in counters.items()
            if k.startswith("dispatch_staleness:")
        },
        "evaluated": counters.get("staleness_v2_evaluated", 0),
        "note": ("Per boot. 'evaluated' counts candidates V2 judged (it skips "
                 "one with no dispatch-time price). Forward outcomes of refused "
                 "chases: the suppression audit, gate 'dispatch_chase', "
                 "anchored at the dispatch-time price."),
    }
    for r in out["rules"]:
        r["enqueue_rejected_by_setup"] = {
            k.split(":", 1)[1]: v for k, v in counters.items()
            if k.startswith(f"{r['gate']}:")
        }
    tracker = getattr(ctx.engine, "_performance_tracker", None)
    out["_rows"] = [asdict(r) for r in list(getattr(tracker, "_records", []) or [])]
    out["record_reported"] = tracker is not None
    return out


def _dispatch_refinement_join(payload: Dict[str, Any]) -> Dict[str, Any]:
    from src import dispatch_refinement

    rows = payload.pop("_rows", [])
    payload["outcomes"] = dispatch_refinement.outcomes(rows)
    return payload


def _candle_census(ctx: Ctx) -> Dict[str, Any]:
    """Per-timeframe bucket census, and how many sit at the 1,000-bar cap.

    A capped bucket used to serve frozen indicators forever; the content key
    fixed that, and this is how much of the book was ever exposed.
    """
    from src.historical_data import _MAX_CANDLES_PER_BUCKET as cap

    store = ctx.need("data_store")
    # HistoricalDataStore keeps its buckets in ``candles``. The first cut read
    # ``_data`` / ``data`` — neither exists — so this entry raised on every run
    # in production (found 2026-11-19 while building the analyst read model).
    data = (getattr(store, "candles", None) or getattr(store, "_data", None)
            or getattr(store, "data", None))
    if data is None:
        raise LookupError("data store exposes no bucket map")
    import time as _time

    from src.analyst_snapshot import TF_MS, bar_freshness, closed_bars

    now_ms = _time.time() * 1000.0
    per_tf: Dict[str, Dict[str, Any]] = {}
    worst: Dict[str, List[tuple]] = {}
    # Buckets of pairs that rotated out of the universe stay in the store and
    # freeze by definition. The first cut of this census pooled them, and
    # ~430 dead symbols made every timeframe read "mostly stale" (2026-11-19).
    pm = getattr(ctx.engine, "pair_mgr", None)
    universe = set(getattr(pm, "pairs", None) or {})
    outside = 0
    for symbol, tfs in dict(data).items():
        if universe and symbol not in universe:
            outside += 1
            continue
        for tf, cd in dict(tfs).items():
            closes = cd.get("close") if isinstance(cd, dict) else None
            n = len(closes) if closes is not None else 0
            row = per_tf.setdefault(str(tf), {"buckets": 0, "at_cap": 0, "empty": 0,
                                              "stale": 0, "undated": 0})
            row["buckets"] += 1
            if n >= cap:
                row["at_cap"] += 1
            if n == 0:
                row["empty"] += 1
                continue
            if tf not in TF_MS:
                continue
            # Staleness on CLOSED bars, the same test the analyst uses: a
            # bucket two or more closes behind is stale (2026-11-19 — 1d/1w
            # had no live writer and froze across restarts).
            fr = bar_freshness(closed_bars(cd, tf, now_ms), tf, now_ms)
            if not fr.get("readable"):
                row["undated"] += 1
            elif fr.get("stale"):
                row["stale"] += 1
                worst.setdefault(tf, []).append((fr["bars_behind"], str(symbol)))
    stalest = {tf: [{"symbol": sym, "bars_behind": b}
                    for b, sym in sorted(rows, reverse=True)[:10]]
               for tf, rows in worst.items()}
    scanner = getattr(ctx.engine, "_scanner", None)
    counters = dict(getattr(scanner, "_suppression_counters", {}) or {})
    htf = {k.split(":", 1)[1]: v for k, v in counters.items()
           if k.startswith("htf_refresh:")}
    return {"bucket_cap": cap, "scope": "universe" if universe else "whole_store",
            "universe_size": len(universe), "symbols_outside_universe": outside,
            "per_timeframe": per_tf, "stalest": stalest,
            "htf_refresh": htf or None,
            # None has two causes and only one is "old engine": right after a
            # restart the refresher has not completed its first scan cycle.
            "htf_refresh_note": ("None = no refresher cycle has completed since boot "
                                 "(or an engine predating it)"
                                 if not htf else "counters since boot")}


def _deriv_recorder(ctx: Ctx) -> Dict[str, Any]:
    """The hourly derivatives recorder's state, read in the engine process."""
    from src import derivatives_recorder as _dr

    return _dr.summary()


# The analyst ledger reads below are SQLite work over the whole ledger (the
# outcomes summary resamples every day of it). They touch no engine state, so
# ``fn`` only copies the arguments and ``offload`` does the read in a worker
# thread. Run in the loop, as they were until 2026-12-05, a ledger write lock
# held by the walk could park the event loop for up to ``timeout=10`` per
# connect, and every queued diag request behind it timed out together.


def _analyst_plans(ctx: Ctx) -> Dict[str, Any]:
    """Recent analyst plans: the argument here, the read in ``offload``."""
    return {"limit": int(ctx.args.get("limit") or 5)}


def _analyst_plans_read(prep: Dict[str, Any]) -> Dict[str, Any]:
    from src import analyst_plan as _ap

    return _ap.get_ledger().recent(int(prep["limit"]))


def _analyst_submit_plan(ctx: Ctx) -> Dict[str, Any]:
    """Validate and record a plan. Writes the analyst ledger and nothing else."""
    from src import analyst_plan as _ap

    return _ap.submit(ctx.args.get("plan"), ctx.engine,
                      source=str(ctx.args.get("source") or "unknown"))


def _analyst_scan(ctx: Ctx) -> Dict[str, Any]:
    """Every universe pair, one compact row: the analyst's own triage."""
    from src import analyst_charts as _ac

    return _ac.scan(ctx.engine)


def _analyst_chart(ctx: Ctx) -> Dict[str, Any]:
    """Raw closed bars for one pair. Arguments are pattern- and set-bound."""
    import re as _re

    from src import analyst_charts as _ac

    symbol = str(ctx.args.get("symbol") or "").upper()
    if not _re.fullmatch(r"[A-Z0-9]{2,20}USDT", symbol):
        return {"readable": False, "reason": "symbol must look like XXXUSDT"}
    _note_analyst_read(symbol, "chart")
    tf = str(ctx.args.get("tf") or "1h")
    try:
        bars = int(ctx.args.get("bars") or _ac.DEFAULT_BARS)
    except (TypeError, ValueError):
        bars = _ac.DEFAULT_BARS
    return _ac.chart(ctx.engine, symbol, tf, bars)


def _symbol_arg(ctx: Ctx) -> Optional[str]:
    import re as _re

    symbol = str(ctx.args.get("symbol") or "").upper()
    return symbol if _re.fullmatch(r"[A-Z0-9]{2,20}USDT", symbol) else None


def _note_analyst_read(symbol: str, kind: str) -> None:
    """Remember which per-coin reads preceded a plan (Phase 1e stamps)."""
    from src import analyst_pair_book

    if symbol:
        analyst_pair_book.note_read(symbol, kind)


def _analyst_book(ctx: Ctx) -> Dict[str, Any]:
    """The analyst's memory of one coin: the argument here, the read in ``offload``."""
    symbol = _symbol_arg(ctx)
    if symbol is None:
        return {"readable": False, "reason": "symbol must look like XXXUSDT"}
    _note_analyst_read(symbol, "book")
    return {"symbol": symbol}


def _analyst_book_read(prep: Dict[str, Any]) -> Dict[str, Any]:
    if "symbol" not in prep:          # the refusal from ``fn`` passes through
        return prep
    from src import analyst_pair_book as _pb

    return _pb.pair_book(prep["symbol"])


def _analyst_flow(ctx: Ctx) -> Dict[str, Any]:
    """Liquidations, footprint, CVD, depth, volume profile and derivatives."""
    from src import analyst_flow as _af

    symbol = _symbol_arg(ctx)
    if symbol is None:
        return {"readable": False, "reason": "symbol must look like XXXUSDT"}
    _note_analyst_read(symbol, "flow")
    return _af.pair_flow(ctx.engine, symbol)


def _analyst_profile(ctx: Ctx) -> Dict[str, Any]:
    """How one coin behaves: BTC beta, volatility, character, regimes."""
    from src import analyst_profile as _ap

    symbol = _symbol_arg(ctx)
    if symbol is None:
        return {"readable": False, "reason": "symbol must look like XXXUSDT"}
    _note_analyst_read(symbol, "profile")
    return _ap.pair_profile(ctx.engine, symbol)


def _analyst_chart_image(ctx: Ctx) -> Dict[str, Any]:
    """Copy the bars for a rendered chart; the PNG is drawn in ``offload``."""
    from src import analyst_chart_image as _aci

    symbol = _symbol_arg(ctx)
    if symbol is None:
        return {"readable": False, "reason": "symbol must look like XXXUSDT"}
    _note_analyst_read(symbol, "image")
    return _aci.prepare(ctx.engine, symbol, str(ctx.args.get("tf") or "1h"),
                        ctx.args.get("bars") or _aci.DEFAULT_BARS,
                        ctx.args.get("levels"))


def _render_chart_image(prep: Dict[str, Any]) -> Dict[str, Any]:
    from src import analyst_chart_image as _aci

    return _aci.render(prep)


def _analyst_outcomes(ctx: Ctx) -> Dict[str, Any]:
    """Per-arm outcomes of the analyst's setups: nothing to copy, read in ``offload``."""
    return {}


def _analyst_outcomes_read(prep: Dict[str, Any]) -> Dict[str, Any]:
    from src import analyst_walk as _aw

    return _aw.summary()


def _analyst_feed(ctx: Ctx) -> Dict[str, Any]:
    """Each accepted analyst setup as a signal card: the argument here, the read in ``offload``."""
    try:
        limit = int(ctx.args.get("limit") or 100)
    except (TypeError, ValueError):
        limit = 100
    return {"limit": limit}


def _diag_timing(ctx: Ctx) -> Dict[str, Any]:
    """How long each diag request waited, held the loop and ran; loop stalls."""
    from src import diag_consumer

    return diag_consumer.timing_snapshot()


def _analyst_feed_read(prep: Dict[str, Any]) -> Dict[str, Any]:
    from src import analyst_walk as _aw

    return _aw.feed(int(prep["limit"]))


def _desk(ctx: Ctx) -> Dict[str, Any]:
    """The Desk payload, built the same way the snapshot writer builds it."""
    from src import desk as _d

    return _d.build(ctx.engine)


def _loop_snapshot(ctx: Ctx) -> Dict[str, Any]:
    """Scan-cycle, writer, edge-store and host counters in one read."""
    from src.api.snapshot_writer import _host_resources, _loop_health

    return {"loop_health": _loop_health(ctx.engine), "host_resources": _host_resources()}


def _ai_governor(ctx: Ctx) -> Dict[str, Any]:
    """The AI Trade Governor's live state — bounds, budgets, arms and refusals.

    Read from the ENGINE process on purpose. The api container has never
    evaluated a candidate and cannot see the arms or the position index, so a
    version of this assembled there would report a healthy zero
    (`INDEX COLD`, and the promotion census before it).
    """
    from src.execution import ai_governor as _aig

    return _aig.build_diag()


def _ai_governor_scorecard(ctx: Ctx) -> Dict[str, Any]:
    """Every governor thesis against what the signal actually did.

    Separate from `read.ai_governor` because it parses the closed-signal record
    off disk, and a read that touches the filesystem does not belong on the
    entry an operator hits during an incident.

    It is NOT separate because the parse was slow: measured on the deployed
    engine, this entry answers in 0.145s while the light one timed out during
    warm-up and answered in 0.001s once settled. That earlier claim was a
    confident causal story written from two samples, and it is corrected in
    `ai_governor.build_scorecard`'s docstring rather than deleted.
    """
    from src.execution import ai_governor as _aig

    return _aig.build_scorecard()


def _ai_governor_paired(ctx: Ctx) -> Dict[str, Any]:
    """The governor's effect measured AGAINST the engine's own exit, per row.

    Distinct from `read.ai_governor_scorecard`, and the distinction is the
    whole point rather than a filing decision. The scorecard joins the
    closed-signal record, which — while apply is OFF — records what happened
    *without* any intervention, so for the SL and panic arms it is structurally
    silent on what acting would have produced and says so by name
    (`arm_undecidable_while_dark`).

    This entry reads the arm ledger instead, where every row carries BOTH exits
    walked over one set of bars under one set of fill rules: the geometry a
    verdict edited, and the geometry the evaluator shipped. That is a paired
    delta, so it is an effect estimate rather than a selection statistic.

    Assembled in the ENGINE. The api container has never stepped an arm.
    """
    from src import ai_governor_live as _cf

    return _cf.build_diag()


def _unlock_shorts(ctx: Ctx) -> Dict[str, Any]:
    """The unlock-short dark lane from the process that runs it.

    Statuses, the calendar's own freshness and last error, per-boot counters
    (vendor calls, deferrals, refusals by name) and the rows still owed a
    verdict. The ops page reads the ledger FILE; this reads the live object,
    so a disagreement between them says the flush stopped.
    """
    from src import unlock_shorts

    ledger = unlock_shorts.get_ledger()
    out = unlock_shorts.summary(ledger)
    out["health"] = list(unlock_shorts.health(ledger=ledger))
    keep = ("row_id", "status", "entry_due_ts", "exit_due_ts", "fraction",
            "selected", "bars_behind", "stalled", "last_miss_reason")
    owed = unlock_shorts.S_OPEN, unlock_shorts.S_SCHEDULED
    out["owed"] = [
        {k: r.get(k) for k in keep}
        for r in sorted(ledger.by_status(*owed), key=lambda r: float(r.get("entry_due_ts") or 0))[:40]
    ]
    return out


def _fail_open(ctx: Ctx) -> Dict[str, Any]:
    """Every fail-open exception site and its count — the silent-failure ledger."""
    from src import fail_open

    snap = getattr(fail_open, "snapshot", None)
    if not callable(snap):
        raise LookupError("fail_open exposes no snapshot()")
    return {"sites": snap()}


def _asyncio_tasks(ctx: Ctx) -> Dict[str, Any]:
    """Which engine tasks exist, and which have died.

    A task that raised and was never awaited disappears silently; the loop keeps
    running with one of its legs gone.
    """
    import asyncio

    try:
        tasks = asyncio.all_tasks()
    except RuntimeError as exc:
        raise LookupError(f"no running loop in this process: {exc}") from exc
    rows = []
    for t in tasks:
        rows.append({
            "name": t.get_name(),
            "done": t.done(),
            "cancelled": t.cancelled() if t.done() else False,
        })
    return {"count": len(rows), "tasks": sorted(rows, key=lambda r: r["name"])}


def _reconciler_protection_counts() -> Dict[str, Any]:
    """The reconciler's stop-less-position counters, or a named absence."""
    from src.execution import reconciler as _rec

    inst = _rec.get_instance()
    if inst is None:
        return {"reported": False, "why": "no reconciler in this process"}
    return {"reported": True, **dict(getattr(inst, "protection_counts", {}))}


def _coindcx(ctx: Ctx) -> Dict[str, Any]:
    """CoinDCX venue health plus the newest position records, with their stop
    state and last error.

    Added 2026-09-28: a live CoinDCX position sat with no stop and the only
    place its record could be read was the owner-only ops page, so a
    diagnosing session could not see which of protect / reconcile / exit had
    failed.  Uids are shortened to a prefix — enough to tell users apart,
    not enough to identify one.
    """
    from src.venues.coindcx import positions as _pos
    from src.venues.coindcx import reconciler as _rec

    rows = []
    for p in _pos.get_store().recent(limit=30):
        rows.append({
            "user": (p.uid or "")[:6],
            "signal_id": p.signal_id,
            "symbol": p.symbol,
            "side": p.side,
            "state": p.state,
            "margin_currency": p.margin_currency,
            "leverage": p.leverage,
            "qty": p.qty,
            "entry_filled": p.entry_filled,
            "sl_price": p.sl_price,
            "tp_price": p.tp_price,
            "sl_resting": p.sl_resting,
            "tp_resting": p.tp_resting,
            "has_position_id": bool(p.position_id),
            "liquidation_price": p.liquidation_price,
            "close_reason": p.close_reason,
            "last_error": p.last_error,
            "source": p.source,
            "created_at": p.created_at,
            "updated_at": p.updated_at,
            "closed_at": p.closed_at,
        })
    return {"venue": _rec.status_snapshot(), "records": rows}


def _analyst_market(ctx: Ctx) -> Dict[str, Any]:
    """BTC regime, altcoin breadth, session, macro-calendar readability.

    Step 1 of ``docs/AI_ANALYST_SPEC_2026_11_19.md``. Pure assembly over the
    data store; no network or Firestore read.
    """
    from src import analyst_snapshot

    ctx.need("data_store")
    return analyst_snapshot.market_context(ctx.engine)


def _analyst_pair(ctx: Ctx) -> Dict[str, Any]:
    """One pair as the analyst sees it: freshness, ATR, trend, level menu, unlocks."""
    from src import analyst_snapshot

    symbol = str(ctx.args.get("symbol") or "").upper().strip()
    if not symbol or not symbol.isalnum():
        return {"refused": "a single alphanumeric symbol is required",
                "given": ctx.args.get("symbol")}
    ctx.need("data_store")
    return analyst_snapshot.pair_snapshot(ctx.engine, symbol)


def _analyst_watchlist(ctx: Ctx) -> Dict[str, Any]:
    """Pairs near a strong level, best first. A shortlist, never a signal."""
    from src import analyst_snapshot

    ctx.need("data_store")
    return analyst_snapshot.watchlist(ctx.engine)


def _dispatch_funnel(ctx: Ctx) -> Dict[str, Any]:
    """Where every delivered signal went, per user, since boot.

    Owner, 2026-08-31: *"seems to be every signal is not trading in binance
    don't know why some hit trading"*. Both fan-outs have counted their own
    outcomes all along and neither published the breakdown anywhere: the
    live one's ``dispatch_totals()`` had a single consumer — a blackout
    probe whose healthy message printed ``attempts`` and ``fanouts`` and
    neither the placed count nor the skip reasons — and the paper one had no
    counters at all until this change.

    Reads two module-level dicts. Touches no order, no key and no position.
    """
    from src.execution import paper_book_registry as _paper
    from src.execution import signal_dispatch as _live

    live = _live.dispatch_totals()
    paper = _paper.paper_dispatch_totals()
    _boot = getattr(ctx.engine, "_boot_time", 0.0)

    def _split(totals: Dict[str, float], prefix: str) -> Dict[str, float]:
        return {
            k.split(":", 1)[1]: v
            for k, v in totals.items()
            if k.startswith(prefix) and v > 0
        }

    live_attempts = float(live.get("attempts_total", 0.0))
    live_placed = float(live.get("placed_total", 0.0))
    return {
        # Counters are monotonic SINCE BOOT and reset on every restart, so a
        # small number here is a young process rather than a quiet tape. The
        # uptime is beside them because reading one without the other is how
        # a restart reads as a blackout.
        "uptime_sec": round(
            max(0.0, time.monotonic() - float(_boot or 0.0)) if _boot else 0.0,
            1,
        ),
        "live": {
            "fanouts": float(live.get("fanouts_total", 0.0)),
            "fanouts_with_users": float(
                live.get("fanouts_with_users_total", 0.0)
            ),
            "fanouts_empty_roster": float(
                live.get("fanouts_empty_roster_total", 0.0)
            ),
            "placed": live_placed,
            "rejected": live_attempts - live_placed,
            # Skipped users never reach the order path, so they write no
            # per-user row and are invisible to the app's activity card for
            # every reason except the two per-signal preferences. This is
            # the only place the account-level ones are counted at all.
            "skipped": float(live.get("skipped_total", 0.0)),
            "skip_reasons": _split(live, "skip:"),
            "reject_classes": _split(live, "rejected:"),
        },
        # Engine-initiated closes since boot (2026-09-24).  ``failed`` is a
        # position the engine wanted out of that is still open, with its
        # stop still resting, owed a reconciler retry — see the
        # ``pending_close`` liveness probe for the ones that stay owed.
        "closes": _live.close_counts(),
        "stop_protection": _reconciler_protection_counts(),
        "paper": {
            "fanouts": float(paper.get("fanouts_total", 0.0)),
            "fanouts_with_users": float(
                paper.get("fanouts_with_users_total", 0.0)
            ),
            "considered": float(paper.get("considered_total", 0.0)),
            "opened": float(paper.get("opened_total", 0.0)),
            "skipped": float(paper.get("skipped_total", 0.0)),
            "skip_reasons": _split(paper, "skip:"),
            "reject_classes": _split(paper, "rejected:"),
        },
        "note": (
            "live.skipped counts users the dispatcher declined BEFORE the "
            "order path; only path_pref and regime_pref persist a per-user "
            "row (the account-level ones would be one Firestore write per "
            "fan-out per non-live user forever). paper.fanouts stays at 0 "
            "unless the engine-wide auto-execution mode is 'paper' — the "
            "per-user paper books are that mode's order manager, so a mode "
            "change stops them without stopping live dispatch."
        ),
    }


for _e in (
    Entry("read.scan_executor", "Scan executor queue", "read",
          "Worker count, live threads and queued work — tells a GIL-bound loop "
          "from an I/O-bound one.", _scan_executor),
    Entry("read.firestore_reads", "Firestore read census", "read",
          "Document reads per call site against the 50k/day no-cost quota — "
          "which loop is spending the allowance, and in which process.",
          _firestore_reads),
    Entry("read.firestore_projection", "Firestore cost at 1,000 members", "read",
          "Today's measured reads scaled to the auto-trade target, split into "
          "the sites that grow with subscribers and the ones that do not, "
          "against the 50k/day free allowance.", _firestore_projection),
    Entry("read.ip_weight", "Binance IP request weight", "read",
          "Per-minute peaks of Binance's X-MBX-USED-WEIGHT-1M against the "
          "2,400/min futures ban line, split public vs signed, plus signed "
          "calls per path and distinct users this hour — what one more live "
          "user costs.", _ip_weight),
    Entry("read.control_generation", "Control invalidation channel", "read",
          "Bumps, polls and failures on the Redis generation that replaced the "
          "5s TTLs — says whether a kill-switch flip converges on the tick or "
          "on the slow defensive bound.", _control_generation),
    Entry("read.ai_governor", "AI Trade Governor", "read",
          "Arms, verdict mix, refusals by name, spend against the daily cap, "
          "and whether the panic arm's position ceiling is set — it refuses "
          "while that is zero. Carries `blindness` — how much context the recent "
          "verdicts actually had, book and flow counted apart because their "
          "fixes differ, with `since_boot` beside the pooled tail so a fix "
          "that just deployed is not hidden under the rows it replaced. "
          "Deliberately does NOT carry the scorecard: that parses "
          "the closed-signal record off disk and belongs in its own entry, so "
          "the arms and bounds stay readable when the record is large or slow.",
          _ai_governor),
    Entry("read.ai_governor_scorecard", "AI Governor scorecard", "read",
          "Every governor thesis graded against the closed-signal record — one "
          "thesis per signal, per arm, with the MAINTAIN baseline computed on "
          "the same rows and the round trip charged to both sides. No blended "
          "across-arm figure: while apply is off, only ADJUST_TP is an effect "
          "estimate and the rest publish a named undecidable state. Reads and "
          "parses `signal_performance.json`, so it is the SLOW entry of the "
          "pair — kept apart from `read.ai_governor` for exactly that reason.",
          _ai_governor_scorecard),
    Entry("read.ai_governor_paired", "AI Governor vs the engine's exits", "read",
          "The one comparison the scorecard cannot make: what each edited "
          "signal did under the governor's geometry against what the SAME "
          "signal did under the engine's own, walked over identical bars. "
          "Paired per row, so there is no population to select — which is what "
          "the +2.5%-vs--0.5% split on the scorecard is and is not. Per arm and "
          "never pooled. Read `unpairable` and `agreement_violations` before "
          "any mean: the first says which rows the baseline could not score, "
          "and the second must be zero — a MAINTAIN-only signal edits nothing, "
          "so its two walks are required to agree exactly.",
          _ai_governor_paired),
    Entry("read.edge_store", "Edge store internals", "read",
          "Cell count, record counts and the biggest cells — where the 39 MB "
          "of serialisation cost lives.", _edge_store_internals),
    Entry("read.path_scorecard", "Per-path verdict — delivered book", "read",
          "Every (setup_class, side) of the delivered book with n, distinct "
          "symbols, net %, a symbol-clustered 95% interval and a verdict — the "
          "standing version of the hand-run analysis the August retirements "
          "were decided from. The sample floor is applied BEFORE the interval, "
          "so a three-trade cell whose interval excludes zero reads "
          "INSUFFICIENT rather than LOSES. Names retirement candidates and "
          "retires nothing.",
          _path_scorecard),
    Entry("read.entry_fidelity", "Entry fidelity — stamp vs tape", "read",
          "The stamped entry against the price that actually existed at "
          "dispatch, the drift that gap books as profit, and the same book "
          "rebased beside it. Coverage first.", _entry_fidelity),
    Entry("read.dispatch_refinement", "Dispatch refinement — chase gate + per-path rules", "read",
          "Each refinement rule (2026-12-10): mode (enforce/shadow/off), "
          "evaluated / passed / would-reject / enforced / unknown / capped "
          "counts, and the outcome of the rows it flagged against the rows it "
          "kept, at the record and at the user's fill. Plus the chase gate's "
          "rejections by setup. Rows closed before the stamp are 'unstamped', "
          "never 'kept'.",
          _dispatch_refinement, offload=_dispatch_refinement_join),
    Entry("read.candle_census", "Candle bucket census", "read",
          "Per timeframe, over the scanned universe: buckets, how many sit at "
          "the 1,000-bar cap, stale/undated, the stalest symbols, and the 1d/1w "
          "refresher's counters. Rotated-out symbols are counted, not graded.",
          _candle_census),
    Entry("read.deriv_history", "Derivatives recorder", "read",
          "Hourly OI (coin), funding, premium and taker-volume recorder: armed "
          "or not, the last cycle (rows, misses by reason, declared weight) and "
          "what the SQLite file holds. Default OFF; arm after one watched cycle.",
          _deriv_recorder),
    Entry("read.analyst_plans", "Analyst — recent plans", "read",
          "The last few plans the hourly analyst submitted: each setup accepted "
          "or rejected with its named reason, the resolved entry/stop/targets, "
          "and rejection totals by reason. Read-only.",
          _analyst_plans, offload=_analyst_plans_read),
    Entry("read.analyst_scan", "Analyst — whole-universe scan", "read",
          "One compact row per universe pair: price, change 1h/4h/24h/7d, 1h-ATR %, "
          "24h volume surge, position in the 7-day range, funding and 24h OI change. "
          "The analyst's own triage of every coin. Read-only.",
          _analyst_scan),
    Entry("read.analyst_chart", "Analyst — raw chart", "read",
          "Closed OHLCV bars with taker-buy share for one pair (args: symbol, tf "
          "15m/1h/4h/1d, bars <= 300) plus 48h of hourly OI, funding and premium. "
          "No indicators: the structure read is the analyst's. Read-only.",
          _analyst_chart),
    Entry("read.analyst_flow", "Analyst — pair order flow", "read",
          "Who is trading one pair (arg: symbol): recent long/short liquidations "
          "and clusters, a buy/sell volume-by-price ladder from the tick footprint "
          "(40 pairs), 15m CVD changes, live book depth and imbalance (40 pairs), "
          "volume profile and funding/OI. Each block says whether it could be read. "
          "Read-only.",
          _analyst_flow),
    Entry("read.analyst_book", "Analyst — pair book", "read",
          "The analyst's memory of one coin (arg: symbol): every level it marked and "
          "how price treated it (respected / broke / swept and reclaimed / untested), "
          "its own earlier notes labelled as hypotheses, and its last setups there. "
          "Read-only.",
          _analyst_book, offload=_analyst_book_read),
    Entry("read.analyst_profile", "Analyst — pair profile", "read",
          "How one coin behaves (arg: symbol), from stored candles: beta and "
          "correlation to BTC (1h, 4h, split on BTC up and down bars, last 48h), "
          "volatility percentile and wick share, trending vs mean-reverting, "
          "breakout follow-through, returns by BTC regime, liquidity, funding/OI "
          "context and unlocks. Every figure carries its n. Read-only.",
          _analyst_profile),
    Entry("read.analyst_chart_image", "Analyst — rendered chart", "read",
          "The same closed bars as the raw chart, drawn as a candlestick PNG with "
          "volume (args: symbol, tf 15m/1h/4h/1d, bars 20-200, optional levels to "
          "draw, at most 10). Rendered in a worker thread. Read-only.",
          _analyst_chart_image, offload=_render_chart_image),
    Entry("read.analyst_outcomes", "Analyst — plan outcomes (dark)", "read",
          "Every accepted setup walked forward on 5m bars, per arm (analyst limit, "
          "plan tranches, market at submit, no trade): n, win rate, average net of "
          "a 0.07% round trip, with and without the top 1%. Realized per setup "
          "posted: an unfilled limit earns 0.00%. Split by setup type and by bias. "
          "Read n first.",
          _analyst_outcomes, offload=_analyst_outcomes_read),
    Entry("read.analyst_feed", "Analyst — signal feed (dark)", "read",
          "Every accepted analyst setup as a signal: symbol, side, entry/stop/"
          "targets, scenario and p_target, its state (pending, active, TP hit, SL "
          "hit, time exit, not filled) and net PnL from the dark walk, with the "
          "market and fixed-rule arms beside it (arg: limit <= 300). Ops-only; "
          "reaches no subscriber or order. Read-only.",
          _analyst_feed, offload=_analyst_feed_read),
    Entry("read.desk", "Desk — what the app's Desk tab reads", "read",
          "The analyst desk exactly as GET /api/desk serves it: latest brief and "
          "its freshness, BTC context, the plan log, setups with their walk state, "
          "and the forward-measured record. Display only. Read-only.", _desk),
    Entry("read.diag_timing", "Diag channel timing + loop stalls", "read",
          "Every diag request since boot, per entry: queue wait, time holding the "
          "event loop, total run time, and how many answered after the API had "
          "given up. Beside it, an independent loop-lag sampler with its recent "
          "stalls. Read this when a tool says the engine did not answer. Read-only.",
          _diag_timing),
    Entry("read.loop", "Loop + host counters", "read",
          "Scan cycle, snapshot writer, edge store and CPU-against-quota in one "
          "read.", _loop_snapshot),
    Entry("read.unlock_shorts", "Unlock-short dark lane", "read",
          "The unlock short measured forward: statuses, calendar freshness and "
          "its last error, vendor calls and deferrals this boot, and every row "
          "still owed a verdict. Read `health` first. Measurement only — "
          "nothing in the lane reaches a subscriber or an order.",
          _unlock_shorts),
    Entry("read.fail_open", "Fail-open sites", "read",
          "Every swallowed exception site and its count.", _fail_open),
    Entry("read.tasks", "Asyncio task census", "read",
          "Engine tasks, and which have finished or been cancelled.",
          _asyncio_tasks),
    Entry("read.coindcx", "CoinDCX venue + records", "read",
          "Venue health (reconciler cycles, row_missing, protection repairs, "
          "executor counters) and the newest 30 CoinDCX position records with "
          "their stop state and last error. Read `sl_resting` on every live "
          "row first: false on a filled position is the naked-stop fault.",
          _coindcx),
    Entry("read.analyst_market", "Analyst — market context", "read",
          "What the hourly AI analyst reads first: BTC regime per timeframe, 7d "
          "altcoin breadth vs BTC (n and misses counted), UTC session, and "
          "whether the macro calendar is readable — it is not wired yet, and "
          "says so rather than reporting 'no events'. Read-only; plans nothing.",
          _analyst_market),
    Entry("read.analyst_pair", "Analyst — one pair", "read",
          "One pair as the analyst sees it: bar freshness, ATR, trend per "
          "timeframe, 7d strength vs BTC, value-area position, unlocks in the "
          "veto window, and the scored level menu (ids the plan will cite). "
          "The score weights are a v1 config, not evidence.",
          _analyst_pair, needs=["symbol"]),
    Entry("read.analyst_watchlist", "Analyst — watchlist", "read",
          "Pairs within 1.5 x 1h-ATR of a level scoring >= 60, best first, with "
          "refusals counted by reason. A shortlist for the analyst, never a "
          "signal.", _analyst_watchlist),
    Entry("read.dispatch_funnel", "Signal → order funnel", "read",
          "Per delivered signal, how many users got an order placed, how "
          "many were rejected and how many were skipped before the order "
          "path — with the reasons, for both the live and paper fan-outs.",
          _dispatch_funnel),
):
    register(_e)


# ---------------------------------------------------------------------------
# ACTION entries — each mutates something REVERSIBLE and off the money path.
#
# The bar for adding one: if it fails at the worst possible moment, the engine
# recomputes or re-fetches what it lost and no position, order, key or
# subscriber-visible value is touched. Anything that cannot clear that bar
# belongs in /control behind the owner's login, not here.
# ---------------------------------------------------------------------------

def _flush_ledgers(ctx: Ctx) -> Dict[str, Any]:
    """Force every measurement ledger to persist now.

    Reversible in the only sense that matters: it writes what is already in
    memory. The failure mode it repairs is the one this system has paid for
    twice — a ledger stamped and never flushed, reading UNREADABLE on a page
    the owner was told to check.
    """
    out: Dict[str, Any] = {}
    modules = (
        "sar_live_shadow", "dark_emission", "entry_features",
        "structural_snap", "structural_veto", "atr_trail_live",
        "price_action_lane", "unlock_shorts",
    )
    for name in modules:
        try:
            mod = __import__(f"src.{name}", fromlist=["get_ledger"])
            getter = getattr(mod, "get_ledger", None)
            if not callable(getter):
                out[name] = "no get_ledger()"
                continue
            ledger = getter()
            flush = getattr(ledger, "flush", None)
            if not callable(flush):
                out[name] = "no flush()"
                continue
            try:
                flush(force=True)
            except TypeError:
                flush()
            out[name] = "flushed"
        except Exception as exc:  # noqa: BLE001 — one ledger must not stop the rest
            out[name] = f"{type(exc).__name__}: {exc}"
    return {"ledgers": out}


def _flush_edge_store(ctx: Ctx) -> Dict[str, Any]:
    """Persist the Layer-C edge store if it is dirty.

    Writes in-memory state to disk. Costs ~1.85s of event loop at the current
    payload size, so it is an explicit action rather than something a page does
    on render.
    """
    from src.strategy_edge import get_strategy_edge_store

    store = get_strategy_edge_store()
    before = store.flush_health()
    store.flush_if_dirty()
    return {"before": before, "after": store.flush_health()}


def _drop_indicator_cache(ctx: Ctx) -> Dict[str, Any]:
    """Drop the indicator and SMC caches. They rebuild on the next scan.

    Pure recomputation: the caches hold derived values only, so the cost is one
    slower cycle and the benefit is a clean read when a cache key is suspected.
    """
    scanner = ctx.need("_scanner")
    dropped = {}
    for attr in ("_indicator_cache", "_smc_cache"):
        cache = getattr(scanner, attr, None)
        if cache is None:
            dropped[attr] = "absent"
            continue
        dropped[attr] = len(cache)
        cache.clear()
    return {"dropped": dropped,
            "note": "derived values only — the next scan recomputes them"}


def _reseed_symbol(ctx: Ctx) -> Dict[str, Any]:
    """Re-fetch one symbol's candles from Binance REST.

    Repairs the frozen-series class this system has hit repeatedly on rotated-out
    movers. Bounded to ONE symbol per call by construction: a whole-universe
    re-seed is a rate-limit event against an exchange that has IP-banned this box
    before, so it is not on offer here at any argument.
    """
    symbol = str(ctx.args.get("symbol") or "").upper().strip()
    if not symbol or not symbol.isalnum():
        return {"refused": "a single alphanumeric symbol is required",
                "given": ctx.args.get("symbol")}
    store = ctx.need("data_store")
    seed = getattr(store, "seed_symbol", None)
    if not callable(seed):
        raise LookupError("data store exposes no seed_symbol()")
    return {"symbol": symbol, "queued": True,
            "note": "seed_symbol invoked; the next scan reads the refreshed bucket",
            "result": str(seed(symbol))[:400]}


for _e in (
    Entry("action.analyst_submit_plan", "Analyst — submit plan", "action",
          "Validate a plan of level-id setups against the current menu and "
          "record it. Takes args.plan (JSON) and args.source.",
          _analyst_submit_plan,
          effect=("Appends one plan and its setups to data/analyst_plans_v1.sqlite. "
                  "Nothing reaches a subscriber, the signal queue or an order; "
                  "at most 6 plans an hour.")),
    Entry("action.flush_ledgers", "Flush measurement ledgers", "action",
          "Force every measurement ledger to persist what it holds in memory.",
          _flush_ledgers,
          effect="Writes in-memory ledger rows to disk. Nothing is deleted; a "
                 "ledger already flushed is unchanged."),
    Entry("action.flush_edge_store", "Flush the edge store", "action",
          "Persist Layer C if dirty.", _flush_edge_store,
          effect="Writes in-memory cells to disk and costs ~2s of event loop at "
                 "current size. No cell is dropped."),
    Entry("action.drop_indicator_cache", "Drop indicator + SMC caches", "action",
          "Clear derived caches so the next scan recomputes them.",
          _drop_indicator_cache,
          effect="Discards derived values only. The next scan cycle runs slower "
                 "and rebuilds them; no stored data is lost."),
    Entry("action.reseed_symbol", "Re-seed one symbol's candles", "action",
          "REST re-fetch for a single symbol whose series has frozen.",
          _reseed_symbol,
          effect="One REST call for one symbol, replacing that bucket with fresh "
                 "bars. Bounded to one symbol; no universe-wide re-seed exists.",
          needs=["symbol"]),
):
    register(_e)
