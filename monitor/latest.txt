# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, DIVERGENCE_CONTINUATION
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `7` sec (warning=False)
- Latest performance record age: `1888` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 74 | 74 | 62 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 6717 | 6717 | 6281 | 10 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 61228 | 61237 | 22 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 64995 | 64996 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 64582 | 62552 | 2413 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 65045 | 64544 | 590 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 65818 | 65716 | 138 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 54142 | 54172 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 65146 | 65178 | 16 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 65201 | 63662 | 2220 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 66123 | 72922 | 569 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 61267 | 55411 | 10606 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 65566 | 65567 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 65007 | 65029 | 4 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 64534 | 64376 | 201 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 65891 | 64298 | 2130 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 64250 | 64350 | 132 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 52632 | 51204 | 1771 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 52986 | 52784 | 273 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 61158 | 61194 | 23 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 54176 | 54208 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1943 | 1943 | 1663 | 1 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 697 | 697 | 229 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 9165 | 9165 | 8956 | 13 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 24 | 24 | 19 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 5053 | 5053 | 3961 | 3 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1308 | 1308 | 722 | 31 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 25607 | 25607 | 17538 | 244 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 4 | 4 | 4 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 731 | 731 | 538 | 14 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4652 | 4652 | 4462 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 457 | 457 | 456 | 1 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 933 | 933 | 666 | 10 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 162 | 162 | 80 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=61237): breakout_not_found=31741, basic_filters_failed=18575, move_not_fresh=7168, breakout_stale=2967, retest_proximity_failed=658, volume_spike_missing=124, missing_fvg_or_orderblock=4
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=64996): cls_disabled_merged_into_lsr=64996
- **EVAL::DIVERGENCE_CONTINUATION** (total=62552): cvd_divergence_failed=21839, h1_trend_not_aligned=17130, basic_filters_failed=17047, ema_alignment_reject=5993, retest_proximity_failed=351, missing_fvg_or_orderblock=192
- **EVAL::FAILED_AUCTION_RECLAIM** (total=64544): auction_not_detected=42017, basic_filters_failed=16562, regime_blocked=2417, reclaim_hold_failed=1945, tail_too_small=1591, rsi_reject=12
- **EVAL::FUNDING_EXTREME** (total=65716): funding_not_extreme=44186, basic_filters_failed=16617, missing_funding_rate=3064, ema_alignment_reject=1032, rsi_reject=581, cvd_divergence_failed=120, momentum_reject=90, missing_fvg_or_orderblock=26
- **EVAL::LIQUIDATION_REVERSAL** (total=54172): cascade_threshold_not_met=36550, basic_filters_failed=17032, rsi_reject=294, cvd_divergence_failed=258, missing_fvg_or_orderblock=25, volume_spike_missing=13
- **EVAL::MA_CROSS_TREND_SHIFT** (total=65178): no_ma_cross=46410, basic_filters_failed=17076, ma_cross_cooldown=1044, ma_cross_htf_misaligned=648
- **EVAL::MEAN_REVERT** (total=63662): no_extension=52862, basic_filters_failed=10800
- **EVAL::MOVER_AVWAP_SCALP** (total=72922): no_avwap_tag=29155, basic_filters_failed=19002, no_mover_leg=12846, avwap_slope_against=9588, avwap_reclaim_no_volume=1372, no_avwap_reclaim=959
- **EVAL::MOVER_TREND_PULLBACK** (total=55411): mover_run_too_small=21589, basic_filters_failed=18796, no_reclaim=13699, no_pullback_tag=1327
- **EVAL::OPENING_RANGE_BREAKOUT** (total=65567): feature_disabled=65567
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=65029): regime_blocked=36960, breakout_not_found=17703, basic_filters_failed=6674, adx_reject=3600, ema_alignment_reject=88, rsi_reject=4
- **EVAL::QUIET_COMPRESSION_BREAK** (total=64376): regime_blocked=30346, compression_not_detected=18839, basic_filters_failed=9874, breakout_not_detected=4875, volume_confirmation_failed=420, missing_fvg_or_orderblock=15, rsi_reject=7
- **EVAL::RANGE_FADE** (total=64299): no_range_edge=53490, basic_filters_failed=10809
- **EVAL::SR_FLIP_RETEST** (total=64350): flip_close_not_confirmed=41750, basic_filters_failed=16521, regime_blocked=2398, retest_out_of_zone=1195, h1_break_not_confirmed=991, long_break_volume_thin=978, reclaim_hold_failed=328, long_acceptance_not_held=75, wick_quality_failed=52, ema_alignment_reject=51, whipsaw_flip=8, missing_fvg_or_orderblock=3
- **EVAL::STANDARD** (total=51204): momentum_reject=16457, adx_reject=14738, basic_filters_failed=8009, sweeps_not_detected=4831, macd_reject=3310, ema_alignment_reject=3029, htf_poi_unanchored=750, invalid_sl_geometry=41, rsi_reject=38, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=52784): h1_trend_not_aligned=18931, h1_pullback_not_confirmed=11157, ema_alignment_reject=7092, basic_filters_failed=6953, no_ema_reclaim_close=2614, ema_not_tested_prev=2522, body_conviction_fail=1444, rsi_reject=1148, prev_already_below_emas=366, no_prev_low_break=188, prev_already_above_emas=132, no_prev_high_break=113, momentum_flat=76, ema21_not_tagged=26, momentum_reject=11, missing_fvg_or_orderblock=11
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=61194): breakout_not_found=34191, basic_filters_failed=18572, move_not_fresh=5567, breakout_stale=2392, retest_proximity_failed=394, volume_spike_missing=55, move_exhausted=15, missing_fvg_or_orderblock=8
- **EVAL::WHALE_MOMENTUM** (total=54208): momentum_reject=45588, recent_ticks_insufficient=5692, basic_filters_failed=2928

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=34): execution:overextended=34
- **DIVERGENCE_CONTINUATION** (total=55): setup_compat:regime_VOLATILE_UNSUITABLE=55
- **FAILED_AUCTION_RECLAIM** (total=543): setup_compat:regime_STRONG_TREND=388, execution:overextended=127, setup_compat:regime_VOLATILE_UNSUITABLE=28
- **FUNDING_EXTREME_SIGNAL** (total=550): execution:trigger_not_confirmed=550
- **LIQUIDITY_SWEEP_REVERSAL** (total=2126): execution:trigger_not_confirmed=755, execution:overextended=722, setup_compat:regime_STRONG_TREND=649
- **MA_CROSS_TREND_SHIFT** (total=21): setup_compat:regime_CLEAN_RANGE=8, execution:trigger_not_confirmed=7, setup_compat:regime_DIRTY_RANGE=4, execution:overextended=2
- **MEAN_REVERT** (total=3805): setup_compat:regime_STRONG_TREND=2008, setup_compat:regime_WEAK_TREND=1451, execution:overextended=336, entry_quality=10
- **MOVER_AVWAP_SCALP** (total=780): execution:overextended=387, execution:trigger_not_confirmed=294, entry_quality=99
- **MOVER_TREND_PULLBACK** (total=11092): execution:trigger_not_confirmed=6556, execution:overextended=3337, entry_quality=1199
- **POST_DISPLACEMENT_CONTINUATION** (total=4): execution:overextended=4
- **QUIET_COMPRESSION_BREAK** (total=12): execution:trigger_not_confirmed=12
- **RANGE_FADE** (total=3890): setup_compat:regime_STRONG_TREND=2036, setup_compat:regime_WEAK_TREND=1124, execution:overextended=394, setup_compat:regime_VOLATILE_UNSUITABLE=335, setup_compat:regime_BREAKOUT_EXPANSION=1
- **TREND_PULLBACK_EMA** (total=813): setup_compat:regime_CLEAN_RANGE=421, setup_compat:regime_DIRTY_RANGE=233, setup_compat:regime_VOLATILE_UNSUITABLE=124, entry_quality=35
- **VOLUME_SURGE_BREAKOUT** (total=26): execution:overextended=26

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 102975 | 32.5% |
| TRENDING_DOWN | 68051 | 21.5% |
| QUIET | 67687 | 21.4% |
| TRENDING_UP | 60399 | 19.1% |
| VOLATILE | 17640 | 5.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **230**
- Average confidence gap to threshold: **15.56** (samples=230) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: 1000PEPEUSDT=27, BTCUSDT=26, ARBUSDT=19, XLMUSDT=17, DOTUSDT=15, XRPUSDT=14, LTCUSDT=13, TRUMPUSDT=13, ONDOUSDT=13, WLDUSDT=12

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 9 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 3 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 51 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 5 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 120 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 183 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 3 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 15 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 94 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 79 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 77 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 3 |
| MEAN_REVERT | filtered | min_confidence | 94 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 1 |
| MEAN_REVERT | kept | min_confidence_pass | 26 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 44 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 23 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 121 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 865 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 98 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2223 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 90 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 36 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 34 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 94 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 10 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 44 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 59 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 16 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 9 | 50.00 | 61.00 | 11.00 | 19.80 | 18.60 | 20.00 | 4.00 | 21.70 |
| BREAKDOWN_SHORT | kept | 3 | 73.03 | 65.00 | -8.03 | 19.57 | 19.07 | 20.00 | 5.00 | 9.20 |
| DIVERGENCE_CONTINUATION | filtered | 56 | 47.71 | 63.88 | 16.17 | 20.44 | 19.57 | 17.79 | 2.79 | 21.97 |
| DIVERGENCE_CONTINUATION | kept | 120 | 70.42 | 65.00 | -5.42 | 20.88 | 19.50 | 18.49 | 0.83 | 3.70 |
| FAILED_AUCTION_RECLAIM | filtered | 186 | 45.20 | 64.51 | 19.31 | 19.75 | 19.09 | 20.00 | 2.56 | 17.37 |
| FAILED_AUCTION_RECLAIM | kept | 15 | 68.32 | 65.00 | -3.32 | 20.52 | 20.00 | 20.00 | 3.77 | 3.20 |
| FUNDING_EXTREME_SIGNAL | filtered | 94 | 44.90 | 63.64 | 18.74 | 18.97 | 14.09 | 17.59 | 3.37 | 10.37 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 79 | 60.71 | 64.95 | 4.24 | 21.59 | 19.75 | 19.01 | 3.09 | 8.06 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 77 | 70.20 | 65.00 | -5.20 | 21.24 | 16.08 | 17.48 | 2.08 | 3.93 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.00 | 61.00 | 1.00 | 21.10 | 17.60 | 15.80 | 0.00 | 8.00 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.17 | 65.00 | -3.17 | 20.87 | 17.93 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 95 | 53.03 | 64.49 | 11.46 | 20.34 | 16.33 | 16.28 | 0.00 | 15.35 |
| MEAN_REVERT | kept | 26 | 65.12 | 65.00 | -0.12 | 19.55 | 15.96 | 16.17 | 0.00 | 2.63 |
| MOVER_AVWAP_SCALP | filtered | 67 | 55.20 | 64.46 | 9.26 | 22.62 | 18.18 | 15.80 | 3.98 | 18.89 |
| MOVER_AVWAP_SCALP | kept | 121 | 81.58 | 65.00 | -16.58 | 19.09 | 16.87 | 15.80 | 4.88 | 1.66 |
| MOVER_TREND_PULLBACK | filtered | 963 | 57.25 | 64.60 | 7.35 | 20.08 | 18.85 | 15.80 | 3.95 | 13.48 |
| MOVER_TREND_PULLBACK | kept | 2223 | 74.94 | 65.00 | -9.94 | 20.36 | 18.82 | 15.80 | 4.33 | 2.42 |
| QUIET_COMPRESSION_BREAK | filtered | 126 | 44.74 | 64.94 | 20.20 | 21.04 | 19.61 | 20.00 | 0.00 | 15.05 |
| QUIET_COMPRESSION_BREAK | kept | 34 | 76.12 | 65.00 | -11.12 | 22.57 | 19.75 | 20.00 | 0.00 | 1.88 |
| TREND_PULLBACK_EMA | filtered | 104 | 57.23 | 65.00 | 7.77 | 19.75 | 19.77 | 19.15 | 4.84 | 20.85 |
| TREND_PULLBACK_EMA | kept | 44 | 82.19 | 65.00 | -17.19 | 20.55 | 19.55 | 18.60 | 5.30 | -0.22 |
| VOLUME_SURGE_BREAKOUT | filtered | 59 | 48.67 | 63.64 | 14.97 | 20.37 | 18.92 | 20.00 | 4.26 | 25.61 |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 69.91 | 65.00 | -4.91 | 19.28 | 17.27 | 20.00 | 4.50 | 3.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 9 | 50.00 | 17.00 | 14.00 | 12.00 | 11.00 | 5.00 | 8.70 | 4.00 |
| BREAKDOWN_SHORT | kept | 3 | 73.03 | 22.33 | 16.67 | 13.00 | 12.67 | 5.00 | 7.57 | 5.00 |
| DIVERGENCE_CONTINUATION | filtered | 56 | 47.71 | 21.14 | 12.11 | 5.79 | 13.39 | 5.58 | 8.87 | 2.79 |
| DIVERGENCE_CONTINUATION | kept | 120 | 70.42 | 22.67 | 16.00 | 7.60 | 12.96 | 6.30 | 8.58 | 0.83 |
| FAILED_AUCTION_RECLAIM | filtered | 186 | 45.20 | 20.57 | 16.49 | 6.16 | 12.42 | 7.27 | 6.44 | 2.56 |
| FAILED_AUCTION_RECLAIM | kept | 15 | 68.32 | 22.87 | 14.27 | 4.20 | 10.80 | 8.43 | 7.19 | 3.77 |
| FUNDING_EXTREME_SIGNAL | filtered | 94 | 44.90 | 20.91 | 14.72 | 4.09 | 12.61 | 8.19 | 5.91 | 3.37 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 79 | 60.71 | 23.86 | 14.05 | 3.34 | 12.33 | 4.60 | 7.50 | 3.09 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 77 | 70.20 | 24.14 | 14.16 | 6.86 | 12.56 | 8.07 | 6.26 | 2.08 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.00 | 25.00 | 14.00 | 3.00 | 11.00 | 5.00 | 10.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.17 | 22.33 | 14.00 | 7.00 | 13.00 | 4.17 | 7.67 | 0.00 |
| MEAN_REVERT | filtered | 95 | 53.03 | 25.00 | 15.52 | 7.20 | 10.00 | 5.00 | 5.70 | 0.00 |
| MEAN_REVERT | kept | 26 | 65.12 | 18.23 | 14.92 | 13.27 | 13.00 | 5.00 | 3.32 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 67 | 55.20 | 19.27 | 18.00 | 10.84 | 13.96 | 4.73 | 7.57 | 3.98 |
| MOVER_AVWAP_SCALP | kept | 121 | 81.58 | 19.36 | 18.10 | 11.42 | 14.10 | 6.82 | 9.09 | 4.88 |
| MOVER_TREND_PULLBACK | filtered | 963 | 57.25 | 18.05 | 18.00 | 7.64 | 13.20 | 6.35 | 8.65 | 3.95 |
| MOVER_TREND_PULLBACK | kept | 2223 | 74.94 | 19.27 | 18.02 | 7.69 | 13.20 | 6.74 | 9.24 | 4.33 |
| QUIET_COMPRESSION_BREAK | filtered | 126 | 44.74 | 19.48 | 16.86 | 10.45 | 14.24 | 7.60 | 3.79 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 34 | 76.12 | 18.88 | 17.65 | 12.26 | 14.09 | 8.18 | 8.37 | 0.00 |
| TREND_PULLBACK_EMA | filtered | 104 | 57.23 | 21.03 | 18.00 | 7.57 | 14.52 | 6.87 | 9.16 | 4.84 |
| TREND_PULLBACK_EMA | kept | 44 | 82.19 | 21.57 | 18.00 | 7.74 | 14.34 | 7.75 | 9.11 | 5.30 |
| VOLUME_SURGE_BREAKOUT | filtered | 59 | 48.67 | 19.58 | 14.00 | 12.41 | 14.00 | 5.00 | 8.34 | 4.26 |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 69.91 | 17.00 | 18.00 | 12.00 | 11.19 | 2.81 | 7.41 | 4.50 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 9 | 50.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| BREAKDOWN_SHORT | kept | 3 | 73.03 | 0.00 | 0.00 | 2.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.67** |
| DIVERGENCE_CONTINUATION | filtered | 56 | 47.71 | 0.00 | 0.00 | 2.89 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.89** |
| DIVERGENCE_CONTINUATION | kept | 120 | 70.42 | 0.00 | 0.00 | 1.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.04** |
| FAILED_AUCTION_RECLAIM | filtered | 186 | 45.20 | 0.00 | 0.00 | 3.84 | 0.00 | 0.39 | 0.00 | 0.00 | 0.00 | **4.23** |
| FAILED_AUCTION_RECLAIM | kept | 15 | 68.32 | 0.00 | 0.00 | 3.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.20** |
| FUNDING_EXTREME_SIGNAL | filtered | 94 | 44.90 | 0.00 | 0.00 | 8.16 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.16** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 79 | 60.71 | 0.00 | 0.00 | 7.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **7.85** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 77 | 70.20 | 0.00 | 0.00 | 3.82 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.82** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.00 | 0.00 | 0.00 | 8.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.00** |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.17 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 95 | 53.03 | 0.00 | 0.00 | 0.00 | 0.00 | 2.88 | 0.00 | 0.00 | 0.00 | **2.88** |
| MEAN_REVERT | kept | 26 | 65.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.63 | **2.63** |
| MOVER_AVWAP_SCALP | filtered | 67 | 55.20 | 0.00 | 0.00 | 0.12 | 0.00 | 12.25 | 0.00 | 0.00 | 0.95 | **13.32** |
| MOVER_AVWAP_SCALP | kept | 121 | 81.58 | 0.00 | 0.00 | 0.11 | 0.00 | 0.65 | 0.00 | 0.00 | 0.26 | **1.02** |
| MOVER_TREND_PULLBACK | filtered | 963 | 57.25 | 0.00 | 0.00 | 2.43 | 0.00 | 0.89 | 0.00 | 0.00 | 0.00 | **3.32** |
| MOVER_TREND_PULLBACK | kept | 2223 | 74.94 | 0.00 | 0.00 | 1.35 | 0.00 | 0.09 | 0.00 | 0.00 | 0.00 | **1.44** |
| QUIET_COMPRESSION_BREAK | filtered | 126 | 44.74 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.00 | 0.00 | 5.05 | **6.65** |
| QUIET_COMPRESSION_BREAK | kept | 34 | 76.12 | 0.00 | 0.00 | 0.42 | 0.00 | 0.38 | 0.00 | 0.00 | 0.00 | **0.80** |
| TREND_PULLBACK_EMA | filtered | 104 | 57.23 | 0.00 | 0.00 | 7.51 | 0.00 | 1.04 | 0.00 | 0.00 | 0.00 | **8.55** |
| TREND_PULLBACK_EMA | kept | 44 | 82.19 | 0.00 | 0.00 | 1.13 | 0.00 | 0.49 | 0.00 | 0.00 | 0.00 | **1.62** |
| VOLUME_SURGE_BREAKOUT | filtered | 59 | 48.67 | 0.00 | 0.00 | 7.32 | 0.00 | 0.00 | 0.00 | 0.00 | 0.51 | **7.83** |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 69.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **61247 held of 119821 seen** across 20 strategies; 1397 cells past the sample floor; **516 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 27329 | 325/27004/0 | 41% | -0.23 | NY/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL (+1.22R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/MIDCAP (-1.16R) |
| MOVER_AVWAP_SCALP | 6821 | 81/6740/0 | 41% | -0.21 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 3491 | 145/3346/0 | 47% | -0.12 | ASIA/RANGE/NORMAL/BTC_NEUTRAL/MAJOR (+0.40R) | LONDON/DISTRIBUTION/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.11R) |
| DIVERGENCE_CONTINUATION | 3358 | 46/3312/0 | 49% | -0.11 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| FAILED_AUCTION_RECLAIM | 3109 | 91/3018/0 | 44% | -0.17 | LONDON/QUIET/NORMAL/BTC_RISING (+0.93R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| TREND_PULLBACK_EMA | 2977 | 20/2957/0 | 43% | -0.27 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/ALTCOIN (+1.33R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN (-1.35R) |
| SHADOW_FUNDING_FADE | 2586 | 0/0/2586 | 28% | -0.52 | ASIA/RANGE/NORMAL/BTC_RISING (-0.09R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_MEAN_REVERT | 2563 | 0/0/2563 | 38% | -0.23 | OVERLAP/MARKUP/NORMAL/BTC_NEUTRAL (+0.25R) | ASIA/MARKUP/NORMAL/BTC_RISING (-1.02R) |
| SHADOW_RANGE_FADE | 2230 | 0/0/2230 | 35% | -0.19 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.31R) | OVERLAP/QUIET/COMPRESSED/BTC_FALLING (-1.19R) |
| LIQUIDITY_SWEEP_REVERSAL | 2202 | 51/2151/0 | 47% | -0.32 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING/MIDCAP (+1.11R) | OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL (-1.62R) |
| FUNDING_EXTREME_SIGNAL | 1140 | 0/1140/0 | 40% | -0.34 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL (+1.05R) | LONDON/RANGE/NORMAL/BTC_FALLING (-1.34R) |
| SR_FLIP_RETEST | 967 | 2/965/0 | 49% | -0.25 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| VOLUME_SURGE_BREAKOUT | 934 | 0/934/0 | 31% | -0.30 | ASIA/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.42R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| MEAN_REVERT | 924 | 12/912/0 | 49% | -0.13 | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (+1.06R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| RANGE_FADE | 236 | 0/236/0 | 23% | -0.35 | LONDON/DISTRIBUTION/NORMAL/BTC_FALLING (+1.61R) | ASIA/RANGE/EXPANDED/BTC_NEUTRAL (-1.25R) |
| SHADOW_CASCADE_REVERSAL | 204 | 0/0/204 | 59% | -0.00 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.03R) | ASIA/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (-0.06R) |
| BREAKDOWN_SHORT | 94 | 22/72/0 | 51% | +0.47 | — | — |
| MA_CROSS_TREND_SHIFT | 48 | 6/42/0 | 50% | -0.24 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 32 | 4/28/0 | 81% | +0.20 | — | — |
| LIQUIDATION_REVERSAL | 2 | 0/2/0 | 0% | -1.12 | — | — |

- **Strongest cells**: `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING` +1.61R (n=19, STRONG); `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN` +1.61R (n=19, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL/ALTCOIN` -1.62R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL` -1.62R (n=15, NEGATIVE); `TREND_PULLBACK_EMA @ LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN` -1.35R (n=19, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 216 | 43% / -0.34R | 216 | 57% / -0.06R | +0.27 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 48 | 27% / -0.40R | 48 | 31% / -0.17R | +0.22 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 301 | 48% / -0.27R | 301 | 57% / -0.11R | +0.17 | **ATR** |
| SR_FLIP_RETEST | 101 | 48% / -0.26R | 101 | 58% / -0.10R | +0.16 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 136 | 42% / -0.34R | 136 | 54% / -0.18R | +0.16 | **ATR** |
| MOVER_TREND_PULLBACK | 2862 | 46% / -0.17R | 2862 | 51% / -0.05R | +0.12 | **ATR** |
| DIVERGENCE_CONTINUATION | 281 | 47% / -0.10R | 281 | 54% / -0.02R | +0.08 | **ATR** |
| MOVER_AVWAP_SCALP | 408 | 52% / -0.05R | 408 | 58% / +0.01R | +0.07 | **ATR** |
| FAILED_AUCTION_RECLAIM | 248 | 43% / -0.13R | 248 | 45% / -0.08R | +0.06 | **ATR** |
| MEAN_REVERT | 77 | 52% / -0.00R | 77 | 52% / +0.01R | +0.01 | **ATR** |
| QUIET_COMPRESSION_BREAK | 565 | 46% / -0.12R | 565 | 46% / -0.12R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 16 | 56% / -0.12R | 16 | 56% / -0.12R | -0.01 | **FIXED** |
| RANGE_FADE | 12 | 25% / +0.01R | 12 | 25% / -0.13R | — | **MEASURING** |
| BREAKDOWN_SHORT | 11 | 55% / -0.01R | 11 | 55% / -0.20R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 4764 | 28% | -0.17R | 269 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 408 | 55% | -0.00R | 122 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 30 | 30% | -0.18R | 25 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 3618 | 37% / -0.05R | +0.75 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 325 | 36% / -0.22R | +0.43 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 504 | 38% / -0.13R | +0.35 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 284 | 36% / -0.02R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 301 | 45% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 142 | 35% / -0.55R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 197 | 35% / -0.04R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 62 | 24% / -0.62R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 24 | 33% / -0.19R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 23 | 43% / -0.04R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 508 | 36% / -0.10R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 71 | 35% / -0.24R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 63 | 52% / +0.10R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 7 | 71% / +3.59R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 8 | 38% / +0.59R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 1 | 100% / +1.24R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **5** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 284/5322 disagreed (5.3%) (streak 11/6) (sustained 11 cycles)
- **ALERT** `entry_quality_effective` — entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=87, cvd_aligned=19, mover_stack_15m=3, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 9/6) (sustained 9 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=-0.31R (bound 0.3) (streak 134/6) (sustained 134 cycles)
- **ALERT** `tuned_variants` — 42 non-stamps — atr_arm_uncomputable=42 (seen=2171 stamped=263 skipped=1866) (streak 21/6) (sustained 21 cycles)
- **ALERT** `market_brain_cadence` — last review 21.3h ago, one expected every hour (streak 134/2) (sustained 134 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 15256278 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 22 arms current, none stalled; covering 2040/2040 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 46 arms current, none stalled; covering 1044/1044 signals (100%) | 0 |
| auto_dispatch | ok | 19 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=19. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 196/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 49301.00 | 0 |
| candle_coverage | ok | 82/82 symbols with ≥20 15m candles, 82/82 updated within 45m [fresh=82; 76 Tier-1 futures + 6 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 770 dup bars, 0 undedupable; ws 0 out-of-order, 167 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 42 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +25 / upstream +27 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1186/1206 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 3 promoted today, nothing refused | 0 |
| dark_resolution | ok | 121 open rows, all advancing | 0 |
| dark_sar_arms | ok | no open arms; covering 1184/1204 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 3826718 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 76 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=-0.31R (bound 0.3) (streak 134/6) | 134 |
| emission_controller | ok | last cycle 1s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=875, MOVER_AVWAP_SCALP=347, MOVER_TREND_PULLBACK=3960, RANGE_FADE=635, TREND_PULLBACK_EMA=183), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=87, cvd_aligned=19, mover_stack_15m=3, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 9/6) | 9 |
| firestore_read_budget | ok | 1,275 reads/day of 50,000 [engine 1,275, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +1 / upstream +339 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 27321 frozen value(s) avoided; 73090 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | violating | last review 21.3h ago, one expected every hour (streak 134/2) | 134 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.12R over n=912 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +5 / upstream +339 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 6 held, 6 with scan counts, 5 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2948 rows held, 4721528 evicted (sampled: execution:trigger_not_confirmed 390/1630588, execution:overextended 390/1422312, setup_compat:regime_STRONG_TREND 390/856251) | 0 |
| price_action_lane | ok | 238044 evaluated, 307 emitted; layer1 307 stamped / 0 blind; cooldown=29705, delta_opposed=22055, no_footprint=81337, no_sweep=83865, rr_below_floor=20775 | 0 |
| promoted_pair_integrity | ok | 6/6 promoted pairs present in universe | 0 |
| range_fade_emission | ok | fully gated, and correctly: RANGE_FADE POST-SCORING counterfactuals measure -0.35R over n=236 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| range_fade_path | violating | upstream +339 but output +0 (streak 2/72) | 2 |
| sar_alignment_crosscheck | violating | 284/5322 disagreed (5.3%) (streak 11/6) | 11 |
| sar_exit_shadow | ok | output +2 / upstream +339 | 0 |
| sar_hold_arm | ok | 1778 held arms settled, 222 unscored, 43 still walking (37 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 16/68 unfetchable (24%); top cause: gap or duplicate bar in the 15m window; symbols: AEROUSDT, APTUSDT, FLUIDUSDT, MAGMAUSDT, TRIAUSDT +1 more | 0 |
| sar_live_arms | ok | 43 arms current, none stalled; covering 1041/1041 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 468 records await one (52 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 34.05s, worst 190.91s over 3029 lifetime cycles; lifetime 71 over 60s, 8 over 120s (plus 2/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 3.58s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 78450 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 3s ago (0.57s to run, worst 128.97s), 416 overrun(s) of 2795 cycles, TTL 900s; slowest engine_state=0.14s, signals=0.13s, activity=0.08s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +128 / upstream +339 | 0 |
| structural_snap | ok | 6000/6000 measured, 34 blind, 0 levels moved (refusals: redetect_cooldown=563) | 0 |
| structural_veto_lane | ok | 758 stamped; 0 with no readable level book, 3 with clear air ahead, 538 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +339 / upstream +27 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 42 non-stamps — atr_arm_uncomputable=42 (seen=2171 stamped=263 skipped=1866) (streak 21/6) | 21 |
| unlock_shorts | ok | 13 open, 45 scheduled, calendar 5.5h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1466606`
- `Path funnel` emissions: `41`
- `Regime distribution` emissions: `41`
- `QUIET_SCALP_BLOCK` events: `230`
- `confidence_gate` events: `4521`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **40**
- Total REST-fallback activations: **4**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 4 | 10197 | 15223 | 19161 | 0 |
| futures_aggtrade | 33 | 15053 | 51637 | 86370 | 0 |
| futures_depth | 2 | 11980 | 11980 | 29697 | 0 |
| futures_liq | 1 | 4254 | 4254 | 4254 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 4 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=242772] state[populated=242772] buckets[many=242772] sources[none] quality[none]
- funding_rate: presence[absent=21690, present=221082] state[empty=21690, populated=221082] buckets[few=221082, none=21690] sources[none] quality[none]
- liquidation_clusters: presence[absent=148427, present=94345] state[empty=148427, populated=94345] buckets[few=73557, none=148427, some=20788] sources[none] quality[none]
- oi_snapshot: presence[absent=21153, present=221619] state[empty=21153, populated=221619] buckets[few=129, many=220448, none=21153, some=1042] sources[none] quality[none]
- order_book: presence[absent=83073, present=159699] state[populated=159699, unavailable=83073] buckets[few=159699, none=83073] sources[book_ticker=159699, unavailable=83073] quality[none=83073, top_of_book_only=159699]
- orderblocks: presence[absent=242772] state[empty=242772] buckets[none=242772] sources[measured_dark=242772] quality[none]
- recent_ticks: presence[present=242772] state[populated=242772] buckets[many=242772] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.243855953216553` sec
- Median create→first breach: `9082.184244155884` sec
- Median create→terminal: `9082.184621095657` sec
- Median first breach→terminal: `7.581710815429688e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 1.2922410152149557 | 3.0 | 0.4307470050716519 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.8 | 1.2096018735362997 | 0.6613746369796704 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 1 | 1 | 1.5487632278766295 | 1.5487633146461217 | 0.9999999439749823 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 1.3560803821583334 | 1.642949793027742 | 0.8905557242047446 | 0 | 3 |
| MOVER_AVWAP_SCALP | 3 | 3 | 1.5551015078294559 | 1.6785841020052477 | 0.9251023908491768 | 0 | 3 |
| MOVER_TREND_PULLBACK | 20 | 20 | 4.219882280824681 | 3.0 | 1.6838727200108758 | 16 | 4 |
| QUIET_COMPRESSION_BREAK | 7 | 7 | 1.1614163961115016 | 1.3144841269841285 | 0.8835530017210508 | 0 | 5 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.7800000000000086 | 1.3555485365340099 | 0.5754128155339857 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 4.669589698685947 | 4.669589698685947 | 0 | 0 | 0 | 0 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 3 | 1.5573770491803325 | 1.5573770491803325 | 0 | 0 | 0 | 0 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 1 | 3.0975264540995013 | 3.0975264540995013 | 0 | 0 | 0 | 0 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 2.5271307981129123 | 2.550442149465071 | 2 | 0 | 0 | 0 | 0 | 2 |
| MOVER_AVWAP_SCALP | 3 | 1.5551015074626886 | 2.236730705318225 | 3 | 1 | 1 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 20 | 5.481484241979927 | 3.9598649999999918 | 9 | 2 | 2 | 11 | 0 | 0 |
| QUIET_COMPRESSION_BREAK | 7 | 2.903541023662549 | 2.903541023662549 | 0 | 0 | 0 | 0 | 0 | 7 |
| TREND_PULLBACK_EMA | 1 | 2.121499263002738 | 2.121499263002738 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 0.0 | 50.0 | 0.0 | 0.0 | 4.0283 | 23654.091103076935 | 23654.526797533035 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.3255 | 27564.384794950485 | 27564.38485813141 |
| FAILED_AUCTION_RECLAIM | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 27699.665632009506 | 27699.665678024292 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 25.0 | 75.0 | 25.0 | 0.0 | -1.0331 | 4020.1072585582733 | 4021.6691460609436 |
| MOVER_AVWAP_SCALP | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.0505 | 12592.479194164276 | 12592.47922706604 |
| MOVER_TREND_PULLBACK | 20 | 20 | 10.0 | 75.0 | 10.0 | 0.0 | -2.1581 | 5109.733371376991 | 5109.733392953873 |
| QUIET_COMPRESSION_BREAK | 7 | 7 | 42.9 | 42.9 | 42.9 | 0.0 | 0.8318 | 8699.30407500267 | 8700.269100904465 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 24257.050858974457 | 24257.05095601082 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 457 | 1 | 456 | 0.0 | 0.0 | None | None | 1 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 933 | 10 | 666 | 0.0 | 0.0 | 24257.050858974457 | 24257.05095601082 | 267 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-132`
- Gating Δ: `-6342`
- No-generation Δ: `-62053`
- Fast failures Δ: `0`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -0.3255, "current_avg_pnl": -0.3255, "current_win_rate": 33.3, "previous_avg_pnl": 0.0, "previous_win_rate": 0.0, "win_rate_delta": 33.3}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -1.19, "current_avg_pnl": -1.0331, "current_win_rate": 25.0, "previous_avg_pnl": 0.1569, "previous_win_rate": 50.0, "win_rate_delta": -25.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.544, "current_avg_pnl": -1.0505, "current_win_rate": 0.0, "previous_avg_pnl": 0.4935, "previous_win_rate": 50.0, "win_rate_delta": -50.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -2.0371, "current_avg_pnl": -2.1581, "current_win_rate": 10.0, "previous_avg_pnl": -0.121, "previous_win_rate": 17.9, "win_rate_delta": -7.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.2856, "current_avg_pnl": 0.8318, "current_win_rate": 42.9, "previous_avg_pnl": 0.5462, "previous_win_rate": 20.0, "win_rate_delta": 22.9}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -3, "geometry_changed_delta": 0, "geometry_preserved_delta": -112, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -8, "geometry_changed_delta": 0, "geometry_preserved_delta": 0, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 24257.05, "median_terminal_delta_sec": 24257.05, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
