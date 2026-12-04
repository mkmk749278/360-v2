# Runtime Truth Report

## Executive summary
- Overall health/freshness: **halted_by_breaker**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: DIVERGENCE_CONTINUATION, QUIET_COMPRESSION_BREAK
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `5` sec (warning=False)
- Latest performance record age: `976` sec
- ⛔ **HALTED BY LOSS CIRCUIT BREAKER** — reason: Daily drawdown 14.90% exceeded threshold 10.0%; cooldown remaining: 154.7s. This is a deliberate protective pause (not a crash); the stale heartbeat and zero-signal window are expected while halted.

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 286 | 286 | 75 | 12 | active-low-quality (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5236 | 5236 | 3656 | 44 | active-healthy (none) |
| EVAL::BREAKDOWN_SHORT | 45058 | 45024 | 59 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 40749 | 40750 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 40547 | 39010 | 1728 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 40764 | 40192 | 622 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 40564 | 40485 | 110 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 31732 | 31739 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 40815 | 40831 | 9 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 40840 | 38695 | 3207 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 50006 | 54476 | 1017 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 45085 | 38803 | 11153 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 40285 | 40286 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 40751 | 40761 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 40537 | 40522 | 26 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 41905 | 40902 | 1334 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 40227 | 40421 | 80 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 31395 | 29124 | 2496 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 31623 | 31456 | 219 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 45026 | 45004 | 48 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 31742 | 31753 | 10 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2264 | 2264 | 1866 | 8 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 448 | 448 | 225 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 5 | 5 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 10346 | 10346 | 9140 | 87 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 22 | 22 | 6 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 7629 | 7629 | 6976 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 2268 | 2268 | 1059 | 87 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 29242 | 29242 | 13312 | 611 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 8 | 8 | 0 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 157 | 157 | 120 | 9 | active-healthy (none) |
| RANGE_FADE | 0 | 0 | 3386 | 3386 | 2828 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 226 | 226 | 89 | 4 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 997 | 997 | 479 | 45 | active-low-quality (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 154 | 154 | 99 | 4 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 411 | 411 | 19 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=45024): breakout_not_found=21953, basic_filters_failed=12350, move_not_fresh=7171, breakout_stale=1944, retest_proximity_failed=1320, volume_spike_missing=269, move_exhausted=11, missing_fvg_or_orderblock=6
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=40750): cls_disabled_merged_into_lsr=40750
- **EVAL::DIVERGENCE_CONTINUATION** (total=39010): cvd_divergence_failed=18837, basic_filters_failed=8876, h1_trend_not_aligned=7452, ema_alignment_reject=2445, retest_proximity_failed=1247, missing_fvg_or_orderblock=153
- **EVAL::FAILED_AUCTION_RECLAIM** (total=40192): auction_not_detected=25186, basic_filters_failed=8582, reclaim_hold_failed=2538, regime_blocked=2082, tail_too_small=1790, rsi_reject=14
- **EVAL::FUNDING_EXTREME** (total=40485): funding_not_extreme=29013, basic_filters_failed=8772, ema_alignment_reject=1507, rsi_reject=470, missing_funding_rate=298, cvd_divergence_failed=211, momentum_reject=188, missing_fvg_or_orderblock=26
- **EVAL::LIQUIDATION_REVERSAL** (total=31739): cascade_threshold_not_met=22509, basic_filters_failed=8745, cvd_divergence_failed=244, rsi_reject=208, missing_fvg_or_orderblock=26, volume_spike_missing=7
- **EVAL::MA_CROSS_TREND_SHIFT** (total=40831): no_ma_cross=31158, basic_filters_failed=8888, ma_cross_cooldown=637, ma_cross_htf_misaligned=148
- **EVAL::MEAN_REVERT** (total=38695): no_extension=32977, basic_filters_failed=5718
- **EVAL::MOVER_AVWAP_SCALP** (total=54476): no_avwap_tag=26881, basic_filters_failed=12464, no_mover_leg=8563, avwap_slope_against=3711, avwap_reclaim_no_volume=1578, no_avwap_reclaim=1242, anchor_too_recent=37
- **EVAL::MOVER_TREND_PULLBACK** (total=38803): mover_run_too_small=12665, basic_filters_failed=12409, no_reclaim=11162, no_pullback_tag=2567
- **EVAL::OPENING_RANGE_BREAKOUT** (total=40286): feature_disabled=40286
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=40761): regime_blocked=19876, breakout_not_found=16350, basic_filters_failed=3380, adx_reject=1070, ema_alignment_reject=85
- **EVAL::QUIET_COMPRESSION_BREAK** (total=40522): regime_blocked=22858, compression_not_detected=12052, basic_filters_failed=5196, breakout_not_detected=356, volume_confirmation_failed=58, rsi_reject=2
- **EVAL::RANGE_FADE** (total=40902): no_range_edge=35182, basic_filters_failed=5720
- **EVAL::SR_FLIP_RETEST** (total=40421): flip_close_not_confirmed=25537, basic_filters_failed=8565, regime_blocked=2068, retest_out_of_zone=1462, h1_break_not_confirmed=1404, long_break_volume_thin=761, reclaim_hold_failed=413, whipsaw_flip=59, wick_quality_failed=59, ema_alignment_reject=48, long_acceptance_not_held=43, missing_fvg_or_orderblock=2
- **EVAL::STANDARD** (total=29124): momentum_reject=9680, basic_filters_failed=4849, ema_alignment_reject=4291, sweeps_not_detected=3839, adx_reject=3800, macd_reject=2250, htf_poi_unanchored=261, rsi_reject=95, invalid_sl_geometry=45, mtf_reject=14
- **EVAL::TREND_PULLBACK** (total=31456): h1_trend_not_aligned=7634, h1_pullback_not_confirmed=5472, basic_filters_failed=5137, ema_not_tested_prev=4795, ema_alignment_reject=4024, no_ema_reclaim_close=2180, rsi_reject=843, body_conviction_fail=740, prev_already_below_emas=216, no_prev_low_break=212, momentum_flat=73, prev_already_above_emas=42, ema21_not_tagged=37, missing_fvg_or_orderblock=26, no_prev_high_break=21, momentum_reject=4
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=45004): breakout_not_found=26951, basic_filters_failed=12347, move_not_fresh=3206, breakout_stale=1217, retest_proximity_failed=966, volume_spike_missing=275, missing_fvg_or_orderblock=24, move_exhausted=18
- **EVAL::WHALE_MOMENTUM** (total=31753): momentum_reject=21137, recent_ticks_insufficient=7712, basic_filters_failed=2904

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=1): execution:overextended=1
- **DIVERGENCE_CONTINUATION** (total=245): setup_compat:regime_VOLATILE_UNSUITABLE=199, setup_compat:regime_BREAKOUT_EXPANSION=39, execution:overextended=7
- **FAILED_AUCTION_RECLAIM** (total=1369): setup_compat:regime_STRONG_TREND=715, execution:overextended=648, setup_compat:regime_VOLATILE_UNSUITABLE=6
- **FUNDING_EXTREME_SIGNAL** (total=310): execution:trigger_not_confirmed=310
- **LIQUIDATION_REVERSAL** (total=5): execution:trigger_not_confirmed=5
- **LIQUIDITY_SWEEP_REVERSAL** (total=4657): setup_compat:regime_STRONG_TREND=1967, execution:overextended=1593, execution:trigger_not_confirmed=1097
- **MA_CROSS_TREND_SHIFT** (total=19): setup_compat:regime_DIRTY_RANGE=8, execution:overextended=7, setup_compat:regime_CLEAN_RANGE=2, execution:trigger_not_confirmed=2
- **MEAN_REVERT** (total=5870): setup_compat:regime_STRONG_TREND=4017, execution:overextended=1345, setup_compat:regime_WEAK_TREND=507, entry_quality=1
- **MOVER_AVWAP_SCALP** (total=1778): execution:overextended=1414, execution:trigger_not_confirmed=185, entry_quality=179
- **MOVER_TREND_PULLBACK** (total=14596): execution:overextended=6577, execution:trigger_not_confirmed=5481, entry_quality=2538
- **QUIET_COMPRESSION_BREAK** (total=94): execution:overextended=94
- **RANGE_FADE** (total=2446): setup_compat:regime_STRONG_TREND=1664, setup_compat:regime_WEAK_TREND=394, setup_compat:regime_VOLATILE_UNSUITABLE=256, execution:overextended=112, context_edge=17, setup_compat:regime_BREAKOUT_EXPANSION=3
- **TREND_PULLBACK_EMA** (total=851): setup_compat:regime_DIRTY_RANGE=368, setup_compat:regime_CLEAN_RANGE=287, entry_quality=159, setup_compat:regime_VOLATILE_UNSUITABLE=37
- **VOLUME_SURGE_BREAKOUT** (total=92): execution:overextended=92
- **WHALE_MOMENTUM** (total=396): execution:trigger_not_confirmed=343, context_floor=53

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 106156 | 40.2% |
| TRENDING_DOWN | 82176 | 31.1% |
| TRENDING_UP | 46766 | 17.7% |
| VOLATILE | 16472 | 6.2% |
| QUIET | 12503 | 4.7% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **96**
- Average confidence gap to threshold: **11.10** (samples=96) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: AAVEUSDT=17, ETHUSDT=17, BNBUSDT=12, SOLUSDT=8, BTCUSDT=8, ZECUSDT=6, LABUSDT=6, TAOUSDT=5, GRAMUSDT=5, XRPUSDT=4

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 55 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 90 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 240 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 6 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 271 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 114 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 5 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 25 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 22 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 4 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 321 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 22 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 227 |
| MA_CROSS_TREND_SHIFT | filtered | quiet_scalp_min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 6 |
| MEAN_REVERT | filtered | min_confidence | 3 |
| MEAN_REVERT | kept | min_confidence_pass | 1 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 208 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 21 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 490 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1847 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 26 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 6262 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 8 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 2 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 41 |
| SR_FLIP_RETEST | filtered | min_confidence | 41 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 2 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 29 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 87 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 12 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 198 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 20 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 15 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 15 |
| WHALE_MOMENTUM | filtered | min_confidence | 3 |
| WHALE_MOMENTUM | kept | min_confidence_pass | 6 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 55 | 59.15 | 65.00 | 5.85 | 20.88 | 19.50 | 20.00 | 5.31 | 20.74 |
| BREAKDOWN_SHORT | kept | 90 | 75.99 | 65.00 | -10.99 | 19.84 | 19.02 | 20.00 | 5.39 | 8.79 |
| DIVERGENCE_CONTINUATION | filtered | 246 | 53.90 | 64.07 | 10.17 | 20.90 | 19.52 | 18.53 | 0.58 | 17.20 |
| DIVERGENCE_CONTINUATION | kept | 271 | 69.46 | 65.00 | -4.46 | 20.37 | 19.45 | 18.27 | 1.01 | 3.67 |
| FAILED_AUCTION_RECLAIM | filtered | 119 | 46.99 | 62.38 | 15.39 | 21.42 | 18.95 | 20.00 | 2.33 | 14.36 |
| FAILED_AUCTION_RECLAIM | kept | 25 | 68.23 | 65.00 | -3.23 | 20.81 | 17.71 | 20.00 | 3.34 | 7.16 |
| FUNDING_EXTREME_SIGNAL | filtered | 22 | 48.65 | 62.73 | 14.08 | 19.41 | 16.70 | 17.00 | 2.32 | 8.09 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 70.15 | 65.00 | -5.15 | 20.32 | 15.50 | 16.68 | 3.25 | 2.50 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 343 | 55.85 | 64.96 | 9.11 | 20.60 | 19.20 | 18.72 | 2.17 | 14.06 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 227 | 69.42 | 65.00 | -4.42 | 20.71 | 18.94 | 18.61 | 1.68 | 1.64 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 54.05 | 63.00 | 8.95 | 20.70 | 16.05 | 15.80 | 0.00 | 16.70 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.95 | 65.00 | -3.95 | 21.15 | 16.88 | 15.80 | 0.00 | 3.02 |
| MEAN_REVERT | filtered | 3 | 60.90 | 65.00 | 4.10 | 20.10 | 14.00 | 17.40 | 0.00 | 4.80 |
| MEAN_REVERT | kept | 1 | 68.90 | 65.00 | -3.90 | 22.10 | 14.00 | 17.40 | 0.00 | 4.80 |
| MOVER_AVWAP_SCALP | filtered | 234 | 55.90 | 60.03 | 4.13 | 20.51 | 14.50 | 15.80 | 4.22 | 20.21 |
| MOVER_AVWAP_SCALP | kept | 490 | 81.86 | 65.00 | -16.86 | 20.18 | 15.21 | 15.80 | 4.26 | 3.17 |
| MOVER_TREND_PULLBACK | filtered | 1873 | 57.22 | 64.37 | 7.15 | 20.63 | 18.14 | 15.80 | 4.00 | 16.97 |
| MOVER_TREND_PULLBACK | kept | 6262 | 75.77 | 65.00 | -10.77 | 20.43 | 18.07 | 15.80 | 4.37 | 2.13 |
| POST_DISPLACEMENT_CONTINUATION | kept | 8 | 87.62 | 65.00 | -22.62 | 22.20 | 20.00 | 16.50 | 5.62 | 0.00 |
| QUIET_COMPRESSION_BREAK | filtered | 2 | 36.50 | 65.00 | 28.50 | 20.60 | 20.00 | 20.00 | 0.00 | 13.80 |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.83 | 65.00 | -9.83 | 23.26 | 19.51 | 20.00 | 0.00 | 1.35 |
| SR_FLIP_RETEST | filtered | 43 | 53.95 | 63.88 | 9.93 | 19.87 | 20.00 | 18.33 | 1.55 | 15.59 |
| SR_FLIP_RETEST | kept | 29 | 69.08 | 65.00 | -4.08 | 20.01 | 20.00 | 17.79 | 1.26 | 2.71 |
| TREND_PULLBACK_EMA | filtered | 99 | 56.49 | 65.00 | 8.51 | 21.34 | 19.67 | 18.92 | 4.86 | 22.52 |
| TREND_PULLBACK_EMA | kept | 198 | 77.65 | 65.00 | -12.65 | 20.87 | 19.61 | 18.25 | 4.68 | 1.62 |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 51.16 | 62.60 | 11.44 | 20.77 | 14.60 | 20.00 | 3.95 | 8.47 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 71.96 | 65.00 | -6.96 | 22.71 | 18.28 | 20.00 | 4.47 | 8.13 |
| WHALE_MOMENTUM | filtered | 18 | 56.16 | 64.78 | 8.62 | 23.41 | 15.82 | 17.00 | 0.00 | 12.03 |
| WHALE_MOMENTUM | kept | 6 | 65.83 | 65.00 | -0.83 | 24.62 | 14.90 | 17.00 | 0.00 | 10.83 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 55 | 59.15 | 20.60 | 17.05 | 12.00 | 11.49 | 4.23 | 9.21 | 5.31 |
| BREAKDOWN_SHORT | kept | 90 | 75.99 | 23.13 | 16.27 | 12.77 | 12.86 | 5.04 | 9.32 | 5.39 |
| DIVERGENCE_CONTINUATION | filtered | 246 | 53.90 | 22.92 | 15.40 | 4.99 | 13.08 | 5.44 | 8.69 | 0.58 |
| DIVERGENCE_CONTINUATION | kept | 271 | 69.46 | 22.40 | 15.90 | 6.53 | 13.11 | 5.61 | 8.99 | 1.01 |
| FAILED_AUCTION_RECLAIM | filtered | 119 | 46.99 | 19.66 | 16.45 | 6.98 | 13.96 | 7.05 | 4.52 | 2.33 |
| FAILED_AUCTION_RECLAIM | kept | 25 | 68.23 | 23.40 | 14.96 | 6.00 | 12.68 | 6.88 | 8.14 | 3.34 |
| FUNDING_EXTREME_SIGNAL | filtered | 22 | 48.65 | 21.36 | 15.73 | 4.36 | 13.27 | 8.16 | 4.49 | 2.32 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 70.15 | 23.00 | 16.00 | 4.50 | 11.00 | 7.25 | 7.65 | 3.25 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 343 | 55.85 | 22.08 | 15.69 | 5.41 | 12.16 | 5.30 | 7.08 | 2.17 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 227 | 69.42 | 22.79 | 15.69 | 5.51 | 12.71 | 5.30 | 7.50 | 1.68 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 54.05 | 16.00 | 14.00 | 9.00 | 15.50 | 8.75 | 7.50 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.95 | 20.67 | 14.00 | 10.50 | 14.00 | 5.58 | 7.22 | 0.00 |
| MEAN_REVERT | filtered | 3 | 60.90 | 17.00 | 14.00 | 9.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 1 | 68.90 | 25.00 | 14.00 | 9.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 234 | 55.90 | 18.88 | 18.00 | 11.86 | 13.59 | 5.75 | 6.64 | 4.22 |
| MOVER_AVWAP_SCALP | kept | 490 | 81.86 | 19.73 | 18.02 | 12.84 | 14.09 | 7.61 | 8.90 | 4.26 |
| MOVER_TREND_PULLBACK | filtered | 1873 | 57.22 | 18.06 | 18.03 | 7.65 | 11.96 | 5.51 | 9.17 | 4.00 |
| MOVER_TREND_PULLBACK | kept | 6262 | 75.77 | 19.06 | 18.01 | 7.85 | 12.61 | 6.84 | 9.30 | 4.37 |
| POST_DISPLACEMENT_CONTINUATION | kept | 8 | 87.62 | 23.00 | 18.00 | 12.00 | 14.00 | 5.00 | 10.00 | 5.62 |
| QUIET_COMPRESSION_BREAK | filtered | 2 | 36.50 | 17.00 | 18.00 | 9.00 | 14.00 | 5.00 | 2.30 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.83 | 17.78 | 17.61 | 12.07 | 14.00 | 7.27 | 7.45 | 0.00 |
| SR_FLIP_RETEST | filtered | 43 | 53.95 | 19.79 | 17.53 | 3.35 | 13.44 | 5.00 | 8.85 | 1.55 |
| SR_FLIP_RETEST | kept | 29 | 69.08 | 18.38 | 17.66 | 4.45 | 15.28 | 5.84 | 8.92 | 1.26 |
| TREND_PULLBACK_EMA | filtered | 99 | 56.49 | 17.65 | 18.00 | 7.65 | 14.00 | 7.21 | 9.65 | 4.86 |
| TREND_PULLBACK_EMA | kept | 198 | 77.65 | 19.11 | 18.01 | 7.51 | 14.13 | 6.91 | 9.33 | 4.68 |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 51.16 | 18.60 | 16.90 | 12.45 | 12.05 | 5.00 | 5.70 | 3.95 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 71.96 | 18.07 | 18.67 | 14.40 | 14.20 | 5.00 | 6.29 | 4.47 |
| WHALE_MOMENTUM | filtered | 18 | 56.16 | 19.78 | 9.67 | 9.00 | 14.50 | 7.33 | 7.92 | 0.00 |
| WHALE_MOMENTUM | kept | 6 | 65.83 | 18.33 | 18.00 | 9.00 | 13.50 | 8.92 | 8.92 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 55 | 59.15 | 0.00 | 0.00 | 3.81 | 0.00 | 0.00 | 0.22 | 0.00 | 0.00 | **4.03** |
| BREAKDOWN_SHORT | kept | 90 | 75.99 | 0.00 | 0.00 | 3.88 | 0.00 | 0.00 | 0.20 | 0.00 | 0.00 | **4.08** |
| DIVERGENCE_CONTINUATION | filtered | 246 | 53.90 | 0.00 | 0.00 | 3.25 | 0.00 | 0.64 | 0.36 | 0.00 | 0.00 | **4.25** |
| DIVERGENCE_CONTINUATION | kept | 271 | 69.46 | 0.00 | 0.00 | 1.09 | 0.00 | 0.27 | 0.13 | 0.00 | 0.00 | **1.49** |
| FAILED_AUCTION_RECLAIM | filtered | 119 | 46.99 | 0.00 | 0.00 | 0.81 | 0.00 | 0.00 | 0.17 | 0.00 | 0.00 | **0.98** |
| FAILED_AUCTION_RECLAIM | kept | 25 | 68.23 | 0.00 | 0.00 | 0.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.96** |
| FUNDING_EXTREME_SIGNAL | filtered | 22 | 48.65 | 0.00 | 0.00 | 6.73 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **6.73** |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 70.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 343 | 55.85 | 0.00 | 0.00 | 4.00 | 0.00 | 1.22 | 0.48 | 0.00 | 0.00 | **5.70** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 227 | 69.42 | 0.00 | 0.00 | 0.65 | 0.00 | 0.00 | 0.11 | 0.00 | 0.00 | **0.76** |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 54.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.95 | 0.00 | 0.00 | 0.00 | 0.00 | 1.20 | 0.00 | 0.00 | 0.00 | **1.20** |
| MEAN_REVERT | filtered | 3 | 60.90 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| MEAN_REVERT | kept | 1 | 68.90 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| MOVER_AVWAP_SCALP | filtered | 234 | 55.90 | 0.19 | 0.00 | 1.09 | 0.00 | 1.61 | 0.26 | 0.00 | 0.92 | **4.07** |
| MOVER_AVWAP_SCALP | kept | 490 | 81.86 | 0.21 | 0.00 | 0.07 | 0.00 | 0.07 | 0.49 | 0.00 | 0.02 | **0.86** |
| MOVER_TREND_PULLBACK | filtered | 1873 | 57.22 | 0.47 | 0.00 | 2.27 | 0.00 | 0.20 | 0.54 | 0.00 | 0.00 | **3.48** |
| MOVER_TREND_PULLBACK | kept | 6262 | 75.77 | 0.04 | 0.00 | 1.23 | 0.00 | 0.01 | 0.21 | 0.00 | 0.00 | **1.49** |
| POST_DISPLACEMENT_CONTINUATION | kept | 8 | 87.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 2 | 36.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 10.80 | **10.80** |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.83 | 0.00 | 0.00 | 1.40 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | **1.50** |
| SR_FLIP_RETEST | filtered | 43 | 53.95 | 0.00 | 0.00 | 3.35 | 0.00 | 0.00 | 1.26 | 0.00 | 0.00 | **4.61** |
| SR_FLIP_RETEST | kept | 29 | 69.08 | 0.00 | 0.00 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.33** |
| TREND_PULLBACK_EMA | filtered | 99 | 56.49 | 0.00 | 0.00 | 5.85 | 0.00 | 2.18 | 0.22 | 0.00 | 0.00 | **8.25** |
| TREND_PULLBACK_EMA | kept | 198 | 77.65 | 0.00 | 0.00 | 0.86 | 0.00 | 0.00 | 0.28 | 0.00 | 0.00 | **1.14** |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 51.16 | 0.00 | 0.00 | 1.44 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.44** |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 71.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| WHALE_MOMENTUM | filtered | 18 | 56.16 | 0.00 | 0.00 | 0.00 | 0.00 | 1.20 | 0.00 | 0.00 | 0.00 | **1.20** |
| WHALE_MOMENTUM | kept | 6 | 65.83 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

## Invalidation Quality Audit
_Each trade-monitor kill is classified after a 30-min window: **PROTECTIVE** (price moved further against position by >0.3R — kill saved money), **PREMATURE** (price would have hit TP1 — kill destroyed value), **NEUTRAL** (price stayed within ±0.3R), **INSUFFICIENT_DATA** (no usable post-kill OHLC).  This is the only honest answer to 'is invalidation net-helping or net-hurting?'_
- _no classified invalidation records yet — engine needs to run for ~30 min after a kill before the classifier can label it_

## Suppression Quality Audit
_Every post-scoring gate-suppressed candidate is stamped with its full geometry and forward-measured on real candles: **WOULD_WIN** (TP1 before SL — the gate cost us a winner), **WOULD_LOSE** (SL first — the gate saved us), **WOULD_EXPIRE** (neither in the window).  EV in R per suppression → per-gate **KEEP / TUNE / DROP**.  This is how a gate earns its place: measured, not assumed._
- _no classified suppressed candidates yet — candidates classify after their validity window (~1h) of real candles has accumulated_

## Strategy × Context Edge Matrix
_Every strategy — live evaluators AND shadow-only units — measured per market context (session/phase/volatility/rotation) on real data.  Sources: **emitted** = realised trades, **suppressed** = gate-blocked counterfactuals, **shadow** = shadow-only units.  Edge is Wilson-lower-bounded expectancy in R — thin cells cannot fake a positive edge.  This matrix is what the allocator routes on._
_**`suppressed` here means POST-SCORING suppressions only.** `suppression_audit.feeds_edge_matrix` returns False for every pre-scoring reject — `setup_compat:*` and `execution:*` fire ahead of the scoring engine and would swamp the matrix with a differently-measured population (~38k/window against ~4.5k) that Layer C's emission floor reads LIVE.  Those candidates are measured **in the dark lane instead** (`/signals/dark-live`), and the two populations are therefore **disjoint** — every dark row carries a `setup_compat:*` or `execution:*` gate, and none of them can appear here.  A path can read positive on this table and negative in the dark feed with no contradiction, because they are not measuring the same candidates.  Stated on the surface rather than in a docstring because reading one as a check on the other is a mistake this repo has now made (2026-08-04)._
_**Every cell is a 50-outcome ring** (`STRATEGY_EDGE_WINDOW`), so `n` is `min(seen, 50)` and `seen` is the denominator: a saturated cell is a rolling most-recent-50 window while a sparse cell beside it is all-time.  `sampled` counts cells that have evicted at least once._
- Outcomes recorded: **218000 held of 1129402 seen** across 21 strategies; 4927 cells past the sample floor; **2724 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 50731 | 593/50138/0 | 43% | -0.17 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/MAJOR (+1.17R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 27965 | 202/27763/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 17888 | 302/17586/0 | 46% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 16986 | 297/16689/0 | 39% | -0.25 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.69R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16126 | 91/16035/0 | 40% | -0.28 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 14443 | 195/14248/0 | 40% | -0.40 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10409 | 563/9846/0 | 47% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8755 | 0/0/8755 | 42% | -0.11 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.53R) | NY/QUIET/NORMAL/BTC_NEUTRAL (-0.89R) |
| SR_FLIP_RETEST | 8530 | 41/8489/0 | 47% | -0.28 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8371 | 0/0/8371 | 36% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.43R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8129 | 0/0/8129 | 35% | -0.41 | ASIA/MARKDOWN/CASCADE/BTC_FALLING (+0.04R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6487 | 85/6402/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5478 | 8/5470/0 | 33% | -0.40 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5087 | 0/5087/0 | 36% | -0.22 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4748 | 6/4742/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3671 | 6/3665/0 | 49% | +0.19 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 1965 | 0/0/1965 | 51% | -0.10 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (+0.18R) | LONDON/MARKDOWN/CASCADE/BTC_FALLING (-0.74R) |
| BREAKDOWN_SHORT | 1129 | 110/1019/0 | 34% | -0.32 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 308 | 48/260/0 | 45% | -0.15 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 198 | 14/184/0 | 66% | +0.34 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 579 | 29% / -0.51R | 579 | 52% / -0.09R | +0.42 | **ATR** |
| TREND_PULLBACK_EMA | 1719 | 39% / -0.36R | 1719 | 50% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2377 | 44% / -0.35R | 2377 | 57% / -0.12R | +0.23 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| SR_FLIP_RETEST | 1002 | 48% / -0.26R | 1002 | 53% / -0.13R | +0.13 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 299 | 38% / -0.14R | 299 | 48% / -0.02R | +0.12 | **ATR** |
| MA_CROSS_TREND_SHIFT | 100 | 49% / -0.11R | 100 | 54% / +0.01R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 537 | 47% / -0.28R | 537 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3291 | 47% / -0.14R | 3291 | 53% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 86 | 38% / -0.19R | 86 | 43% / -0.09R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 9761 | 48% / -0.13R | 9761 | 53% / -0.03R | +0.10 | **ATR** |
| FAILED_AUCTION_RECLAIM | 1994 | 42% / -0.21R | 1994 | 44% / -0.13R | +0.09 | **ATR** |
| DIVERGENCE_CONTINUATION | 2479 | 47% / -0.13R | 2479 | 52% / -0.06R | +0.07 | **ATR** |
| RANGE_FADE | 209 | 43% / +0.04R | 209 | 50% / +0.09R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1896 | 49% / -0.07R | 1896 | 49% / -0.07R | +0.00 | **ATR** |
| MEAN_REVERT | 594 | 45% / -0.19R | 594 | 44% / -0.19R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12855 | 27% | -0.23R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3291 | 51% | -0.02R | 249 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 188 | 48% | -0.03R | 84 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2175 | 33% / -0.17R | +0.90 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2736 | 39% / -0.14R | +0.87 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3927 | 36% / -0.16R | +0.68 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11888 | 37% / -0.11R | +0.42 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2863 | 36% / -0.13R | +0.15 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 193 | 34% / -0.27R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1839 | 37% / -0.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1678 | 31% / -0.28R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 442 | 34% / -0.15R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 700 | 32% / -0.31R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 486 | 48% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 146 | 43% / +0.09R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 148 | 45% / +0.02R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 850 | 35% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 149 | 34% / +0.13R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 56 | 54% / +0.34R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `dark_resolution` — 37 of 183 open dark rows are not being advanced (worst: RAREUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 155/120) (sustained 155 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.42R (bound 0.3) (streak 155/6) (sustained 155 cycles)
- **ALERT** `tuned_variants` — 251 non-stamps — atr_arm_uncomputable=251 (seen=5668 stamped=1041 skipped=4376) (streak 155/6) (sustained 155 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 45 fed / 0 quiet / 0 never delivered of 45 subscribed; 110001187 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 28 arms current, none stalled; covering 2075/2075 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 44m ago | 0 |
| atr_trail_live_arms | ok | 58 arms current, none stalled; covering 1081/1081 signals (100%) | 0 |
| auto_dispatch | ok | 45 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=47. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 19/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 53034.00 | 0 |
| candle_coverage | ok | 93/93 symbols with ≥20 15m candles, 93/93 updated within 45m [fresh=93; 72 Tier-1 futures + 21 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 2861 dup bars, 0 undedupable; ws 0 out-of-order, 440 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 66 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +4 / upstream +61 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1798/1817 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 0 promoted today; 2 candidate(s) refused, 2 on `daily_cap` alone (relaxing it would promote those) | 0 |
| dark_resolution | violating | 37 of 183 open dark rows are not being advanced (worst: RAREUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 155/120) | 155 |
| dark_sar_arms | ok | no open arms; covering 1793/1812 signals (99%) | 0 |
| depth_feed | ok | 45/45 books fresh (stale 0, never 0, thin 0); 11773312 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 72 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.42R (bound 0.3) (streak 155/6) | 155 |
| emission_controller | ok | last cycle 2s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=236, MOVER_AVWAP_SCALP=303, MOVER_TREND_PULLBACK=4925, RANGE_FADE=386, TREND_PULLBACK_EMA=150), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=129, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 3/6) | 3 |
| firestore_read_budget | ok | 1,305 reads/day of 50,000 [engine 1,305, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 5374 sealed bars over 45 symbols; 2078 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +2 / upstream +26 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 49508 frozen value(s) avoided; 126109 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6402 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +3 / upstream +26 | 0 |
| mover_admission_metadata | ok | 961 symbols known, 252 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 21 held, 21 with scan counts, 21 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 4 locked / 4 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2283 rows held, 4126161 evicted (sampled: execution:trigger_not_confirmed 286/1428688, execution:overextended 286/1250172, setup_compat:regime_STRONG_TREND 286/739416) | 0 |
| price_action_lane | ok | 232463 evaluated, 617 emitted; layer1 617 stamped / 0 blind; cooldown=35772, delta_opposed=25184, no_footprint=107571, no_opposing_target=562, no_sweep=39196, rr_below_floor=23561 | 0 |
| promoted_pair_integrity | ok | 21/21 promoted pairs present in universe | 0 |
| range_fade_emission | ok | backlog 32 detections since last progress | 0 |
| range_fade_path | ok | output +0 / upstream +26 | 0 |
| sar_alignment_crosscheck | ok | 232/13345 disagreed (1.7%) | 0 |
| sar_exit_shadow | violating | upstream +26 but output +0 (streak 1/6) | 1 |
| sar_hold_arm | ok | 1839 held arms settled, 162 unscored, 57 still walking (52 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 14/115 unfetchable (12%); top cause: gap or duplicate bar in the 15m window; symbols: AKEUSDT, CKBUSDT, DASHUSDT, OPUSDT | 0 |
| sar_live_arms | ok | 58 arms current, none stalled; covering 1080/1080 signals (100%) | 0 |
| sar_refresh_budget | ok | 8 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 8 resolved, 93 still mid-window | 0 |
| scan_cycle | ok | last 191.46s, worst 339.81s over 2524 lifetime cycles; lifetime 258 over 60s, 80 over 120s; recent 3/2 warn/kill breaches in 20/20 cycles; heartbeat age 0.17s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 133438 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 9m ago | 0 |
| snapshot_writer | ok | last cycle 4s ago (70.02s to run, worst 171.3s), 831 overrun(s) of 3013 cycles, TTL 900s; slowest desk=33.08s, signals=1.66s, agents=1.33s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=45, gate reads=0, withheld=45) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +140 / upstream +26 | 0 |
| structural_snap | ok | 6000/6000 measured, 47 blind, 0 levels moved (refusals: redetect_cooldown=493) | 0 |
| structural_veto_lane | ok | 1389 stamped; 0 with no readable level book, 53 with clear air ahead, 1144 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +26 / upstream +61 | 0 |
| tuned_variants | violating | 251 non-stamps — atr_arm_uncomputable=251 (seen=5668 stamped=1041 skipped=4376) (streak 155/6) | 155 |
| unlock_shorts | ok | 12 open, 46 scheduled, calendar 11.2h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1548008`
- `Path funnel` emissions: `30`
- `Regime distribution` emissions: `30`
- `QUIET_SCALP_BLOCK` events: `96`
- `confidence_gate` events: `10752`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **213**
- Total REST-fallback activations: **26**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 33 | 13100 | 45399 | 61701 | 0 |
| futures_aggtrade | 172 | 9638 | 38155 | 87460 | 0 |
| futures_depth | 5 | 20835 | 25455 | 50726 | 0 |
| futures_liq | 2 | 25460 | 25460 | 34193 | 0 |
| futures_mover | 1 | 4021 | 4021 | 4021 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 26 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=186201] state[populated=186201] buckets[many=186201] sources[none] quality[none]
- funding_rate: presence[absent=32207, present=153994] state[empty=32207, populated=153994] buckets[few=153994, none=32207] sources[none] quality[none]
- liquidation_clusters: presence[absent=94368, present=91833] state[empty=94368, populated=91833] buckets[few=60884, none=94368, some=30949] sources[none] quality[none]
- oi_snapshot: presence[absent=31652, present=154549] state[empty=31652, populated=154549] buckets[few=83, many=154070, none=31652, some=396] sources[none] quality[none]
- order_book: presence[absent=81603, present=104598] state[populated=104598, unavailable=81603] buckets[few=104598, none=81603] sources[book_ticker=104598, unavailable=81603] quality[none=81603, top_of_book_only=104598]
- orderblocks: presence[absent=186201] state[empty=186201] buckets[none=186201] sources[measured_dark=186201] quality[none]
- recent_ticks: presence[present=186201] state[populated=186201] buckets[many=186201] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `7.0159629583358765` sec
- Median create→first breach: `3976.823807001114` sec
- Median create→terminal: `3976.823897123337` sec
- Median first breach→terminal: `8.058547973632812e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 3.4}, "under_180s": {"count": 2, "pct": 3.4}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 2, "pct": 3.4}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 6 | 6 | 1.6709277965870508 | 2.590574284089686 | 0.8791223095498428 | 0 | 6 |
| DIVERGENCE_CONTINUATION | 6 | 6 | 1.11573318105223 | 1.8514531166467347 | 0.6104520752845697 | 0 | 6 |
| FAILED_AUCTION_RECLAIM | 3 | 3 | 2.1402931980706925 | 2.140286469197606 | 0.9999996532289446 | 0 | 1 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 1.9151998162514787 | 2.8119379769600923 | 0.6810960383706428 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 1.9490148565980692 | 2.086884873281056 | 0.9339350155592322 | 0 | 3 |
| MOVER_AVWAP_SCALP | 1 | 1 | 3.0727726736173575 | 3.0 | 1.0242575578724524 | 1 | 0 |
| MOVER_TREND_PULLBACK | 28 | 28 | 4.030390536608119 | 3.0 | 1.3434635122027063 | 23 | 5 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 1.726450249131816 | 2.0345721641678054 | 0.9999999881972547 | 0 | 1 |
| TREND_PULLBACK_EMA | 4 | 4 | 1.1771668467439347 | 1.5407193579873597 | 0.8394894409975754 | 0 | 3 |
| WHALE_MOMENTUM | 1 | 1 | 0.279885513151873 | 1.6337409388779094 | 0.1713157248444204 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 6 | 4.5252367903690764 | 3.8425977030668803 | 0 | 0 | 0 | 4 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 6 | 2.5879187107552317 | 2.5879187107552317 | 0 | 0 | 0 | 1 | 0 | 5 |
| FAILED_AUCTION_RECLAIM | 3 | 3.9520522908212166 | 3.944812738143181 | 0 | 0 | 0 | 0 | 0 | 3 |
| FUNDING_EXTREME_SIGNAL | 1 | 2.872859249177719 | 2.872859249177719 | 0 | 0 | 0 | 0 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3.2629701204102903 | 2.923512354016041 | 1 | 0 | 0 | 2 | 0 | 0 |
| MOVER_AVWAP_SCALP | 1 | 14.254590309939443 | 4.052924830780185 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 28 | 7.089611546345658 | 4.208534409035344 | 7 | 2 | 0 | 20 | 3 | 1 |
| QUIET_COMPRESSION_BREAK | 5 | 5.373046957572098 | 2.7221152899408287 | 0 | 0 | 0 | 1 | 0 | 4 |
| TREND_PULLBACK_EMA | 4 | 2.1214905405008584 | 1.910801355189467 | 0 | 0 | 0 | 1 | 0 | 3 |
| WHALE_MOMENTUM | 1 | 0.4198282700319357 | 2.5034295009122647 | 1 | 1 | 1 | 0 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 6 | 6 | 0.0 | 50.0 | 0.0 | 0.0 | -1.1488 | 4979.85732293129 | 4979.857368946075 |
| DIVERGENCE_CONTINUATION | 6 | 6 | 50.0 | 0.0 | 50.0 | 0.0 | 1.4063 | 2648.350904941559 | 2652.8244799375534 |
| FAILED_AUCTION_RECLAIM | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.5901 | 10979.184967041016 | 10979.184995889664 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2715.6775958538055 | 2715.677615880966 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.4838 | 2019.9967169761658 | 2019.996780872345 |
| MOVER_AVWAP_SCALP | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 4.0529 | 2141.857460975647 | 2142.227874994278 |
| MOVER_TREND_PULLBACK | 28 | 28 | 25.0 | 46.4 | 25.0 | 0.0 | -0.8767 | 3588.566760659218 | 3588.56684756279 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 80.0 | 0.0 | 80.0 | 0.0 | 2.796 | 32863.32213592529 | 32863.32217788696 |
| TREND_PULLBACK_EMA | 4 | 4 | 25.0 | 0.0 | 25.0 | 0.0 | 0.323 | 4232.928658127785 | 4232.928720593452 |
| WHALE_MOMENTUM | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 2.5034 | 2544.5318670272827 | 2544.9294080734253 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 226 | 4 | 89 | 0.0 | 0.0 | None | None | 137 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 997 | 45 | 479 | 25.0 | 0.0 | 4232.928658127785 | 4232.928720593452 | 518 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `492`
- Gating Δ: `10383`
- No-generation Δ: `-128494`
- Fast failures Δ: `1`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -0.0329, "current_avg_pnl": -1.1488, "current_win_rate": 0.0, "previous_avg_pnl": -1.1159, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.5671, "current_avg_pnl": 1.4063, "current_win_rate": 50.0, "previous_avg_pnl": 0.8392, "previous_win_rate": 50.0, "win_rate_delta": 0.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -1.7507, "current_avg_pnl": -1.5901, "current_win_rate": 0.0, "previous_avg_pnl": 0.1606, "previous_win_rate": 28.6, "win_rate_delta": -28.6}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.6868, "current_avg_pnl": -1.4838, "current_win_rate": 0.0, "previous_avg_pnl": -0.797, "previous_win_rate": 25.0, "win_rate_delta": -25.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 3.0327, "current_avg_pnl": 4.0529, "current_win_rate": 100.0, "previous_avg_pnl": 1.0202, "previous_win_rate": 40.0, "win_rate_delta": 60.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.164, "current_avg_pnl": -0.8767, "current_win_rate": 25.0, "previous_avg_pnl": -0.7127, "previous_win_rate": 16.7, "win_rate_delta": 8.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 2.9261, "current_avg_pnl": 2.796, "current_win_rate": 80.0, "previous_avg_pnl": -0.1301, "previous_win_rate": 11.1, "win_rate_delta": 68.9}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": 0.323, "current_avg_pnl": 0.323, "current_win_rate": 25.0, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 25.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -12, "geometry_changed_delta": 0, "geometry_preserved_delta": -496, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -4530.58, "median_terminal_delta_sec": -4540.12, "sl_rate_delta": 0.0, "win_rate_delta": -100.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 29, "geometry_changed_delta": 0, "geometry_preserved_delta": 401, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 4232.93, "median_terminal_delta_sec": 4232.93, "sl_rate_delta": 0.0, "win_rate_delta": 25.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **DIVERGENCE_CONTINUATION**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
