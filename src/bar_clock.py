"""Which bars are closed, and how far behind a candle bucket is.

Shared by the 1d/1w candle refresher and the candle census.
"""
from __future__ import annotations

from typing import Any, Dict, Optional

import numpy as np

#: Interval lengths in milliseconds, for bar-freshness checks.
TF_MS: Dict[str, int] = {
    "1m": 60_000, "5m": 300_000, "15m": 900_000, "1h": 3_600_000,
    "4h": 14_400_000, "1d": 86_400_000, "1w": 604_800_000,
}


#: A bar is "stale" once the store's newest closed bar is this many intervals
#: older than the bar that should have closed by now.
STALE_INTERVALS = 2


def _arr(cd: Optional[dict], key: str) -> Optional[np.ndarray]:
    if not isinstance(cd, dict):
        return None
    v = cd.get(key)
    if v is None:
        return None
    a = np.asarray(v, dtype=np.float64)
    return a if len(a) else None


def bar_freshness(cd: Optional[dict], tf: str, now_ms: float) -> Dict[str, Any]:
    """How current the newest CLOSED bar is.

    The store appends only completed bars, so a healthy 1h bucket's newest bar
    opened between one and two hours ago. ``bars_behind`` counts the bars that
    should have closed since and have not arrived.
    """
    ot = _arr(cd, "open_time")
    step = TF_MS.get(tf)
    if ot is None or step is None:
        return {"tf": tf, "readable": False,
                "reason": "no open_time" if step else "unknown timeframe"}
    last_open = float(ot[-1])
    if not np.isfinite(last_open):
        # update_candle fills a missing open_time with NaN rather than a guess,
        # so an undatable bar is "we cannot tell", never "fresh".
        return {"tf": tf, "readable": False, "reason": "undated_bar"}
    # Alignment-free: bars that should have CLOSED after the stored one. The
    # old ``(now // step) * step`` form assumed epoch-aligned bars, which 1w
    # is not (Binance weeks open Monday; the epoch began on a Thursday).
    behind = max(0, int((now_ms - last_open) // step) - 1)
    return {"tf": tf, "readable": True, "last_bar_open_ms": int(last_open),
            "bars_behind": behind, "stale": behind >= STALE_INTERVALS}


def closed_bars(cd: Optional[dict], tf: str, now_ms: float) -> Optional[dict]:
    """*cd* without a trailing bar that has not closed yet.

    A REST-seeded bucket ends with the FORMING bar (Binance returns it), and
    for 1d / 1w — which have no WS writer — that partial bar is frozen at the
    moment of the pull. Reading it as a closed period made "prior day high"
    today's partial high. Undatable last bar → returned unchanged; the
    freshness block already reports it as unreadable.
    """
    if not isinstance(cd, dict):
        return cd
    ot = _arr(cd, "open_time")
    step = TF_MS.get(tf)
    if ot is None or step is None or not np.isfinite(ot[-1]):
        return cd
    if float(ot[-1]) + step <= now_ms:
        return cd
    n = len(ot) - 1
    return {k: (v[:n] if v is not None and hasattr(v, "__len__") and len(v) == n + 1 else v)
            for k, v in cd.items()}
