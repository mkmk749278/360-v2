# FAR refinement: hypotheses, written before any result was read (24 Dec 2026)

Owner: "simply diverting or off is not the solution. We need to refine to get
positive results."

Data: Binance USD-M public archive, 5m candles, Jan to Nov 2026. Universe: the
100 crypto pairs with the highest turnover in the PREVIOUS month, so it is known
at the time. Discovery: Jan to Jul. Holdout: Aug to Nov, read once.
Entry at the next 5m open, stop first inside a bar, net of 0.07% round trip.
Intervals resample days, because signals on one day share one market.

Baseline: a probe past a level that closes back, then a close 0.25 ATR back inside,
within 7 bars, with the engine's stop and 2R target.

| # | Idea | Better if |
|---|---|---|
| H1 | Level choice: the engine only tests the highest-SCORED level per side | nearest / extreme levels beat it |
| H2 | Real liquidity: the probe takes out the 24h (or 72h) extreme | extreme beats interior level |
| H3 | Freshness: reclaim within 1-2 bars, not up to 7 | fresh beats stale |
| H4 | Absorption: probe bar volume well above normal | high volume beats low |
| H5 | Balance: range-bound 1h market, not a trend | low efficiency ratio beats high |
| H6 | With the 4h trend, not against it | aligned beats opposed |
| H7 | BTC not moving against the trade | aligned beats opposed |
| H8 | Entry on a retest of the level by limit order, not at market | retest beats market |
| H9 | Target: 1R / 1.5R / 2R / 3R, with and without break-even | one is reliably better |
| H10 | Deeper tail means stronger rejection | long tail beats short |
| H11 | Higher-timeframe probe bar (15m, 1h) as the doctrine says | beats 5m |

Pass: positive after cost in discovery AND holdout, with the holdout 95%
interval above zero, and on at least 200 holdout trades.

## Frozen after discovery (Jan to Jul), before the holdout was read

About 120 cells read. Two have a 95% interval above zero on the 2R exit:
- C1: 1h probe bar, SHORT, probe takes out the 24h high. +0.46% [+0.09, +0.86], n 5,712
- C2: same, 72h high. +0.63% [+0.06, +1.15], n 3,497

With 120 cells, about three would clear that bar by luck. Holdout decides.

## Second test, declared before reading it

The Aug to Nov holdout was too small to decide C1 and C2 (positive, interval
spans zero). Both are run unchanged on 2024 and 2025, same universe rule. A year
counts as confirming only if its mean is positive after cost.
