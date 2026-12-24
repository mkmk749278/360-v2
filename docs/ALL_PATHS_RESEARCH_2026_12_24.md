# Every strategy over three years, and whether filters can fix them (24 DEC 2026)

Owner: "run the MOVER_TREND_PULLBACK longs test, and also all paths, and also
refinements or upgradation of filters."

## Answer

Over January 2024 to November 2026 no path has a net result clearly above zero after
fees, and most longs are clearly below it. No filter, exit or combination of filters
fixes one, and the entry is worth about the same as a
random-time entry on the same coin. `MOVER_TREND_PULLBACK` LONG beats random timing
by +0.07% a trade [+0.02, +0.13], less than its costs: net −0.10% [−0.14, −0.06].

## How

The engine's own evaluators, `build_risk_plan` and the 0.8% / 1 ATR minimum stop,
fed Binance USD-M candles (`scripts/research/all_paths_2026_12_24/`). Top 100 coins
by the previous month's turnover plus the 15% daily movers, delisted coins
included. Each coin on every sixth day, offset, so every date is covered. 419,597
trades. Fill at the next 5m open, stop before target inside a bar, 48h limit,
0.07% round trip, no slippage.

Match to the 1,475 signals delivered in November (same path and side within 15
minutes): QCB 95–96%, MVAVW LONG 95%, MVRTP LONG 91%, DIV SHORT 90%, LSR SHORT 84%,
BREAKDOWN 75%, SR_FLIP SHORT 69%, FAR 60%, LSR LONG 22% (n=9).

Not reproduced: the scoring gates and the router (so this is every candidate, not
only the delivered ones), real spreads, `WHALE_MOMENTUM` (needs the trade tape) and
liquidation clusters.

Columns: net % per trade with a day-clustered 95% interval; the same minus the
same coin, side and distances 1–8 days later; the same minus another coin at the
same minute; net by year.

| Path | n | Win | Net | vs later | vs other coin | 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| BREAKDOWN_SHORT SHORT | 1,585 | 23% | -0.02[-0.14,+0.11] | -0.05[-0.19,+0.10] | +0.03[-0.08,+0.14] | 0.05 / 0.04 / -0.19 |
| DIVERGENCE_CONTINUATION SHORT | 15,221 | 39% | -0.03[-0.06,-0.00] | +0.00[-0.03,+0.03] | +0.01[-0.01,+0.02] | -0.01 / -0.02 / -0.06 |
| DIVERGENCE_CONTINUATION LONG | 6,546 | 36% | -0.11[-0.14,-0.08] | -0.01[-0.05,+0.02] | -0.00[-0.04,+0.03] | -0.15 / -0.11 / -0.08 |
| FAILED_AUCTION_RECLAIM SHORT | 11,105 | 34% | -0.05[-0.09,-0.00] | -0.05[-0.10,-0.00] | -0.01[-0.05,+0.03] | -0.03 / 0.0 / -0.13 |
| FAILED_AUCTION_RECLAIM LONG | 15,430 | 32% | -0.12[-0.16,-0.08] | +0.01[-0.04,+0.05] | +0.01[-0.02,+0.04] | -0.12 / -0.12 / -0.13 |
| FUNDING_EXTREME_SIGNAL SHORT | 362 | 40% | -0.01[-0.17,+0.15] | +0.06[-0.13,+0.27] | +0.07[-0.16,+0.34] | -0.0 / -0.13 / 0.0 |
| FUNDING_EXTREME_SIGNAL LONG | 1,995 | 38% | -0.14[-0.23,-0.06] | +0.01[-0.09,+0.11] | -0.08[-0.20,+0.03] | 0.02 / -0.12 / -0.18 |
| LIQUIDATION_REVERSAL SHORT | 34 | 32% | -0.29[-0.68,+0.11] | -0.20[-0.63,+0.20] | +0.01[-0.47,+0.50] | -0.14 / -0.58 / -0.06 |
| LIQUIDATION_REVERSAL LONG | 10 | 40% | -0.28[-0.97,+0.52] | +0.02[-0.72,+0.88] | -0.26[-1.67,+0.83] | -0.05 / -0.75 / 0.08 |
| LIQUIDITY_SWEEP_REVERSAL SHORT | 62,760 | 36% | -0.01[-0.03,+0.01] | +0.01[-0.01,+0.03] | +0.03[+0.01,+0.04] | -0.02 / 0.0 / -0.01 |
| LIQUIDITY_SWEEP_REVERSAL LONG | 65,312 | 32% | -0.11[-0.13,-0.09] | +0.01[-0.01,+0.03] | +0.00[-0.01,+0.01] | -0.1 / -0.11 / -0.12 |
| MA_CROSS_TREND_SHIFT SHORT | 3,104 | 46% | +0.06[-0.06,+0.17] | +0.00[-0.12,+0.13] | -0.02[-0.13,+0.08] | -0.01 / 0.19 / -0.05 |
| MA_CROSS_TREND_SHIFT LONG | 2,087 | 44% | -0.08[-0.21,+0.06] | +0.07[-0.09,+0.22] | +0.07[-0.07,+0.20] | -0.05 / -0.12 / -0.08 |
| MEAN_REVERT SHORT | 25,608 | 37% | -0.02[-0.05,+0.02] | -0.01[-0.05,+0.03] | -0.00[-0.04,+0.03] | -0.02 / 0.01 / -0.04 |
| MEAN_REVERT LONG | 25,272 | 35% | -0.12[-0.17,-0.07] | +0.03[-0.02,+0.08] | +0.00[-0.02,+0.02] | -0.1 / -0.14 / -0.11 |
| MOVER_AVWAP_SCALP SHORT | 10,941 | 47% | +0.08[-0.02,+0.19] | +0.03[-0.08,+0.13] | +0.03[-0.03,+0.09] | 0.11 / 0.1 / 0.02 |
| MOVER_AVWAP_SCALP LONG | 12,875 | 43% | -0.15[-0.22,-0.08] | +0.02[-0.06,+0.10] | -0.03[-0.10,+0.05] | -0.14 / -0.15 / -0.16 |
| MOVER_TREND_PULLBACK SHORT | 42,367 | 47% | -0.06[-0.13,+0.01] | -0.08[-0.16,-0.00] | -0.02[-0.06,+0.03] | -0.03 / -0.11 / 0.0 |
| MOVER_TREND_PULLBACK LONG | 46,784 | 45% | -0.10[-0.14,-0.06] | +0.07[+0.02,+0.13] | +0.04[-0.03,+0.10] | -0.12 / -0.09 / -0.1 |
| POST_DISPLACEMENT_CONTINUATION SHORT | 111 | 43% | +0.03[-0.29,+0.32] | -0.09[-0.42,+0.25] | -0.02[-0.28,+0.24] | -0.22 / 0.1 / 0.16 |
| POST_DISPLACEMENT_CONTINUATION LONG | 106 | 39% | -0.06[-0.35,+0.24] | -0.01[-0.33,+0.29] | +0.02[-0.33,+0.36] | 0.18 / -0.13 / -0.15 |
| QUIET_COMPRESSION_BREAK SHORT | 7,601 | 32% | +0.05[-0.03,+0.14] | +0.02[-0.07,+0.11] | +0.05[+0.01,+0.10] | 0.11 / 0.04 / 0.0 |
| QUIET_COMPRESSION_BREAK LONG | 7,598 | 28% | -0.14[-0.22,-0.06] | +0.01[-0.08,+0.10] | +0.01[-0.04,+0.06] | -0.25 / -0.07 / -0.09 |
| RANGE_FADE SHORT | 13,820 | 29% | -0.06[-0.10,-0.01] | -0.06[-0.11,-0.01] | -0.01[-0.05,+0.02] | -0.06 / -0.1 / -0.01 |
| RANGE_FADE LONG | 14,582 | 26% | -0.12[-0.18,-0.07] | -0.00[-0.06,+0.06] | -0.01[-0.05,+0.02] | -0.12 / -0.09 / -0.16 |
| SR_FLIP_RETEST SHORT | 6,919 | 44% | -0.02[-0.05,+0.01] | +0.02[-0.01,+0.05] | +0.02[-0.00,+0.04] | -0.03 / -0.01 / -0.03 |
| SR_FLIP_RETEST LONG | 1,762 | 41% | -0.10[-0.15,-0.05] | +0.02[-0.03,+0.07] | -0.02[-0.07,+0.03] | -0.09 / -0.13 / -0.08 |
| TREND_PULLBACK_EMA SHORT | 9,585 | 39% | -0.00[-0.04,+0.04] | +0.03[-0.01,+0.07] | +0.01[-0.02,+0.04] | 0.02 / -0.01 / -0.04 |
| TREND_PULLBACK_EMA LONG | 6,916 | 36% | -0.10[-0.13,-0.06] | +0.01[-0.03,+0.05] | -0.00[-0.04,+0.03] | -0.08 / -0.1 / -0.11 |
| VOLUME_SURGE_BREAKOUT LONG | 1,199 | 19% | -0.19[-0.29,-0.07] | -0.04[-0.17,+0.08] | -0.06[-0.18,+0.06] | -0.2 / -0.1 / -0.3 |

## Refinements

Rules were written first (`PLAN.md`): choose on 2024–2025, confirm on 2026.

- **Filters and exits:** 9,540 combinations of about 50 filters and 9 exits. 117
  cleared 2024–2025, averaging +0.29%. In 2026 those 117 averaged −0.03%, and one
  had an interval above zero, about what luck gives.
- **Combined model** (boosted trees, trained only on the past): it does rank trades,
  bottom fifth −0.13%, top fifth +0.01% [−0.03, +0.05]. It removes losses and does
  not create a profit.
- **MVRTP LONG only on real movers** (15% in 24h): −0.08% against −0.14%. Better,
  still negative.

## The delivered book agrees

At the user's fill, net, September to December (n 5,093): −0.02% [−0.11, +0.07].
MVRTP LONG +0.03% [−0.12, +0.17]. QCB LONG −0.23% [−0.43, −0.02]. MVAVW LONG −0.15%
[−0.41, +0.12]. BREAKDOWN SHORT +0.65% [+0.03, +1.30] on 77 trades is not supported
by the replay (−0.02% on 1,585).

## Different ideas, first look (`PLAN3.md`)

Weekly baskets on daily candles, net of 0.14% and funding, per position-week. None
passes the written rule. Two leads deserve a proper test:

| Idea | 2024 | 2025 | 2026 |
|---|---|---|---|
| Long the calmest fifth, short the wildest fifth | +0.44 | +1.12 | +0.64 [−0.40, +1.68] |
| Long 28-day winners, short 28-day losers | −0.06 | +0.54 | +0.86 [+0.18, +1.59] |

These are hedged baskets of about 40 coins, not single signals, and the short leg
carries squeeze risk. 28 lines were read, so one looking good is expected.

## A bug that looked like an edge

The first pass had MVRTP LONG at +0.08% and +0.26% over random, positive in every
year. The harness let a new trade open at the start of the bar in which the last one
closed, which selects bars already known to have moved. Entering five minutes later
erased the whole edge, and a separate rebuild of the rule showed no such jump. That is
what exposed it. Every number above is after the fix.
