# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, MEAN_REVERT, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: MOVER_AVWAP_SCALP
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `3` sec (warning=False)
- Latest performance record age: `1888` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 51 | 51 | 41 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 7590 | 7590 | 6707 | 6 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 85261 | 85291 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 85916 | 85916 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 85456 | 83359 | 2540 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 85983 | 84868 | 1248 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 85351 | 85134 | 266 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 72426 | 72440 | 7 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 86125 | 86172 | 7 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 86188 | 83132 | 4224 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 89863 | 97911 | 1092 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 85313 | 78994 | 10807 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 84781 | 84781 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 85923 | 85922 | 52 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 85411 | 85391 | 54 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 87362 | 84867 | 3327 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 84787 | 85053 | 291 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 71851 | 68374 | 3950 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 72331 | 72114 | 308 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 85195 | 85191 | 66 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 72454 | 72488 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3592 | 3592 | 3194 | 10 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 812 | 812 | 358 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 17 | 17 | 17 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 16067 | 16067 | 15543 | 27 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 14 | 14 | 6 | 1 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 8654 | 8654 | 6560 | 5 | active-low-quality (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 2719 | 2719 | 657 | 64 | active-healthy (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 25977 | 25977 | 13112 | 354 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 114 | 114 | 105 | 1 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 259 | 259 | 213 | 2 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 6807 | 6807 | 6080 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 837 | 837 | 407 | 9 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1281 | 1281 | 1000 | 26 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 196 | 196 | 117 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=85291): breakout_not_found=43828, basic_filters_failed=23600, move_not_fresh=12977, breakout_stale=3880, retest_proximity_failed=811, volume_spike_missing=186, move_exhausted=6, missing_fvg_or_orderblock=3
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=85916): cls_disabled_merged_into_lsr=85916
- **EVAL::DIVERGENCE_CONTINUATION** (total=83359): cvd_divergence_failed=31973, h1_trend_not_aligned=23707, basic_filters_failed=20388, ema_alignment_reject=6012, retest_proximity_failed=1086, missing_fvg_or_orderblock=193
- **EVAL::FAILED_AUCTION_RECLAIM** (total=84868): auction_not_detected=53868, basic_filters_failed=19965, reclaim_hold_failed=4919, tail_too_small=3700, regime_blocked=2209, rsi_reject=207
- **EVAL::FUNDING_EXTREME** (total=85134): funding_not_extreme=56464, basic_filters_failed=16797, missing_funding_rate=7881, ema_alignment_reject=2452, rsi_reject=974, cvd_divergence_failed=290, momentum_reject=250, missing_fvg_or_orderblock=26
- **EVAL::LIQUIDATION_REVERSAL** (total=72440): cascade_threshold_not_met=51567, basic_filters_failed=20061, cvd_divergence_failed=484, rsi_reject=299, missing_fvg_or_orderblock=21, volume_spike_missing=8
- **EVAL::MA_CROSS_TREND_SHIFT** (total=86172): no_ma_cross=63685, basic_filters_failed=20412, ma_cross_cooldown=1078, ma_cross_htf_misaligned=997
- **EVAL::MEAN_REVERT** (total=83132): no_extension=70337, basic_filters_failed=12795
- **EVAL::MOVER_AVWAP_SCALP** (total=97911): no_avwap_tag=38144, no_mover_leg=24515, basic_filters_failed=23878, avwap_slope_against=7252, avwap_reclaim_no_volume=2287, no_avwap_reclaim=1809, anchor_too_recent=26
- **EVAL::MOVER_TREND_PULLBACK** (total=78994): mover_run_too_small=36014, basic_filters_failed=23775, no_reclaim=16871, no_pullback_tag=2334
- **EVAL::OPENING_RANGE_BREAKOUT** (total=84781): feature_disabled=84781
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=85922): regime_blocked=42234, breakout_not_found=33029, basic_filters_failed=7464, adx_reject=3093, ema_alignment_reject=90, rsi_reject=12
- **EVAL::QUIET_COMPRESSION_BREAK** (total=85391): regime_blocked=45685, compression_not_detected=25805, basic_filters_failed=12484, breakout_not_detected=1257, volume_confirmation_failed=159, rsi_reject=1
- **EVAL::RANGE_FADE** (total=84867): no_range_edge=72072, basic_filters_failed=12795
- **EVAL::SR_FLIP_RETEST** (total=85053): flip_close_not_confirmed=54258, basic_filters_failed=19925, retest_out_of_zone=2675, h1_break_not_confirmed=2661, long_break_volume_thin=2304, regime_blocked=2188, reclaim_hold_failed=730, ema_alignment_reject=87, whipsaw_flip=85, wick_quality_failed=70, long_acceptance_not_held=51, missing_fvg_or_orderblock=19
- **EVAL::STANDARD** (total=68374): momentum_reject=27298, adx_reject=12102, basic_filters_failed=10054, ema_alignment_reject=6905, sweeps_not_detected=6481, macd_reject=4753, htf_poi_unanchored=672, rsi_reject=58, invalid_sl_geometry=49, mtf_reject=2
- **EVAL::TREND_PULLBACK** (total=72114): h1_trend_not_aligned=26583, h1_pullback_not_confirmed=11485, ema_alignment_reject=10398, basic_filters_failed=10396, ema_not_tested_prev=4629, no_ema_reclaim_close=3472, body_conviction_fail=1970, rsi_reject=1932, prev_already_below_emas=430, no_prev_low_break=249, prev_already_above_emas=225, no_prev_high_break=137, momentum_flat=115, momentum_reject=44, ema21_not_tagged=33, missing_fvg_or_orderblock=16
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=85191): breakout_not_found=47794, basic_filters_failed=23595, move_not_fresh=10226, breakout_stale=2467, retest_proximity_failed=934, volume_spike_missing=156, missing_fvg_or_orderblock=11, move_exhausted=6, ema_alignment_reject=2
- **EVAL::WHALE_MOMENTUM** (total=72488): momentum_reject=60138, recent_ticks_insufficient=9761, basic_filters_failed=2589

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=9): execution:overextended=9
- **DIVERGENCE_CONTINUATION** (total=411): setup_compat:regime_VOLATILE_UNSUITABLE=404, setup_compat:regime_BREAKOUT_EXPANSION=7
- **FAILED_AUCTION_RECLAIM** (total=1392): setup_compat:regime_STRONG_TREND=1044, execution:overextended=342, setup_compat:regime_VOLATILE_UNSUITABLE=6
- **FUNDING_EXTREME_SIGNAL** (total=628): execution:trigger_not_confirmed=628
- **LIQUIDATION_REVERSAL** (total=17): execution:trigger_not_confirmed=17
- **LIQUIDITY_SWEEP_REVERSAL** (total=6473): setup_compat:regime_STRONG_TREND=2648, execution:trigger_not_confirmed=2049, execution:overextended=1776
- **MA_CROSS_TREND_SHIFT** (total=10): execution:trigger_not_confirmed=3, execution:overextended=3, setup_compat:regime_VOLATILE_UNSUITABLE=2, setup_compat:regime_DIRTY_RANGE=2
- **MEAN_REVERT** (total=6347): setup_compat:regime_STRONG_TREND=4135, setup_compat:regime_WEAK_TREND=1345, execution:overextended=847, entry_quality=20
- **MOVER_AVWAP_SCALP** (total=2373): execution:overextended=1840, entry_quality=342, execution:trigger_not_confirmed=191
- **MOVER_TREND_PULLBACK** (total=13206): execution:trigger_not_confirmed=6689, execution:overextended=4192, entry_quality=2325
- **RANGE_FADE** (total=5289): setup_compat:regime_STRONG_TREND=3261, setup_compat:regime_WEAK_TREND=1310, setup_compat:regime_VOLATILE_UNSUITABLE=477, execution:overextended=221, context_edge=16, setup_compat:regime_BREAKOUT_EXPANSION=4
- **TREND_PULLBACK_EMA** (total=1073): setup_compat:regime_CLEAN_RANGE=544, setup_compat:regime_DIRTY_RANGE=408, entry_quality=70, setup_compat:regime_VOLATILE_UNSUITABLE=51
- **VOLUME_SURGE_BREAKOUT** (total=54): execution:overextended=54

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 161012 | 36.3% |
| TRENDING_DOWN | 109763 | 24.8% |
| TRENDING_UP | 100914 | 22.8% |
| QUIET | 49743 | 11.2% |
| VOLATILE | 21982 | 5.0% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **120**
- Average confidence gap to threshold: **12.16** (samples=120) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: DOTUSDT=23, 1000PEPEUSDT=20, FILUSDT=14, NEARUSDT=12, HBARUSDT=8, TRUMPUSDT=7, POWERUSDT=6, BTCUSDT=5, SUIUSDT=5, ADAUSDT=5

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 1 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 157 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 64 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 120 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 9 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 47 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 34 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 40 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 12 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 101 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | filtered | min_confidence | 70 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 1 |
| MEAN_REVERT | kept | min_confidence_pass | 5 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 523 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 10 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 9 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 880 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1249 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 52 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 4919 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 9 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 22 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 22 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 2 |
| SR_FLIP_RETEST | filtered | min_confidence | 93 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 116 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 14 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 9 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 96 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 78 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 87.00 | 65.00 | -22.00 | 21.80 | 17.40 | 20.00 | 6.00 | 3.00 |
| DIVERGENCE_CONTINUATION | filtered | 157 | 53.36 | 64.69 | 11.33 | 20.00 | 19.42 | 18.09 | 3.13 | 13.89 |
| DIVERGENCE_CONTINUATION | kept | 64 | 67.60 | 65.00 | -2.60 | 20.04 | 19.88 | 18.69 | 1.48 | -1.21 |
| FAILED_AUCTION_RECLAIM | filtered | 129 | 50.54 | 64.44 | 13.90 | 20.17 | 19.52 | 20.00 | 4.12 | 6.99 |
| FAILED_AUCTION_RECLAIM | kept | 47 | 69.46 | 65.00 | -4.46 | 19.58 | 18.60 | 20.00 | 3.57 | 1.56 |
| FUNDING_EXTREME_SIGNAL | filtered | 34 | 45.62 | 62.18 | 16.56 | 20.41 | 14.59 | 16.78 | 3.12 | 10.58 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 52 | 56.32 | 64.62 | 8.30 | 20.69 | 19.35 | 18.43 | 2.15 | 11.33 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 101 | 68.39 | 65.00 | -3.39 | 20.39 | 18.67 | 17.73 | 2.43 | 1.33 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 61.00 | 4.50 | 21.20 | 20.00 | 15.80 | 0.00 | 11.00 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 66.90 | 65.00 | -1.90 | 19.50 | 14.00 | 15.80 | 0.00 | 1.10 |
| MEAN_REVERT | filtered | 71 | 54.04 | 64.10 | 10.06 | 19.76 | 14.53 | 17.64 | 0.00 | 17.31 |
| MEAN_REVERT | kept | 5 | 67.02 | 65.00 | -2.02 | 20.10 | 14.42 | 16.16 | 0.00 | 1.98 |
| MOVER_AVWAP_SCALP | filtered | 542 | 59.63 | 64.09 | 4.46 | 19.77 | 14.86 | 15.80 | 3.33 | 4.67 |
| MOVER_AVWAP_SCALP | kept | 880 | 78.03 | 65.00 | -13.03 | 20.62 | 15.09 | 15.80 | 4.05 | 1.38 |
| MOVER_TREND_PULLBACK | filtered | 1301 | 57.93 | 64.47 | 6.54 | 20.12 | 18.43 | 15.80 | 3.79 | 11.20 |
| MOVER_TREND_PULLBACK | kept | 4919 | 76.26 | 65.00 | -11.26 | 20.17 | 18.61 | 15.80 | 4.31 | 1.45 |
| POST_DISPLACEMENT_CONTINUATION | kept | 9 | 74.29 | 65.00 | -9.29 | 21.14 | 19.98 | 17.29 | 4.50 | 6.06 |
| QUIET_COMPRESSION_BREAK | filtered | 44 | 44.05 | 64.09 | 20.04 | 21.33 | 19.54 | 20.00 | 0.00 | 12.46 |
| QUIET_COMPRESSION_BREAK | kept | 2 | 70.05 | 65.00 | -5.05 | 20.30 | 19.05 | 20.00 | 0.00 | 3.10 |
| SR_FLIP_RETEST | filtered | 93 | 60.70 | 65.00 | 4.30 | 19.74 | 20.00 | 15.85 | 1.44 | 8.25 |
| SR_FLIP_RETEST | kept | 116 | 69.22 | 65.00 | -4.22 | 19.14 | 20.00 | 15.48 | 2.29 | 1.45 |
| TREND_PULLBACK_EMA | filtered | 23 | 51.17 | 65.00 | 13.83 | 20.95 | 19.97 | 17.64 | 4.91 | 28.24 |
| TREND_PULLBACK_EMA | kept | 96 | 76.79 | 65.00 | -11.79 | 21.41 | 19.82 | 18.42 | 4.81 | 0.52 |
| VOLUME_SURGE_BREAKOUT | filtered | 78 | 59.24 | 64.33 | 5.09 | 20.90 | 18.49 | 20.00 | 4.60 | 5.62 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 66.80 | 65.00 | -1.80 | 21.20 | 18.90 | 20.00 | 5.50 | 3.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 87.00 | 25.00 | 18.00 | 12.00 | 14.00 | 5.00 | 10.00 | 6.00 |
| DIVERGENCE_CONTINUATION | filtered | 157 | 53.36 | 21.43 | 15.01 | 6.02 | 11.27 | 5.19 | 7.49 | 3.13 |
| DIVERGENCE_CONTINUATION | kept | 64 | 67.60 | 22.00 | 12.38 | 6.00 | 11.97 | 5.43 | 8.54 | 1.48 |
| FAILED_AUCTION_RECLAIM | filtered | 129 | 50.54 | 23.74 | 17.26 | 3.67 | 10.57 | 5.40 | 6.48 | 4.12 |
| FAILED_AUCTION_RECLAIM | kept | 47 | 69.46 | 23.13 | 14.51 | 4.28 | 11.64 | 7.32 | 6.89 | 3.57 |
| FUNDING_EXTREME_SIGNAL | filtered | 34 | 45.62 | 22.65 | 11.24 | 3.88 | 13.29 | 8.15 | 5.35 | 3.12 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 52 | 56.32 | 19.00 | 14.38 | 7.04 | 13.10 | 4.42 | 7.56 | 2.15 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 101 | 68.39 | 22.45 | 14.59 | 4.99 | 12.54 | 5.78 | 6.97 | 2.43 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 17.00 | 14.00 | 3.00 | 17.00 | 8.50 | 8.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 66.90 | 17.00 | 14.00 | 9.00 | 14.00 | 5.00 | 9.00 | 0.00 |
| MEAN_REVERT | filtered | 71 | 54.04 | 17.79 | 17.77 | 12.21 | 12.94 | 5.00 | 6.52 | 0.00 |
| MEAN_REVERT | kept | 5 | 67.02 | 21.80 | 16.40 | 6.60 | 13.00 | 5.00 | 6.22 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 542 | 59.63 | 18.69 | 18.00 | 12.86 | 13.77 | 6.87 | 5.13 | 3.33 |
| MOVER_AVWAP_SCALP | kept | 880 | 78.03 | 18.72 | 18.01 | 13.40 | 13.78 | 7.76 | 6.16 | 4.05 |
| MOVER_TREND_PULLBACK | filtered | 1301 | 57.93 | 17.69 | 18.00 | 7.82 | 12.48 | 6.12 | 8.04 | 3.79 |
| MOVER_TREND_PULLBACK | kept | 4919 | 76.26 | 19.46 | 18.00 | 8.01 | 12.48 | 6.52 | 9.05 | 4.31 |
| POST_DISPLACEMENT_CONTINUATION | kept | 9 | 74.29 | 17.00 | 18.00 | 15.00 | 14.00 | 5.00 | 6.84 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 44 | 44.05 | 19.55 | 16.00 | 11.25 | 14.00 | 7.66 | 3.09 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 2 | 70.05 | 17.00 | 16.00 | 10.50 | 14.00 | 8.50 | 7.15 | 0.00 |
| SR_FLIP_RETEST | filtered | 93 | 60.70 | 18.70 | 18.00 | 3.45 | 12.81 | 5.72 | 8.88 | 1.44 |
| SR_FLIP_RETEST | kept | 116 | 69.22 | 21.00 | 17.91 | 3.23 | 12.38 | 5.68 | 8.32 | 2.29 |
| TREND_PULLBACK_EMA | filtered | 23 | 51.17 | 18.39 | 18.00 | 9.20 | 14.00 | 5.65 | 9.26 | 4.91 |
| TREND_PULLBACK_EMA | kept | 96 | 76.79 | 18.10 | 18.00 | 7.70 | 14.25 | 5.55 | 9.53 | 4.81 |
| VOLUME_SURGE_BREAKOUT | filtered | 78 | 59.24 | 23.36 | 16.92 | 12.08 | 13.85 | 4.90 | 4.16 | 4.60 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 66.80 | 25.00 | 14.00 | 12.00 | 14.00 | 5.00 | 9.30 | 5.50 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 87.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 157 | 53.36 | 0.00 | 0.00 | 1.64 | 0.00 | 0.76 | 0.00 | 0.00 | 0.00 | **2.40** |
| DIVERGENCE_CONTINUATION | kept | 64 | 67.60 | 0.00 | 0.00 | 0.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.15** |
| FAILED_AUCTION_RECLAIM | filtered | 129 | 50.54 | 0.00 | 0.00 | 4.59 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.59** |
| FAILED_AUCTION_RECLAIM | kept | 47 | 69.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.15 | 0.00 | 0.00 | 0.00 | **0.15** |
| FUNDING_EXTREME_SIGNAL | filtered | 34 | 45.62 | 0.00 | 0.00 | 5.06 | 0.00 | 0.35 | 0.00 | 0.00 | 0.00 | **5.41** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 52 | 56.32 | 0.00 | 0.00 | 2.12 | 0.00 | 6.05 | 0.00 | 0.00 | 0.00 | **8.17** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 101 | 68.39 | 0.00 | 0.00 | 0.36 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.36** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 66.90 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 71 | 54.04 | 0.00 | 0.00 | 2.48 | 0.00 | 7.74 | 0.00 | 0.00 | 0.00 | **10.22** |
| MEAN_REVERT | kept | 5 | 67.02 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.60** |
| MOVER_AVWAP_SCALP | filtered | 542 | 59.63 | 0.00 | 0.00 | 1.61 | 0.00 | 1.04 | 0.00 | 0.00 | 0.79 | **3.44** |
| MOVER_AVWAP_SCALP | kept | 880 | 78.03 | 0.04 | 0.00 | 0.16 | 0.00 | 0.67 | 0.00 | 0.00 | 0.07 | **0.94** |
| MOVER_TREND_PULLBACK | filtered | 1301 | 57.93 | 0.00 | 0.00 | 2.05 | 0.00 | 0.50 | 0.06 | 0.00 | 0.24 | **2.85** |
| MOVER_TREND_PULLBACK | kept | 4919 | 76.26 | 0.00 | 0.00 | 0.34 | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 | **0.40** |
| POST_DISPLACEMENT_CONTINUATION | kept | 9 | 74.29 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 44 | 44.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.35 | **3.35** |
| QUIET_COMPRESSION_BREAK | kept | 2 | 70.05 | 0.00 | 0.00 | 0.00 | 0.00 | 2.15 | 0.00 | 0.00 | 0.00 | **2.15** |
| SR_FLIP_RETEST | filtered | 93 | 60.70 | 0.00 | 0.00 | 1.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.98** |
| SR_FLIP_RETEST | kept | 116 | 69.22 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 23 | 51.17 | 0.00 | 0.00 | 6.26 | 0.00 | 9.39 | 0.00 | 0.00 | 0.00 | **15.65** |
| TREND_PULLBACK_EMA | kept | 96 | 76.79 | 0.00 | 0.00 | 0.00 | 0.00 | 0.43 | 0.00 | 0.00 | 0.00 | **0.43** |
| VOLUME_SURGE_BREAKOUT | filtered | 78 | 59.24 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.22 | **2.22** |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 66.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **18768 held of 26918 seen** across 19 strategies; 418 cells past the sample floor; **124 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 10745 | 100/10645/0 | 39% | -0.26 | NY/DISTRIBUTION/NORMAL/BTC_RISING/MIDCAP (+1.16R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 2371 | 6/2365/0 | 57% | +0.04 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+1.23R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL (-1.05R) |
| DIVERGENCE_CONTINUATION | 852 | 2/850/0 | 63% | +0.23 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| SHADOW_FUNDING_FADE | 608 | 0/0/608 | 30% | -0.51 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.22R) | ASIA/MARKUP/NORMAL/BTC_NEUTRAL (-1.04R) |
| QUIET_COMPRESSION_BREAK | 600 | 36/564/0 | 61% | +0.12 | NY/QUIET/NORMAL/BTC_NEUTRAL (+0.90R) | LONDON/QUIET/NORMAL/BTC_FALLING (-0.60R) |
| SHADOW_RANGE_FADE | 582 | 0/0/582 | 30% | -0.25 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.54R) | NY/MARKUP/CASCADE/BTC_RISING (-1.15R) |
| LIQUIDITY_SWEEP_REVERSAL | 538 | 16/522/0 | 46% | -0.25 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.51R) |
| SHADOW_MEAN_REVERT | 509 | 0/0/509 | 37% | -0.24 | LONDON/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (-0.23R) | NY/MARKUP/CASCADE/BTC_RISING (-1.02R) |
| SR_FLIP_RETEST | 472 | 2/470/0 | 60% | -0.09 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.45R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.23R) |
| TREND_PULLBACK_EMA | 466 | 0/466/0 | 52% | -0.06 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL (-1.16R) |
| FAILED_AUCTION_RECLAIM | 420 | 18/402/0 | 24% | -0.44 | NY/MARKUP/NORMAL/BTC_NEUTRAL (-0.01R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| VOLUME_SURGE_BREAKOUT | 234 | 0/234/0 | 31% | -0.66 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (+0.09R) | NY/MARKUP/EXPANDED/BTC_NEUTRAL (-1.15R) |
| FUNDING_EXTREME_SIGNAL | 146 | 0/146/0 | 27% | -0.57 | — | — |
| MEAN_REVERT | 128 | 8/120/0 | 61% | +0.20 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL (+0.80R) | OVERLAP/RANGE/EXPANDED/BTC_FALLING (+0.80R) |
| RANGE_FADE | 34 | 0/34/0 | 24% | +0.27 | — | — |
| SHADOW_CASCADE_REVERSAL | 31 | 0/0/31 | 68% | +0.07 | — | — |
| BREAKDOWN_SHORT | 18 | 4/14/0 | 89% | +0.42 | — | — |
| MA_CROSS_TREND_SHIFT | 10 | 4/6/0 | 40% | -0.56 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 4 | 4/0/0 | 100% | +1.38 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.51R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.40R (n=16, NEGATIVE); `MOVER_TREND_PULLBACK @ OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR` -1.26R (n=15, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 27 | 41% / -0.44R | 27 | 52% / -0.12R | +0.32 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 16 | 38% / -0.46R | 16 | 44% / -0.21R | +0.25 | **ATR** |
| SR_FLIP_RETEST | 38 | 47% / -0.28R | 38 | 55% / -0.10R | +0.19 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 93 | 51% / -0.27R | 93 | 60% / -0.09R | +0.17 | **ATR** |
| MOVER_TREND_PULLBACK | 850 | 49% / -0.15R | 850 | 54% / -0.03R | +0.12 | **ATR** |
| FAILED_AUCTION_RECLAIM | 39 | 38% / -0.14R | 39 | 41% / -0.06R | +0.08 | **ATR** |
| MEAN_REVERT | 16 | 50% / -0.06R | 16 | 50% / +0.02R | +0.08 | **ATR** |
| MOVER_AVWAP_SCALP | 97 | 67% / +0.22R | 97 | 71% / +0.16R | -0.06 | **FIXED** |
| DIVERGENCE_CONTINUATION | 62 | 58% / +0.14R | 62 | 66% / +0.08R | -0.06 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 80 | 52% / +0.03R | 80 | 52% / +0.02R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 4 | 50% / -0.15R | 4 | 50% / -0.09R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 8 | 12% / -0.81R | 8 | 12% / -0.23R | — | **MEASURING** |
| RANGE_FADE | 4 | 25% / +0.54R | 4 | 25% / +0.27R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 100% / +0.01R | 1 | 100% / +0.01R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 1 | 100% / +1.12R | 1 | 100% / +0.34R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 1406 | 25% | -0.23R | 173 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 97 | 72% | +0.19R | 46 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 6 | 0% | -0.28R | 6 | MEASURING |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 860 | 33% / -0.20R | +0.61 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 107 | 48% / +0.08R | +0.56 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 60 | 37% / -0.13R | +0.52 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 32 | 44% / +0.14R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 70 | 63% / +0.19R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 18 | 17% / -0.83R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 21 | 33% / +0.61R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 8 | 25% / -0.52R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 5 | 40% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 2 | 0% / -0.23R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 72 | 40% / -0.04R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 23 | 39% / -0.09R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 15 | 33% / -0.36R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 2 | 100% / +1.00R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 1 | 100% / +0.49R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **6** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 513/8932 disagreed (5.7%) (streak 223/6) (sustained 223 cycles)
- **ALERT** `sar_ledger_candles` — 76/103 unfetchable (74%); top cause: gap or duplicate bar in the 15m window; symbols: 1000PEPEUSDT, AAVEUSDT, ADAUSDT, AVAXUSDT, BANKUSDT +25 more (streak 223/6) (sustained 223 cycles)
- **ALERT** `edge_reconciliation` — MOVER_TREND_PULLBACK realized−counterfactual=+0.41R (bound 0.3) (streak 116/6) (sustained 116 cycles)
- **ALERT** `mean_revert_emission` — 474 detections since last emission (emitted_total=5) — and only 120 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 40/6) (sustained 40 cycles)
- **ALERT** `range_fade_emission` — 5034 detections since last emission (emitted_total=0) — and only 34 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 178/6) (sustained 178 cycles)
- **ALERT** `tuned_variants` — 377 non-stamps — atr_arm_uncomputable=377 (seen=5181 stamped=626 skipped=4178) (streak 223/6) (sustained 223 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 29750497 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 14 arms current, none stalled; covering 2061/2061 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 298h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 30 arms current, none stalled; covering 1063/1063 signals (100%) | 0 |
| auto_dispatch | ok | 44 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=45. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 93/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 47208.20 | 0 |
| candle_coverage | ok | 78/78 symbols with ≥20 15m candles, 78/78 updated within 45m [fresh=78; 74 Tier-1 futures + 4 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 606 dup bars, 0 undedupable; ws 0 out-of-order, 143 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +28 / upstream +26 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1573/1592 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 1 promoted today, nothing refused | 0 |
| dark_resolution | violating | 1 of 112 open dark rows are not being advanced (worst: AKEUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 25/120) | 25 |
| dark_sar_arms | ok | no open arms; covering 1562/1581 signals (99%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 5907898 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 74 rows | 0 |
| edge_reconciliation | violating | MOVER_TREND_PULLBACK realized−counterfactual=+0.41R (bound 0.3) (streak 116/6) | 116 |
| emission_controller | ok | last cycle 667s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=352, MOVER_AVWAP_SCALP=376, MOVER_TREND_PULLBACK=4250, RANGE_FADE=596, TREND_PULLBACK_EMA=426), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=59, profile_reject=11. Held back in this window: session_quality=112, profile_reject=18. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 5/6) | 5 |
| firestore_read_budget | ok | 1,312 reads/day of 50,000 [engine 1,312, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | violating | upstream +198 but output +0 (streak 1/6) | 1 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 59177 frozen value(s) avoided; 161089 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | violating | 474 detections since last emission (emitted_total=5) — and only 120 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 40/6) | 40 |
| mean_revert_path | violating | upstream +198 but output +0 (streak 1/72) | 1 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 4 held, 4 with scan counts, 4 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 0 locked / 0 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2518 rows held, 4514255 evicted (sampled: execution:trigger_not_confirmed 345/1569916, execution:overextended 344/1366631, setup_compat:regime_STRONG_TREND 343/809573) | 0 |
| price_action_lane | ok | 425649 evaluated, 560 emitted; layer1 560 stamped / 0 blind; cooldown=61964, delta_opposed=42678, no_footprint=169165, no_opposing_target=608, no_sweep=109745, rr_below_floor=40929 | 0 |
| promoted_pair_integrity | ok | 4/4 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 5034 detections since last emission (emitted_total=0) — and only 34 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 178/6) | 178 |
| range_fade_path | violating | upstream +198 but output +0 (streak 1/72) | 1 |
| sar_alignment_crosscheck | violating | 513/8932 disagreed (5.7%) (streak 223/6) | 223 |
| sar_exit_shadow | ok | output +2 / upstream +198 | 0 |
| sar_hold_arm | ok | 1750 held arms settled, 251 unscored, 27 still walking (27 awaiting the second arm) | 0 |
| sar_ledger_candles | violating | 76/103 unfetchable (74%); top cause: gap or duplicate bar in the 15m window; symbols: 1000PEPEUSDT, AAVEUSDT, ADAUSDT, AVAXUSDT, BANKUSDT +25 more (streak 223/6) | 223 |
| sar_live_arms | ok | 28 arms current, none stalled; covering 1063/1063 signals (100%) | 0 |
| sar_refresh_budget | ok | 6 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 503 records await one (27 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 3.56s, worst 148.34s over 5366 lifetime cycles; lifetime 64 over 60s, 4 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 1.96s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 158573 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 0m ago | 0 |
| snapshot_writer | ok | last cycle 25s ago (1.48s to run, worst 165.71s), 1008 overrun(s) of 4331 cycles, TTL 900s; slowest desk=7.07s, signals=3.12s, data_intake=0.7s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=2, gate reads=0, withheld=2) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +13 / upstream +198 | 0 |
| structural_snap | ok | 6000/6000 measured, 42 blind, 0 levels moved (refusals: redetect_cooldown=672) | 0 |
| structural_veto_lane | ok | 1181 stamped; 0 with no readable level book, 32 with clear air ahead, 874 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +198 / upstream +26 | 0 |
| tuned_variants | violating | 377 non-stamps — atr_arm_uncomputable=377 (seen=5181 stamped=626 skipped=4178) (streak 223/6) | 223 |
| unlock_shorts | ok | 13 open, 45 scheduled, calendar 9.0h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2124223`
- `Path funnel` emissions: `56`
- `Regime distribution` emissions: `56`
- `QUIET_SCALP_BLOCK` events: `120`
- `confidence_gate` events: `8768`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **4**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 2 | 2747 | 2747 | 2795 | 0 |
| futures_aggtrade | 1 | 30205 | 30205 | 30205 | 0 |
| futures_liq | 1 | 3873 | 3873 | 3873 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=330233] state[populated=330233] buckets[many=330233] sources[none] quality[none]
- funding_rate: presence[absent=45995, present=284238] state[empty=45995, populated=284238] buckets[few=284238, none=45995] sources[none] quality[none]
- liquidation_clusters: presence[absent=174041, present=156192] state[empty=174041, populated=156192] buckets[few=123284, none=174041, some=32908] sources[none] quality[none]
- oi_snapshot: presence[absent=45360, present=284873] state[empty=45360, populated=284873] buckets[many=284184, none=45360, some=689] sources[none] quality[none]
- order_book: presence[absent=109808, present=220425] state[populated=220425, unavailable=109808] buckets[few=220425, none=109808] sources[book_ticker=220425, unavailable=109808] quality[none=109808, top_of_book_only=220425]
- orderblocks: presence[absent=330233] state[empty=330233] buckets[none=330233] sources[measured_dark=330233] quality[none]
- recent_ticks: presence[present=330233] state[populated=330233] buckets[many=330233] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.789741039276123` sec
- Median create→first breach: `3955.3998970985413` sec
- Median create→terminal: `3959.200383901596` sec
- Median first breach→terminal: `9.894371032714844e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.8719169007895664 | 3.0 | 0.6239723002631888 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 2.067259838917884 | 2.4973948465327767 | 0.8277665190940613 | 0 | 7 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 1.2898923954378112 | 2.12638427464009 | 0.6990354800690058 | 0 | 2 |
| MEAN_REVERT | 3 | 3 | 1.4481386849510032 | 1.9389372230667203 | 0.7468723936613866 | 0 | 3 |
| MOVER_AVWAP_SCALP | 3 | 3 | 2.618647986624574 | 2.7940074600246008 | 0.9126615824386671 | 0 | 3 |
| MOVER_TREND_PULLBACK | 33 | 33 | 4.195977661874005 | 3.0 | 1.4794759454134052 | 27 | 6 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 1.0374202859473551 | 1.0374202863804325 | 0.9999999995825439 | 0 | 0 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 1.3237350091363285 | 1.5635671822326067 | 0.8721399916049538 | 0 | 5 |
| SR_FLIP_RETEST | 1 | 1 | 1.8450654093283492 | 1.9770555757595787 | 0.9332390206681371 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 8.466836352747432 | 8.466836352747432 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 7 | 3.4525178743609857 | 3.860236648209827 | 2 | 0 | 0 | 1 | 0 | 4 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 3.8318536830110217 | 3.5160846174366096 | 1 | 0 | 0 | 1 | 1 | 0 |
| MEAN_REVERT | 3 | 1.804392121349327 | 1.8294731718360835 | 2 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 2.681353625340254 | 3.637496863038916 | 3 | 2 | 1 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 33 | 4.826713799080872 | 3.962009999999997 | 6 | 4 | 3 | 27 | 3 | 0 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1.5154847791659305 | 1.5154847791659305 | 0 | 0 | 0 | 0 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 6 | 4.164704492640272 | 2.0378864662971754 | 0 | 0 | 0 | 5 | 0 | 1 |
| SR_FLIP_RETEST | 1 | 2.11713585725512 | 2.767598113992511 | 1 | 0 | 0 | 0 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 8.4668 | 3947.2692699432373 | 3948.3324699401855 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 14.3 | 57.1 | 14.3 | 0.0 | -0.413 | 3391.750930070877 | 3391.7510199546814 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 100.0 | 0.0 | 100.0 | 0.0 | 3.5161 | 2456.643493413925 | 2457.4089020490646 |
| MEAN_REVERT | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.2218 | 4806.504706859589 | 4806.504729986191 |
| MOVER_AVWAP_SCALP | 3 | 3 | 66.7 | 33.3 | 66.7 | 0.0 | 1.7914 | 19911.906526088715 | 19911.9065990448 |
| MOVER_TREND_PULLBACK | 33 | 33 | 42.4 | 27.3 | 42.4 | 0.0 | 1.4404 | 3824.848410844803 | 3824.8484919071198 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 1.5155 | 3948.472491979599 | 3948.918739080429 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 33.3 | 50.0 | 33.3 | 0.0 | 0.4484 | 27098.227088451385 | 27098.731857419014 |
| SR_FLIP_RETEST | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.8451 | 12353.758666992188 | 12353.758729934692 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 837 | 9 | 407 | 0.0 | 100.0 | 12353.758666992188 | 12353.758729934692 | 430 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1281 | 26 | 1000 | 0.0 | 0.0 | None | None | 281 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-137`
- Gating Δ: `3625`
- No-generation Δ: `239524`
- Fast failures Δ: `-2`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.3907, "current_avg_pnl": -0.413, "current_win_rate": 14.3, "previous_avg_pnl": -0.8037, "previous_win_rate": 0.0, "win_rate_delta": 14.3}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 3.3678, "current_avg_pnl": 3.5161, "current_win_rate": 100.0, "previous_avg_pnl": 0.1483, "previous_win_rate": 33.3, "win_rate_delta": 66.7}, "MEAN_REVERT": {"avg_pnl_delta": -0.495, "current_avg_pnl": -1.2218, "current_win_rate": 0.0, "previous_avg_pnl": -0.7268, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 1.7914, "current_avg_pnl": 1.7914, "current_win_rate": 66.7, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 66.7}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 1.5278, "current_avg_pnl": 1.4404, "current_win_rate": 42.4, "previous_avg_pnl": -0.0874, "previous_win_rate": 19.0, "win_rate_delta": 23.4}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.2114, "current_avg_pnl": 0.4484, "current_win_rate": 33.3, "previous_avg_pnl": 0.237, "previous_win_rate": 33.3, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 3, "geometry_changed_delta": 0, "geometry_preserved_delta": 79, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 12353.76, "median_terminal_delta_sec": 12353.76, "sl_rate_delta": 100.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 0, "geometry_changed_delta": 0, "geometry_preserved_delta": -33, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **MOVER_AVWAP_SCALP**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
