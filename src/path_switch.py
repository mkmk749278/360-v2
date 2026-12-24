"""Would switching strategies on and off by recent results have paid?

Owner, 2026-12-24: enable a path when it is doing well, disable it otherwise.
This replays that rule over the closed-signal record and changes nothing: no
gate reads it. Each signal is judged only on trades of its own
``(setup, side)`` that had already CLOSED when it was dispatched, so nothing
from its own future reaches the decision. Outcomes are at the user's fill.

What the export said the day this was written (5,093 rows, 5 Sep to 24 Dec):

* **Whole path, 14 days**: ON +0.073%, OFF -0.151% a trade, day-clustered 95%
  interval of the difference [+0.02, +0.41]. Most of the gain is one bad
  October stretch of MOVER_TREND_PULLBACK LONG; inside October the two arms
  read -0.25% and -0.30%. Promising, not proven.
* **Path and time of day**: no use. On FAILED_AUCTION_RECLAIM the hours it kept
  ON did worse (-0.75%) than the ones it turned OFF (-0.47%).

So the question needs rows this rule was not chosen on: ``forward`` holds only
signals dispatched after ``CHOSEN_AT``. Do not arm anything off ``all``.

Two limits. Only delivered rows are scored, so a path already retired shows no
recent evidence; a live switch would have to judge an OFF path on its dark-lane
rows, which skip the router and are a different population. And rows closed
before the ``averaged`` stamp cannot be told apart, so an averaged break-even
is scored as a scratch, slightly flattering both arms.
"""
from __future__ import annotations

from bisect import bisect_left
from typing import Any, Dict, Iterable, List, Optional, Tuple

import numpy as np

from src.entry_fidelity import rebase
from src.market_context import classify_session

#: 2026-12-24 06:30 UTC. Labels rows as unseen by the choice; gates nothing.
CHOSEN_AT = 1798093800.0
FEE_PCT = 0.07
DAY = 86400.0
#: (look-back days, closed trades needed before the rule has an opinion).
PRIMARY = (14, 5)
VARIANTS: Dict[str, Tuple[bool, int, int]] = {
    "path_14d": (False, *PRIMARY),
    "path_30d": (False, 30, 8),
    "path_and_session_14d": (True, *PRIMARY),
}
ITERS = 2000
SEED = 20261224
#: Under this many days on either arm an interval describes the days, not the
#: rule.
MIN_DAYS = 20

ON, OFF, UNKNOWN = 1, 0, -1


def _num(value: Any) -> Optional[float]:
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    return out if np.isfinite(out) else None


def _load(rows: Iterable[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    from datetime import datetime, timezone

    kept: List[Dict[str, Any]] = []
    skipped = {"undated": 0, "no_fill_price": 0}
    for r in rows:
        opened = _num(r.get("dispatch_timestamp"))
        closed = _num(r.get("terminal_outcome_timestamp"))
        if not opened or not closed:
            skipped["undated"] += 1
            continue
        pnl = _num(r.get("pnl_pct"))
        rb = None if pnl is None else rebase(
            entry=_num(r.get("entry")) or 0.0,
            pnl_pct=pnl,
            direction=r.get("direction"),
            observed_entry=r.get("first_observed_price"),
            observation_stale=bool(r.get("first_observed_stale")),
            outcome_label=r.get("outcome_label"),
            averaged=r.get("averaged"),
            first_entry_price=r.get("first_entry_price"),
        )
        if rb is None or not rb.ok or rb.rebased_be_at_fill_pct is None:
            skipped["no_fill_price"] += 1
            continue
        kept.append({
            "path": (str(r.get("setup_class") or "").upper(),
                     str(r.get("direction") or "").upper()),
            "session": classify_session(
                datetime.fromtimestamp(opened, tz=timezone.utc))[0],
            "opened": opened,
            "closed": closed,
            "net": rb.rebased_be_at_fill_pct - FEE_PCT,
        })
    kept.sort(key=lambda x: x["opened"])
    return kept, skipped


class _Window:
    """Mean of one cell's outcomes that closed in ``[at - days, at)``."""

    def __init__(self, rows: List[Dict[str, Any]]) -> None:
        by_close = sorted(rows, key=lambda x: x["closed"])
        self.closed = [x["closed"] for x in by_close]
        self.total = np.concatenate([[0.0], np.cumsum([x["net"] for x in by_close])])

    def at(self, when: float, days: int) -> Tuple[int, Optional[float]]:
        lo = bisect_left(self.closed, when - days * DAY)
        hi = bisect_left(self.closed, when)
        n = hi - lo
        return n, (float(self.total[hi] - self.total[lo]) / n if n else None)


def _state(n: int, mean: Optional[float], need: int) -> int:
    if n < need or mean is None:
        return UNKNOWN
    return ON if mean > 0.0 else OFF


def _arm(vals: List[float]) -> Dict[str, Any]:
    return {
        "n": len(vals),
        "avg_net_pct": round(float(np.mean(vals)), 4) if vals else None,
        "total_net_pct": round(float(np.sum(vals)), 2),
    }


def _compare(rows: List[Dict[str, Any]], states: List[int]) -> Dict[str, Any]:
    on = [r["net"] for r, s in zip(rows, states) if s == ON]
    off = [r["net"] for r, s in zip(rows, states) if s == OFF]
    out: Dict[str, Any] = {
        "on": _arm(on), "off": _arm(off),
        "no_opinion": _arm([r["net"] for r, s in zip(rows, states) if s == UNKNOWN]),
        "difference_pct": None, "ci_low": None, "ci_high": None,
        "days_on": 0, "days_off": 0,
    }
    if not on or not off:
        return out
    out["difference_pct"] = round(float(np.mean(on) - np.mean(off)), 4)
    # Clustered by day: signals sent on one day share one market move.
    days: Dict[int, List[float]] = {}
    for r, s in zip(rows, states):
        if s == UNKNOWN:
            continue
        cell = days.setdefault(int(r["opened"] // DAY), [0.0, 0.0, 0.0, 0.0])
        cell[s] += r["net"]
        cell[2 + s] += 1.0
    grid = np.array([days[k] for k in sorted(days)])
    out["days_off"] = int((grid[:, 2] > 0).sum())
    out["days_on"] = int((grid[:, 3] > 0).sum())
    if min(out["days_on"], out["days_off"]) < MIN_DAYS:
        return out
    picks = np.random.default_rng(SEED).integers(0, len(grid), (ITERS, len(grid)))
    s = grid[picks].sum(axis=1)
    ok = (s[:, 2] > 0) & (s[:, 3] > 0)
    diff = s[ok, 1] / s[ok, 3] - s[ok, 0] / s[ok, 2]
    lo, hi = np.percentile(diff, [2.5, 97.5])
    out["ci_low"], out["ci_high"] = round(float(lo), 4), round(float(hi), 4)
    return out


def replay(rows: Iterable[Dict[str, Any]], *, now: float) -> Dict[str, Any]:
    """Score every variant, over all rows and over rows it was not chosen on."""
    data, skipped = _load(rows)
    variants: Dict[str, Any] = {}
    windows: Dict[Tuple[str, ...], _Window] = {}
    for name, (by_session, days, need) in VARIANTS.items():
        cells: Dict[Tuple[str, ...], List[Dict[str, Any]]] = {}
        keys = []
        for r in data:
            key = (*r["path"], r["session"]) if by_session else r["path"]
            keys.append(key)
            cells.setdefault(key, []).append(r)
        for key, group in cells.items():
            if key not in windows:
                windows[key] = _Window(group)
        states = [
            _state(*windows[key].at(r["opened"], days), need)
            for key, r in zip(keys, data)
        ]
        cut = bisect_left([r["opened"] for r in data], CHOSEN_AT)
        variants[name] = {
            "days": days, "min_trades": need, "by_session": by_session,
            "all": _compare(data, states),
            "forward": _compare(data[cut:], states[cut:]),
        }

    from src.path_scorecard import _is_retired, _retired_lookup

    pairs, wild, _, retired_error = _retired_lookup()
    names = {ON: "ON", OFF: "OFF", UNKNOWN: "NO_OPINION"}
    current = []
    for path in sorted({r["path"] for r in data}):
        n, mean = windows[path].at(now, PRIMARY[0])
        current.append({
            "setup_class": path[0], "side": path[1],
            "would_be": names[_state(n, mean, PRIMARY[1])],
            "n_14d": n,
            "avg_net_pct_14d": None if mean is None else round(mean, 4),
            "already_retired": _is_retired(pairs, wild, *path),
        })
    return {
        "applied": False,
        "what": "Replay only. No signal is held back or sent by this rule.",
        "chosen_at": CHOSEN_AT,
        "fee_pct": FEE_PCT,
        "min_days_for_interval": MIN_DAYS,
        "scored": len(data),
        "skipped": skipped,
        "variants": variants,
        "current_14d": current,
        "retired_error": retired_error,
    }
