"""Entry fidelity — the gap between the entry we stamp and the price that existed.

Every number this engine publishes about a trade divides by ``Signal.entry``:
``pnl_pct``, MFE, MAE, R, the app's signal card, ``/track-record``, the edge
matrix and every dark lane. ``entry`` is the close of the candle the evaluator
triggered on. The order goes out a few seconds later, and on a continuation or
momentum setup price has usually kept moving in the signal's direction over
those seconds. So the stamped entry is systematically BETTER than the price
that was actually available, and the difference is booked as profit.

Measured 2026-09-07 against Binance's own USD-M 1m tape
(``data.binance.vision``), 605 of the 652 delivered rows closed in the 30 days
to 2026-09-06 reconstructed bar by bar:

* mean drift **+0.226%**, median **+0.162%**, and the market had already moved
  WITH the trade by dispatch on **67%** of rows — a bias, not noise.
* the recorded book reads **+0.342% / trade (+207.1% total)**; scored from the
  price on the tape at dispatch it is **+0.118% / trade (+71.1% total)**, or
  **+0.048%** net of a 0.07% round trip.
* ``+0.342 − 0.226 = +0.116`` against a measured ``+0.118``. The arithmetic
  closes to two thousandths of a percent: the entire gap between the book and
  reality is this drift, and there is nothing else in it.
* on **9%** of stop-outs price never traded at the stamped entry after dispatch
  at all. Every one of those rows carries ``max_favorable_excursion_pct ==
  0.0``, because an excursion measured from a price that never existed cannot
  be anything else.

Robust to the fill assumption: pricing the fill at the dispatch minute's open,
its close, or the next bar's open gives +0.129% / +0.119% / +0.119%. Spread and
slippage are NOT modelled, so the rebased figure is if anything optimistic.

**This module changes no order and no gate.** It stamps what the monitor first
observed and does the arithmetic; the rebased book is published BESIDE the
recorded one and never replaces it (owner, 2026-09-07). Whether to *act* on the
gap is a separate, unpriced question — and one obvious action was measured and
withdrawn the same day: refusing signals whose mark had already moved >0.5%
past the stamped entry drops 11% of rows carrying **−91.4% of book PnL** and
**+20.0% of real PnL**. It would have thrown away money while every ops page
showed a triumph. Nothing here is a gate.

The direction convention is fixed once, here, because a signed feature split
the wrong way scores every SHORT backwards and reads exactly like noise:
**positive drift means the market had already moved in the TRADE's favour.**

**Two defensible prices for a break-even exit, so both are published
(2026-09-26).** The rebased book keeps every exit LEVEL and moves only the
entry — right for a stop or a target, which rest at absolute prices, and wrong
for a break-even exit on a live position. The book parks break-even at the
STAMPED entry; a live position parks it at ITS FILL
(``pretp_dispatcher``: ``entry_price_filled``). So on a drifted trade
``rebased_pnl_pct`` books every break-even scratch as a loss of the whole
drift, which no user ever takes. ``rebased_be_at_fill_pct`` prices those rows
at the book's own offset from its anchor instead (the scratch is the same
distance from the fill as the book's is from the stamp) and leaves every other
row exactly as rebased.

Measured on 584 MVRTP LONG rows, 5–26 Sep (docs/LONGS_RESEARCH_2026_09_26.md
§11): rows with drift ≥ 0.5% read **−0.29%** rebased and **−0.05%** at the
fill, and a 1m-tape replay with live break-even semantics put the same rows at
−0.03% to −0.08%. It is still an approximation — a live position's break-even
also ARMS from its fill, so on a drifted trade it arms later and some book
scratches would have ended elsewhere — which is why neither figure is called
"the" real result and both sit beside the recorded one.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Sequence

__all__ = [
    "REFUSAL_NO_ENTRY",
    "REFUSAL_NO_OBSERVATION",
    "REFUSAL_STALE_OBSERVATION",
    "Rebased",
    "signed_drift_pct",
    "implied_exit_price",
    "rebased_pnl_pct",
    "rebase",
    "be_at_fill_pnl_pct",
    "BREAKEVEN_EXIT",
    "record_fields",
    "summarise",
]

#: Refusal reasons. Named rather than pooled into one "no data", because the
#: operator's next move differs for each: a missing entry is a producer fault, a
#: missing observation is a monitor that never got a price, and a stale one is
#: the promoted-mover feed gap. Same rule the mover-admission census carries.
REFUSAL_NO_ENTRY = "no_entry"
REFUSAL_NO_OBSERVATION = "no_observation"
REFUSAL_STALE_OBSERVATION = "stale_observation"


def _is_long(direction: Any) -> bool:
    """True for a LONG, taking either a string or a Direction enum."""
    value = getattr(direction, "value", direction)
    return str(value).upper() == "LONG"


def signed_drift_pct(
    entry: float, observed: float, direction: Any
) -> Optional[float]:
    """Percent the market had already moved, **signed toward the trade**.

    Positive means price was already past the stamped entry in the direction
    the trade wanted — the move we booked but never had. Negative means the
    market sat on the losing side of the entry before we started.

    Returns ``None`` rather than 0.0 when either price is unusable: zero is a
    reading and this is the absence of one.
    """
    if not entry or entry <= 0 or not observed or observed <= 0:
        return None
    raw = (observed - entry) / entry * 100.0
    return raw if _is_long(direction) else -raw


def implied_exit_price(
    entry: float, pnl_pct: float, direction: Any
) -> Optional[float]:
    """Recover the exit LEVEL from a book row's entry and percentage.

    The exit is a real price — a stop, a target, a parked BE — so it survives
    rebasing untouched; only the entry is in question. This is what lets a
    historical record be re-scored without storing a second exit field.
    """
    if not entry or entry <= 0:
        return None
    factor = 1.0 + (pnl_pct / 100.0) if _is_long(direction) else 1.0 - (pnl_pct / 100.0)
    price = entry * factor
    return price if price > 0 else None


def rebased_pnl_pct(
    observed: float, exit_price: float, direction: Any
) -> Optional[float]:
    """PnL of the same exit measured from the price that actually existed."""
    if not observed or observed <= 0 or not exit_price or exit_price <= 0:
        return None
    raw = (exit_price - observed) / observed * 100.0
    return raw if _is_long(direction) else -raw


@dataclass(frozen=True)
class Rebased:
    """One row's recorded and rebased numbers, or a named refusal.

    ``refusal`` and the numbers are mutually exclusive by construction: a row
    either priced or said why it could not. A caller that reads ``drift_pct``
    without checking ``refusal`` gets ``None``, never a plausible zero.
    """

    refusal: Optional[str] = None
    drift_pct: Optional[float] = None
    book_pnl_pct: Optional[float] = None
    rebased_pnl_pct: Optional[float] = None
    observed_entry: Optional[float] = None
    exit_price: Optional[float] = None
    #: ``rebased_pnl_pct`` with a break-even exit priced at the fill (module
    #: docstring). ``None`` when the caller did not say what the outcome was —
    #: an unknown label is not "not a break-even", and guessing either way
    #: moves the figure.
    rebased_be_at_fill_pct: Optional[float] = None

    @property
    def ok(self) -> bool:
        return self.refusal is None


def rebase(
    *,
    entry: float,
    pnl_pct: float,
    direction: Any,
    observed_entry: Optional[float],
    observation_stale: bool = False,
    allow_stale: bool = False,
    outcome_label: Optional[str] = None,
    averaged: Optional[bool] = None,
    first_entry_price: Optional[float] = None,
) -> Rebased:
    """Re-score one closed row from the observed price instead of the stamp.

    A stale observation is refused by default rather than used: the promoted-
    mover path serves a frozen candle close for symbols that have left the scan
    universe, and rebasing onto a frozen price would manufacture a drift that
    is a fact about our feed rather than about the market. ``allow_stale``
    exists so a surface can show the count it is refusing, never so it can
    quietly fold those rows into the total.

    An ``averaged`` row's ``entry`` is the engine's averaged price. The exit
    LEVEL still comes from it, because ``pnl_pct`` was measured from it. The
    drift does not: measured from the average, the averaging itself reads as
    the market having run before the fill, which is how the 2026-12-10 "chase"
    finding was made. Drift is measured from what was dispatched.
    """
    if not entry or entry <= 0:
        return Rebased(refusal=REFUSAL_NO_ENTRY)
    if not observed_entry or observed_entry <= 0:
        return Rebased(refusal=REFUSAL_NO_OBSERVATION)
    if observation_stale and not allow_stale:
        return Rebased(refusal=REFUSAL_STALE_OBSERVATION)
    exit_price = implied_exit_price(entry, pnl_pct, direction)
    dispatched = float(first_entry_price or 0.0) if averaged else 0.0
    drift = signed_drift_pct(dispatched or entry, observed_entry, direction)
    rebased = (
        rebased_pnl_pct(observed_entry, exit_price, direction)
        if exit_price is not None
        else None
    )
    if exit_price is None or rebased is None or drift is None:
        return Rebased(refusal=REFUSAL_NO_ENTRY)
    return Rebased(
        drift_pct=drift,
        book_pnl_pct=float(pnl_pct),
        rebased_pnl_pct=rebased,
        observed_entry=float(observed_entry),
        exit_price=float(exit_price),
        rebased_be_at_fill_pct=be_at_fill_pnl_pct(
            outcome_label, pnl_pct, rebased, averaged
        ),
    )


#: The outcome whose exit rests relative to the entry rather than at an
#: absolute level — the one row class the rebased book misprices.
BREAKEVEN_EXIT = "BREAKEVEN_EXIT"


def be_at_fill_pnl_pct(
    outcome_label: Optional[str],
    book_pnl_pct: float,
    rebased: Optional[float],
    averaged: Optional[bool] = None,
) -> Optional[float]:
    """``rebased`` with a break-even exit priced at the fill.

    A break-even stop sits at a fixed offset from its anchor (zero, or the park
    tolerance), so the scratch a live position takes is ``book_pnl_pct`` — the
    same offset, measured from its own fill. Every other exit is an absolute
    level and keeps its rebased price. ``None`` when the label is unknown.

    An ``averaged`` scratch closed at the AVERAGED price, which is a loss to
    anyone who entered once, so it keeps its rebased price too.
    """
    if outcome_label is None or rebased is None:
        return None
    if str(outcome_label).upper() == BREAKEVEN_EXIT and not averaged:
        return float(book_pnl_pct)
    return rebased


def _median(values: Sequence[float]) -> Optional[float]:
    if not values:
        return None
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def summarise(rows: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """Census over closed rows: coverage first, then the two books.

    ``rows`` are plain dicts so this serves the engine's own records and an
    ops-side replay of the same file without either side re-implementing the
    arithmetic — ops ports the engine's math, it does not invent it.

    Coverage leads because it is the number that decides whether the rest may
    be read at all: rows written before the stamp shipped carry no observation
    and are counted under their own refusal, never averaged in as zero drift.
    """
    priced: List[Rebased] = []
    refusals: Dict[str, int] = {}
    total = 0
    be_rows = 0
    averaged_rows = 0
    averaged_unknown = 0
    for row in rows:
        total += 1
        result = rebase(
            entry=float(row.get("entry") or 0.0),
            pnl_pct=float(row.get("pnl_pct") or 0.0),
            direction=row.get("direction") or "",
            observed_entry=row.get("first_observed_price"),
            observation_stale=bool(row.get("first_observed_stale") or False),
            outcome_label=row.get("outcome_label"),
            averaged=row.get("averaged"),
            first_entry_price=row.get("first_entry_price"),
        )
        if row.get("averaged") is None:
            averaged_unknown += 1
        elif row.get("averaged"):
            averaged_rows += 1
        if result.ok:
            priced.append(result)
            if str(row.get("outcome_label") or "").upper() == BREAKEVEN_EXIT:
                be_rows += 1
        else:
            refusals[result.refusal or "unknown"] = (
                refusals.get(result.refusal or "unknown", 0) + 1
            )
    n = len(priced)
    if not n:
        return {
            "rows": total,
            "priced": 0,
            "coverage_pct": 0.0,
            "refusals": refusals,
            "note": (
                "No row carries a first-observation stamp yet. Rows written "
                "before this shipped cannot be rebased and are not guesses — "
                "the window has to accumulate behind the stamp."
            ),
        }
    drifts = [r.drift_pct for r in priced if r.drift_pct is not None]
    book = [r.book_pnl_pct for r in priced if r.book_pnl_pct is not None]
    real = [r.rebased_pnl_pct for r in priced if r.rebased_pnl_pct is not None]
    at_fill = [
        r.rebased_be_at_fill_pct for r in priced if r.rebased_be_at_fill_pct is not None
    ]
    return {
        "rows": total,
        # Rows the engine averaged down, and rows closed before it said so
        # (whose drift may be the averaging rather than the market).
        "averaged_rows": averaged_rows,
        "averaged_unknown": averaged_unknown,
        "priced": n,
        "coverage_pct": round(100.0 * n / total, 1) if total else 0.0,
        "refusals": refusals,
        "drift_mean_pct": round(sum(drifts) / len(drifts), 4) if drifts else None,
        "drift_median_pct": (
            round(_median(drifts), 4) if _median(drifts) is not None else None
        ),
        "drift_positive_share_pct": (
            round(100.0 * sum(1 for d in drifts if d > 0) / len(drifts), 1)
            if drifts
            else None
        ),
        "book_avg_pct": round(sum(book) / len(book), 4) if book else None,
        "rebased_avg_pct": round(sum(real) / len(real), 4) if real else None,
        "book_total_pct": round(sum(book), 2) if book else None,
        "rebased_total_pct": round(sum(real), 2) if real else None,
        # Beside the rebased figure, never instead of it — and counted on its
        # own n, because a row with no outcome label is not priced here.
        "rebased_be_at_fill_avg_pct": (
            round(sum(at_fill) / len(at_fill), 4) if at_fill else None
        ),
        "rebased_be_at_fill_total_pct": round(sum(at_fill), 2) if at_fill else None,
        "rebased_be_at_fill_priced": len(at_fill),
        "breakeven_exits": be_rows,
    }


def _opt_float(value: Any) -> Optional[float]:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def record_fields(sig: Any) -> Dict[str, Any]:
    """The entry-fidelity kwargs for ``record_signal_outcome``, from a Signal.

    There are TWO terminal writers of the closed-signal record — the monitor's
    own path and the expiry path in ``main.py`` — and a field carried by one
    and not the other is populated on some rows and silently absent on others,
    which reads as missing data rather than as a missing writer. Deriving the
    shape once here means neither call site holds a hand-kept list, and
    ``tests/test_entry_fidelity.py`` pins that both of them splat this.
    """
    at = getattr(sig, "first_observed_at", None)
    observed_at: Optional[float] = None
    if at is not None:
        try:
            observed_at = float(at.timestamp())
        except (AttributeError, TypeError, ValueError, OSError):
            observed_at = None
    return {
        "first_observed_price": float(
            getattr(sig, "first_observed_price", 0.0) or 0.0
        ),
        "first_observed_at": observed_at,
        "first_observed_source": str(getattr(sig, "first_observed_source", "") or ""),
        "first_observed_stale": bool(getattr(sig, "first_observed_stale", False)),
        "averaged": bool(getattr(sig, "entry_2_filled", False)),
        "first_entry_price": float(getattr(sig, "first_entry_price", 0.0) or 0.0),
        "first_tp1_price": float(getattr(sig, "first_tp1_price", 0.0) or 0.0),
        "peak_pnl_pct": _opt_float(getattr(sig, "peak_pnl_pct", None)),
        "trough_pnl_pct": _opt_float(getattr(sig, "trough_pnl_pct", None)),
    }
