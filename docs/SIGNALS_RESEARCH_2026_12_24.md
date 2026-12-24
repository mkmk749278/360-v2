# Signals research, 24 December 2026

Question (owner): where can the engine's signals be refined?
The decisions it led to are at the end.

## Data and method

- 4,441 delivered signals, 7 Sep to 22 Dec 2026.
- Entry, stop and TP1 come from `monitor/report/dispatch_log.json` across the
  history of the `monitor-logs` branch: the levels as they were **sent**, not the
  closed record's.
- Each one is replayed on Binance 1m candles with one entry at the user's fill.
  The replay agrees with the recorded outcome on 86% of rows, and with the
  record's average (+0.123% against +0.116%) when it copies the engine's rules.
- Results are PnL % per trade, net of a 0.07% round trip. Brackets are 95%
  intervals resampled by day.

## 1. The record is flattered by averaging down

When a signal goes 30–70% of the way to its stop, `src/dca.py` adds a second
entry (60/40) and rewrites `entry`, the stop distance and TP1. This happened on
38% of signals. Nothing in `src/execution` or `src/venues/coindcx` does it for a
real position: a user gets one entry.

| Same signals | Average per trade |
|---|---|
| Closed record, as shown | +0.12% [+0.02, +0.21] |
| Recorded exits, at the user's fill | −0.05% [−0.15, +0.05] |
| One entry at the user's fill, replayed | **−0.12% [−0.20, −0.02]** |

Before fees the last row is about −0.045%. The delivered book has no proven edge.
Since 10 Dec: record +0.25%, one entry at the fill −0.05% [−0.30, +0.26] (n 496).

Averaging is not a hidden gain either. With minus without: +0.04% [−0.01, +0.09].
At equal capital: −0.05% [−0.12, +0.02].

## 2. Two findings of 10 December are withdrawn

- **`tp_room` (TP1 at least 1.6x the stop).** 624 of the 625 rows under 1.6x were
  averaged trades, whose TP1 is rewritten to 1.5x. They had already gone against
  us. The rule has passed 78 of 78 live candidates and rejected none.
- **The chase gate at 0.10 of TP1 (was 0.35).** The averaged entry was read as
  price running before the fill. The 0.10–0.35 band the tighter gate refuses
  reads −0.09% [−0.39, +0.19] replayed, against −0.13% for the rows it keeps. On
  recorded exits at the fill, +0.20% [−0.14, +0.52] against −0.12%. On 22 Dec the
  gate had refused 421 of 2,052 evaluated candidates since boot (repeats included).

The forward audit meant to settle this never ran. The suppression audit holds
64 gate names, and 22 were spent on `risk_plan:rr_<value>_below_1_20`, one per
measured value. `dispatch_chase` and every `refine_*` gate were refused a slot.

## 3. Paths

| Path | Replay at the fill | n | Halves |
|---|---|---|---|
| FAILED_AUCTION_RECLAIM SHORT | **−0.51% [−0.87, −0.14]** | 133 | −0.47 / −0.53 |
| QUIET_COMPRESSION_BREAK LONG | −0.21% [−0.45, +0.05] | | −0.12 / −0.37 |
| MOVER_TREND_PULLBACK LONG | −0.10% [−0.24, +0.03] | 2,575 | |
| QUIET_COMPRESSION_BREAK SHORT | +0.11% [−0.15, +0.37] | | |
| BREAKDOWN_SHORT | +0.39% [−0.29, +1.14] | 62 | |

Only the first interval excludes zero. The ops scorecard says LOSES for it too
(−0.53%, n 107). It is the worst of about a dozen paths looked at, so some of its
size is selection; the agreement of both halves is the reason to act on it.

## 4. More filters will not fix it

134 cells (path, session, weekday, regime, volatility, confidence, volume,
admission, stop size, reward:risk, tier) were measured to 8 Nov and tested on
9 Nov – 23 Dec. Rank correlation between the two periods: 0.08. Dropping the
worst 5, 10 or 20 cells gave −0.067%, −0.105% and −0.085% on the test period,
against −0.047% for dropping nothing. Removing break-even does not help (−0.13%).

## Limits

- The replay uses 1m candles: when a stop and a target fall in one minute the
  order is unknown. It disagrees with the record on 14% of rows.
- "The user's fill" is the first price the engine observed after sending.
  No real fills exist to check it against.
- `shipped_sl_distance_pct` is stamped before the minimum-distance clamp, so it can
  understate the stop. This study does not use it.
- 19 and 20 Dec have no signals: the VPS was unreachable.

## Owner decisions (approved 24 December, all applied)

1. Chase gate back to 0.35.
2. FAILED_AUCTION_RECLAIM SHORT retired to the dark feed.
3. Averaging down switched off (`SIGNAL_AVERAGING_ENABLED`, default false).
4. `tp_room` to shadow.

A value stored from ops outlives a changed default. `read.dispatch_refinement`
shows the chase limit and rule modes in force; `read.path_scorecard` shows the
retired list.

## Addendum: confidence

Same 4,441 signals, one entry at the user's fill, net of 0.07%, intervals
clustered by day.

| Confidence | n | Average | 95% interval | Win |
|---|---|---|---|---|
| 65–70 | 1,037 | −0.17% | −0.35 to 0.00 | 26% |
| 70–75 | 1,207 | −0.14% | −0.31 to +0.04 | 29% |
| 75–80 | 1,070 | −0.17% | −0.34 to 0.00 | 30% |
| 80–85 | 707 | −0.04% | −0.27 to +0.18 | 29% |
| 85+ | 420 | +0.08% | −0.23 to +0.42 | 33% |

Rank correlation 0.03. The top band looks best, but its interval spans zero, so
this does not support raising the minimum confidence.
