"""Dispatch refinement — per-path rules on the FINAL geometry and context (2026-12-10).

Owner, 2026-12-10: *"why can't we refine FAR and QCB without actually dark …
dig where it's doing wrong … not only that two, all paths … proceed and enable
it, so live for users and also measures."*

What the closed-signal record says, scored at the user's FILL
-------------------------------------------------------------
The record scores every trade from the stamped entry; a user fills seconds
later. Re-scored at the fill with ``entry_fidelity.rebase`` (break-even exits
at the fill), 4,381 delivered signals 2026-09 → 2026-12-09 read **−0.02%** a
trade. Two findings survived a split of the window in half, a day-clustered
interval and a mechanism:

1. **Chasing** — handled in the dispatch staleness gate, not here: the V2
   toward-TP budget falls from 0.35 to 0.10 of the entry→TP1 distance
   (``config.DISPATCH_STALENESS_V2_TOWARD_TP_MAX_FRAC``).
2. **TP1 room** — on three paths, a TP1 nearer than 1.6× the stop loses even
   once chasing is removed. That is the ``tp_room`` rule below, and the only
   rule this module ships enforcing:

   ====================  ===================  ===================
   path (no-chase rows)  TP1 < 1.6× stop      TP1 ≥ 1.6× stop
   ====================  ===================  ===================
   QCB LONG              −0.58%  n 90         +1.02%  n 32
   FAR LONG              −0.54%  n 51         +0.81%  n 29
   FAR SHORT             −0.66%  n 28         +0.05%  n 23
   ====================  ===================  ===================

   Each "< 1.6×" interval excludes zero and both halves agree in sign.

CORRECTION 2026-12-24 — both findings above were artefacts of averaging down
----------------------------------------------------------------------------
``dca.py`` rewrites a losing signal's entry, stop distance and TP1 (always to
1.5× the new stop) and the closed record kept only the rewritten values. Joined
to the levels actually dispatched (docs/SIGNALS_RESEARCH_2026_12_24.md):

* 624 of the 625 "TP1 < 1.6×" rows were averaged trades: they went against us
  first. The ratio was a result, not a cause. At enqueue it is ≥ 1.6 on nearly
  every candidate, so ``tp_room`` passed 78 of 78 and has never rejected.
* The "chased" rows were largely the averaged entry read as drift. Replayed
  from the dispatched levels, the 0.10–0.35 band the tightened gate refuses
  read −0.09% against −0.13% for the rows it keeps.

``tp_room`` went to shadow and the chase budget back to 0.35 the same day, on
the owner's word.

Every other split the dig turned up ships **shadow** — measured on every
candidate, enforcing nothing, one ops switch from live. They are weaker, and
most of the per-path leaks it found (MVRTP in a RANGING 5m regime: −0.14% →
+0.20%) *disappeared* once chased rows were removed, which is exactly what a
spurious cell looks like. Read their ``outcomes`` in ``read.dispatch_refinement``
before arming any of them; a cell found by looking at many cells is a
hypothesis (CLAUDE.md, "two winners are not a promotion").

Design
------
* **One implementation of the ratio.** ``tp_room`` divides
  ``performance_tracker.shipped_tp1_distance_pct`` by
  ``performance_tracker.entry_sl_distance_pct`` — the exact two functions that
  write ``shipped_tp1_distance_pct`` and ``sl_distance_pct_at_entry`` onto the
  closed record the evidence was measured on. A gate that recomputed the
  quantity its way would be measuring something else under the same name.
* **Evaluated at the enqueue choke point, after the staleness gate**, where the
  geometry is final (CLAUDE.md: "where the geometry becomes true is four
  rewrites later than you think").
* **Unknown abstains.** A missing field is neither a pass nor a reject; it is
  counted as ``unknown`` per rule, so an inert rule cannot read as a working one.
* **Blast-radius cap.** A rule rejecting more than ``MAX_REJECT_FRAC`` of the
  last ``CAP_WINDOW`` candidates it applied to degrades to shadow for that
  candidate — counted and named (``cap_degraded``), never silent. Expected
  rejection share for ``tp_room`` is ~65%; the cap exists for a broken input
  (a zero TP1, a bad stop) that would otherwise reject a whole path.
* **Every flag travels.** Shadow would-rejects are stamped on the Signal as
  ``refine_flags`` and onto the closed-signal record, so each rule's outcome is
  joined from the record ``trade_monitor`` already writes correctly — no
  resolver of its own (CLAUDE.md: "a measurement lane does not need a
  resolver"). Enforced rejects are stamped into the suppression audit by the
  caller, like every other live gate.
"""
from __future__ import annotations

import threading
from collections import Counter, deque
from dataclasses import dataclass
from typing import Any, Callable, Deque, Dict, FrozenSet, List, Optional, Tuple

from src.utils import get_logger

log = get_logger(__name__)

MODE_ENFORCE = "enforce"
MODE_SHADOW = "shadow"
MODE_OFF = "off"
MODES: Tuple[str, ...] = (MODE_ENFORCE, MODE_SHADOW, MODE_OFF)

#: Gate name prefix in the suppression audit. One gate row per rule.
GATE_PREFIX = "refine_"

#: Blast-radius cap: enforce rejections allowed in the last CAP_WINDOW
#: candidates a rule applied to, before it degrades to shadow.
CAP_WINDOW = 50
MAX_REJECT_FRAC = 0.85


@dataclass(frozen=True)
class Rule:
    key: str
    label: str
    paths: FrozenSet[Tuple[str, str]]
    #: (sig, min_ratio) -> True = reject, False = pass, None = cannot tell.
    predicate: Callable[[Any, float], Optional[bool]]
    default_mode: str
    evidence: str

    @property
    def tunable_key(self) -> str:
        return f"refine_{self.key}_mode"

    @property
    def gate_name(self) -> str:
        return f"{GATE_PREFIX}{self.key}"


def _side(sig: Any) -> str:
    d = getattr(sig, "direction", None)
    return str(getattr(d, "value", None) or d or "").upper()


def tp_room_ratio(sig: Any) -> Optional[float]:
    """Shipped TP1 distance over the designed stop distance, or None.

    The two functions the closed record is written with — see module docstring.
    """
    from src.performance_tracker import entry_sl_distance_pct, shipped_tp1_distance_pct

    sl = entry_sl_distance_pct(sig)
    tp = shipped_tp1_distance_pct(sig)
    if sl <= 0.0 or tp <= 0.0:
        return None
    return tp / sl


def _tp_room(sig: Any, min_ratio: float) -> Optional[bool]:
    ratio = tp_room_ratio(sig)
    if ratio is None:
        return None
    return ratio < min_ratio


def _regime_15m_is(label: str) -> Callable[[Any, float], Optional[bool]]:
    def _p(sig: Any, _m: float) -> Optional[bool]:
        v = str(getattr(sig, "entry_regime_15m", "") or "")
        if not v:
            return None
        return v == label
    return _p


def volume_phase(sig: Any) -> str:
    """The ``Vol=`` component of ``market_phase``, as the record stores it."""
    for part in str(getattr(sig, "market_phase", "") or "").split("|"):
        part = part.strip()
        if part.startswith("Vol="):
            return part[4:].strip()
    return ""


def _volume_phase_in(labels: FrozenSet[str]) -> Callable[[Any, float], Optional[bool]]:
    def _p(sig: Any, _m: float) -> Optional[bool]:
        v = volume_phase(sig)
        if not v:
            return None
        return v in labels
    return _p


def _created_hour_utc(sig: Any) -> Optional[int]:
    ts: Any = getattr(sig, "timestamp", None)
    hour = getattr(ts, "hour", None)
    return int(hour) if isinstance(hour, int) else None


def _eu_session(sig: Any, _m: float) -> Optional[bool]:
    h = _created_hour_utc(sig)
    if h is None:
        return None
    return 8 <= h < 13


_QCB, _FAR = "QUIET_COMPRESSION_BREAK", "FAILED_AUCTION_RECLAIM"
_LSR, _MVRTP = "LIQUIDITY_SWEEP_REVERSAL", "MOVER_TREND_PULLBACK"

RULES: Tuple[Rule, ...] = (
    Rule(
        "tp_room", "TP1 at least 1.6× the stop (QCB long, FAR both sides)",
        frozenset({(_QCB, "LONG"), (_FAR, "LONG"), (_FAR, "SHORT")}),
        _tp_room, MODE_SHADOW,
        "WITHDRAWN 2026-12-24: the rows under 1.6× were trades the engine had "
        "averaged down (624 of 625), so the ratio was a result of losing, not "
        "a cause. Never rejected a live candidate.",
    ),
    Rule(
        "tp_room_qcb_short", "TP1 at least 1.6× the stop (QCB short)",
        frozenset({(_QCB, "SHORT")}),
        _tp_room, MODE_SHADOW,
        "WITHDRAWN 2026-12-24: same artefact as tp_room (averaged trades).",
    ),
    Rule(
        "far_short_15m_uptrend", "FAR short against a 15m uptrend",
        frozenset({(_FAR, "SHORT")}),
        _regime_15m_is("TRENDING_UP"), MODE_SHADOW,
        "No-chase rows: −0.51% (n36), interval touches zero; halves agree.",
    ),
    Rule(
        "lsr_short_distribution", "LSR short in a distribution volume phase",
        frozenset({(_LSR, "SHORT")}),
        _volume_phase_in(frozenset({"DISTRIBUTION"})), MODE_SHADOW,
        "No-chase rows: −0.31% (n40), interval includes zero.",
    ),
    Rule(
        "mvrtp_long_distribution", "MVRTP long in a distribution/neutral volume phase",
        frozenset({(_MVRTP, "LONG")}),
        _volume_phase_in(frozenset({"DISTRIBUTION", "NEUTRAL"})), MODE_SHADOW,
        "No-chase rows: −0.37% (n80); halves DISAGREE (−0.98 / +0.04).",
    ),
    Rule(
        "mvrtp_long_15m_downtrend", "MVRTP long against a 15m downtrend",
        frozenset({(_MVRTP, "LONG")}),
        _regime_15m_is("TRENDING_DOWN"), MODE_SHADOW,
        "No-chase rows: −0.20% (n30), interval wide.",
    ),
    Rule(
        "far_long_eu_session", "FAR long in the 08–13 UTC session",
        frozenset({(_FAR, "LONG")}),
        _eu_session, MODE_SHADOW,
        "No-chase rows: −0.30% (n28), interval includes zero.",
    ),
)

RULES_BY_KEY: Dict[str, Rule] = {r.key: r for r in RULES}


@dataclass(frozen=True)
class Verdict:
    #: Rule keys that would reject this candidate in shadow (or were capped).
    flags: Tuple[str, ...]
    #: The first enforcing rule that rejects, or None — the caller suppresses.
    reject: Optional[Rule]


class _State:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.counters: Counter = Counter()
        #: Enqueue-stage rejections by ``gate:setup``, per boot. The scanner's
        #: own ``_suppression_counters`` is cleared every scan cycle, so a
        #: diag reading it sees one cycle at best — usually nothing.
        self.gates: Counter = Counter()
        self.windows: Dict[str, Deque[bool]] = {
            r.key: deque(maxlen=CAP_WINDOW) for r in RULES
        }


_STATE = _State()


def note_gate(gate: str, setup: str = "") -> None:
    """Count one enqueue-stage event (``gate``, ``setup``) for this boot.

    Called by the scanner for the chase / staleness-V2 rejections and the
    refinement rejections, plus ``staleness_v2_evaluated`` per candidate V2
    actually judged. Never raises.
    """
    try:
        with _STATE.lock:
            _STATE.gates[f"{gate}:{setup}" if setup else gate] += 1
    except Exception:  # pragma: no cover - a counter must never cost a signal
        pass


def gate_counts() -> Dict[str, int]:
    """Per-boot enqueue-stage counts written by :func:`note_gate`."""
    with _STATE.lock:
        return dict(_STATE.gates)


def reset_for_tests() -> None:
    global _STATE
    _STATE = _State()


def mode_for(rule: Rule) -> str:
    """Effective mode: the ops tunable, else the rule's default. Never raises."""
    try:
        from src import runtime_tunables as _rt

        v = _rt.get(rule.tunable_key)
        if isinstance(v, str) and v in MODES:
            return v
        if v is not None:
            # A stored value outside the choices is refused here, not served:
            # the write path refusing what the read path keeps handing out is
            # the trail-governor timeframe defect (CLAUDE.md).
            _STATE.counters[f"bad_mode:{rule.key}"] += 1
    except Exception as exc:  # noqa: BLE001
        from src import fail_open

        fail_open.record("dispatch_refinement.mode", exc)
    return rule.default_mode


def min_ratio() -> float:
    try:
        from src import runtime_tunables as _rt

        v = _rt.get("refine_tp_room_min_ratio")
        if v is not None and float(v) > 0:
            return float(v)
    except Exception as exc:  # noqa: BLE001
        from src import fail_open

        fail_open.record("dispatch_refinement.min_ratio", exc)
    from config import REFINE_TP_ROOM_MIN_RATIO

    return float(REFINE_TP_ROOM_MIN_RATIO)


def evaluate(sig: Any) -> Verdict:
    """Run every rule that applies to this candidate's path. Fail-open."""
    path = (str(getattr(sig, "setup_class", "") or ""), _side(sig))
    flags: List[str] = []
    reject: Optional[Rule] = None
    ratio_floor = min_ratio()
    st = _STATE
    for rule in RULES:
        if path not in rule.paths:
            continue
        mode = mode_for(rule)
        if mode == MODE_OFF:
            with st.lock:
                st.counters[f"off:{rule.key}"] += 1
            continue
        try:
            hit = rule.predicate(sig, ratio_floor)
        except Exception as exc:  # noqa: BLE001
            from src import fail_open

            fail_open.record(f"dispatch_refinement.{rule.key}", exc)
            hit = None
        with st.lock:
            st.counters[f"evaluated:{rule.key}"] += 1
            if hit is None:
                st.counters[f"unknown:{rule.key}"] += 1
                continue
            win = st.windows[rule.key]
            if not hit:
                st.counters[f"pass:{rule.key}"] += 1
                win.append(False)
                continue
            st.counters[f"would_reject:{rule.key}"] += 1
            if mode == MODE_ENFORCE and reject is None:
                rejected = sum(win)
                # Bound on what the window would read with this reject in it.
                if len(win) >= CAP_WINDOW // 2 and (rejected + 1) / (len(win) + 1) > MAX_REJECT_FRAC:
                    st.counters[f"cap_degraded:{rule.key}"] += 1
                    win.append(False)
                    flags.append(rule.key)
                    log.warning(
                        "dispatch_refinement: {} over its blast-radius cap "
                        "({}/{} rejected) — degraded to shadow for {}",
                        rule.key, rejected, len(win), getattr(sig, "symbol", "?"),
                    )
                    continue
                st.counters[f"enforced:{rule.key}"] += 1
                win.append(True)
                reject = rule
            else:
                st.counters[f"shadow:{rule.key}"] += 1
                win.append(False)
                flags.append(rule.key)
    return Verdict(tuple(flags), reject)


def snapshot() -> Dict[str, Any]:
    """Rules, effective modes and counters, for the diag catalog."""
    st = _STATE
    with st.lock:
        counters = dict(st.counters)
        windows = {k: (sum(v), len(v)) for k, v in st.windows.items()}
    rules = []
    for r in RULES:
        rules.append({
            "key": r.key,
            "label": r.label,
            "paths": sorted(f"{s} {d}" for s, d in r.paths),
            "mode": mode_for(r),
            "default_mode": r.default_mode,
            "tunable": r.tunable_key,
            "gate": r.gate_name,
            "evidence": r.evidence,
            "counters": {
                k.split(":", 1)[0]: v for k, v in counters.items()
                if k.split(":", 1)[-1] == r.key
            },
            "cap_window": {"enforced": windows[r.key][0], "size": windows[r.key][1],
                           "limit_frac": MAX_REJECT_FRAC, "window": CAP_WINDOW},
        })
    return {"min_ratio": min_ratio(), "rules": rules,
            "note": ("Counters are per engine boot. 'unknown' = the rule could "
                     "not read its input and abstained. Outcomes of shadow "
                     "flags are joined from the closed-signal record under "
                     "'outcomes'.")}


def outcomes(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Per rule: closed rows it flagged vs rows on its paths it did not.

    Scored at the RECORD and at the user's FILL (``entry_fidelity.rebase``,
    break-even at the fill), net of a 0.07% round trip. Only rows carrying the
    ``refine_flags`` stamp count. ``None`` means the row closed before the stamp
    shipped: it was never asked, so it is counted under ``unstamped`` and never
    read as "not flagged". ``""`` is a real answer: asked, nothing flagged.
    """
    from src.entry_fidelity import rebase

    fee = 0.07
    out: Dict[str, Any] = {}
    for rule in RULES:
        groups: Dict[str, List[Tuple[float, Optional[float]]]] = {"flagged": [], "kept": []}
        unstamped = 0
        for r in rows:
            path = (str(r.get("setup_class") or ""), str(r.get("direction") or "").upper())
            if path not in rule.paths:
                continue
            flags = r.get("refine_flags")
            if flags is None:
                unstamped += 1
                continue
            book = float(r.get("pnl_pct") or 0.0) - fee
            rb = rebase(entry=float(r.get("entry") or 0.0), pnl_pct=float(r.get("pnl_pct") or 0.0),
                        direction=r.get("direction"), observed_entry=r.get("first_observed_price"),
                        observation_stale=bool(r.get("first_observed_stale")),
                        outcome_label=r.get("outcome_label"),
                        averaged=r.get("averaged"),
                        first_entry_price=r.get("first_entry_price"))
            fill = (rb.rebased_be_at_fill_pct - fee) if rb.ok and rb.rebased_be_at_fill_pct is not None else None
            key = "flagged" if rule.key in str(flags).split(",") else "kept"
            groups[key].append((book, fill))
        res: Dict[str, Any] = {"unstamped": unstamped}
        for g, vals in groups.items():
            fills = [f for _, f in vals if f is not None]
            res[g] = {
                "n": len(vals),
                "avg_net_pct_record": round(sum(b for b, _ in vals) / len(vals), 4) if vals else None,
                "n_fill": len(fills),
                "avg_net_pct_at_fill": round(sum(fills) / len(fills), 4) if fills else None,
            }
        out[rule.key] = res
    return out
