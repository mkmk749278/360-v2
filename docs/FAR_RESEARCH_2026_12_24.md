# Can FAILED_AUCTION_RECLAIM be refined into a winner? (24 December 2026)

Owner: "simply diverting or off is not the solution. We need to refine to get
positive results. Without that what's the need of that paths."

**Answer: no.** Over three years of candles FAR's entry does no better than
opening the same trade at a random time. There is no edge in it to refine.

## Method

- Binance public archive, Jan 2024 to Nov 2026. Each month uses the 100 crypto
  pairs with the highest turnover the month before.
- FAR's rule rebuilt on 5m candles with the engine's level book. The rebuilt book
  matched the engine's own on 56 and 57 of 60 levels in two checks. The scanner's
  later gates and scoring are **not** replayed.
- Entry at the next 5m open, the engine's stop, 2R target, stop first inside a bar,
  48h limit, net of 0.07%. Funding and slippage are not charged.
- Eleven ideas written down first (`scripts/research/far_2026_12_24/HYPOTHESES.md`).
  Discovery Jan to Jul 2026, holdout Aug to Nov 2026. Intervals resample days.

## 1. The entry against random timing

Same coin, side, stop and target, at random hours of the same month.

| Samples of 9,000 | FAR | Random time | Difference |
|---|---|---|---|
| Long, 2024-25 | −0.10% | −0.13% | +0.03 [−0.03, +0.09] |
| Long, 2026 | −0.17% | −0.11% | −0.05 [−0.11, 0.00] |
| Short, 2024-25 | −0.02% | −0.03% | +0.01 [−0.05, +0.07] |
| Short, 2026 | −0.06% | −0.03% | −0.03 [−0.11, +0.04] |

The loss is roughly the fee.

## 2. The refinements

None of these gave the 5m version a discovery interval above zero: level choice,
24h/72h extremes, fresh reclaim, volume, range or trend, 4h trend, BTC direction,
retest limit entry, 1R to 3R targets, break-even, tail length, order-flow delta.

One version passed discovery: a failed break of the 24h (C1) or 72h (C2) **high** on
the **1h** candle, sold short.

| Period | C1 | C2 |
|---|---|---|
| Jan to Jul 2026 (chosen here) | +0.46% [+0.07, +0.89] | +0.63% [+0.12, +1.17] |
| Aug to Nov 2026 | +0.17% [−0.38, +0.71] | +0.24% [−0.59, +1.04] |
| 2025 | +0.26% [−0.14, +0.70] | +0.22% [−0.35, +0.75] |
| 2024 | **−0.21%** [−0.51, +0.09] | **−0.33%** [−0.66, −0.01] |

It fails the rule declared beforehand (every year positive). It earned when the
market fell and lost when it rose. Do not build it.

## 3. The live book, same question

3,305 delivered signals to 27 Nov, one entry at market, each signal's own stop
and target, against the average of ten controls.

| Path | Signal | Other coin, same minute | Same coin, 1 to 8 days later |
|---|---|---|---|
| All | −0.15% | −0.29%, difference +0.14 [−0.03, +0.32] | −0.08%, difference −0.07 [−0.17, +0.03] |
| MVRTP long (1,956) | −0.13% | −0.40%, +0.27 [−0.02, +0.56] | −0.12%, −0.01 [−0.17, +0.16] |
| QCB short (339) | +0.05% | +0.11%, −0.06 [−0.23, +0.15] | +0.26%, −0.21 [−0.49, +0.09] |
| DIV_CONT short (141) | −0.24% | −0.08%, −0.16 [−0.34, +0.02] | +0.22%, −0.46 [−0.81, −0.16] |

MVRTP may be picking better coins; its entry minute adds nothing measurable. That
is why more filters on the same entries have not worked. Paths with under 60 rows
are not judged.

## 4. The unlock-short lane, read forward

69 closed rows since 26 Sep, 31 tokens, 20% stop, after fees, slippage and funding.

| | All (69) | Both filters pass (59) |
|---|---|---|
| Average | +8.9% [+3.7, +13.9] | +11.4% [+6.4, +16.6] |
| Alts over the same days | −9.7% | −9.9% |
| Hedged against alts, no stop | −1.7% [−13.2, +6.3] | +2.1% [−4.8, +7.7] |

Nearly all of the profit is the market falling. Entries stamped in December, when
alts were flat, average −11.1% with the 20% stop (n 9). Keep measuring, do not
promote.

## What follows

1. FAR has no case for a place in the live feed, on either side. Retiring FAR LONG
   needs the owner's word; FAR SHORT is already approved.
2. Before any path is added or refined, run it through this test: three years, and
   against random timing. It takes under an hour.
3. Next candidate for the same test: MVRTP long, about 60% of the feed, where the
   coin choice looks like the useful half.

## A trap met on the way

The first random-time control also drew hours **before** the signal. For a short
triggered by a new high, those hours are inside the rally that made the high, so
the control lost by construction and C1 looked +1.0% better than random. Draw
controls from hours that do not depend on the signal.
