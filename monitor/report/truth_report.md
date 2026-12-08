# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP
- Top promising signals/paths: MOVER_TREND_PULLBACK
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `6` sec (warning=False)
- Latest performance record age: `559` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 121 | 121 | 69 | 4 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5828 | 5828 | 4921 | 11 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 50783 | 50761 | 48 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 48980 | 48981 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 48744 | 47466 | 1509 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 49002 | 48611 | 433 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 48863 | 48690 | 195 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 40964 | 40973 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 49047 | 49072 | 12 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 49092 | 47913 | 1611 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 54504 | 59252 | 412 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 50809 | 46051 | 8409 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 48685 | 48686 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 48987 | 48999 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 48725 | 48715 | 27 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 49528 | 48549 | 1359 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 48528 | 48632 | 71 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 40524 | 38732 | 2021 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 40757 | 40514 | 308 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 50745 | 50733 | 47 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 40974 | 40992 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1461 | 1461 | 1158 | 18 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 579 | 579 | 175 | 3 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 8320 | 8320 | 7658 | 41 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 18 | 18 | 4 | 4 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 3689 | 3689 | 2895 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 977 | 977 | 205 | 40 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 20762 | 20762 | 10336 | 317 | active-healthy (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 1 | 1 | 1 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 156 | 156 | 78 | 21 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3231 | 3231 | 2624 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 286 | 286 | 162 | 5 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1319 | 1319 | 1026 | 21 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 154 | 154 | 98 | 5 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=50761): breakout_not_found=26928, basic_filters_failed=15066, move_not_fresh=5644, breakout_stale=2308, retest_proximity_failed=665, volume_spike_missing=137, missing_fvg_or_orderblock=12, move_exhausted=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=48981): cls_disabled_merged_into_lsr=48981
- **EVAL::DIVERGENCE_CONTINUATION** (total=47466): cvd_divergence_failed=17679, basic_filters_failed=13238, h1_trend_not_aligned=12778, ema_alignment_reject=2682, retest_proximity_failed=891, missing_fvg_or_orderblock=198
- **EVAL::FAILED_AUCTION_RECLAIM** (total=48611): auction_not_detected=29780, basic_filters_failed=12813, regime_blocked=2657, reclaim_hold_failed=1912, tail_too_small=1442, rsi_reject=7
- **EVAL::FUNDING_EXTREME** (total=48690): funding_not_extreme=33034, basic_filters_failed=13015, ema_alignment_reject=1216, rsi_reject=629, missing_funding_rate=554, cvd_divergence_failed=116, momentum_reject=108, missing_fvg_or_orderblock=18
- **EVAL::LIQUIDATION_REVERSAL** (total=40973): cascade_threshold_not_met=27366, basic_filters_failed=13038, cvd_divergence_failed=288, rsi_reject=263, missing_fvg_or_orderblock=9, volume_spike_missing=9
- **EVAL::MA_CROSS_TREND_SHIFT** (total=49072): no_ma_cross=35120, basic_filters_failed=13259, ma_cross_cooldown=442, ma_cross_htf_misaligned=251
- **EVAL::MEAN_REVERT** (total=47913): no_extension=39037, basic_filters_failed=8876
- **EVAL::MOVER_AVWAP_SCALP** (total=59252): no_avwap_tag=22482, basic_filters_failed=15243, no_mover_leg=13160, avwap_slope_against=5393, avwap_reclaim_no_volume=1797, no_avwap_reclaim=1160, anchor_too_recent=17
- **EVAL::MOVER_TREND_PULLBACK** (total=46051): mover_run_too_small=18890, basic_filters_failed=15173, no_reclaim=10398, no_pullback_tag=1590
- **EVAL::OPENING_RANGE_BREAKOUT** (total=48686): feature_disabled=48686
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=48999): regime_blocked=28722, breakout_not_found=12727, basic_filters_failed=5378, adx_reject=2090, ema_alignment_reject=82
- **EVAL::QUIET_COMPRESSION_BREAK** (total=48715): regime_blocked=22833, compression_not_detected=16332, basic_filters_failed=7426, breakout_not_detected=1963, volume_confirmation_failed=153, rsi_reject=7, missing_fvg_or_orderblock=1
- **EVAL::RANGE_FADE** (total=48549): no_range_edge=39670, basic_filters_failed=8879
- **EVAL::SR_FLIP_RETEST** (total=48632): flip_close_not_confirmed=29828, basic_filters_failed=12793, regime_blocked=2634, retest_out_of_zone=1174, h1_break_not_confirmed=939, long_break_volume_thin=839, reclaim_hold_failed=307, ema_alignment_reject=49, wick_quality_failed=39, long_acceptance_not_held=23, whipsaw_flip=6, missing_fvg_or_orderblock=1
- **EVAL::STANDARD** (total=38732): momentum_reject=11154, adx_reject=11113, basic_filters_failed=6210, sweeps_not_detected=3534, ema_alignment_reject=3381, macd_reject=2550, htf_poi_unanchored=747, rsi_reject=32, invalid_sl_geometry=10, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=40514): h1_trend_not_aligned=15610, ema_alignment_reject=6685, basic_filters_failed=6652, ema_not_tested_prev=3013, h1_pullback_not_confirmed=2868, no_ema_reclaim_close=2437, body_conviction_fail=1216, rsi_reject=872, prev_already_below_emas=299, prev_already_above_emas=257, no_prev_high_break=231, no_prev_low_break=222, momentum_flat=70, missing_fvg_or_orderblock=47, momentum_reject=21, ema21_not_tagged=14
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=50733): breakout_not_found=28097, basic_filters_failed=15065, move_not_fresh=3835, breakout_stale=2427, retest_proximity_failed=1050, volume_spike_missing=240, missing_fvg_or_orderblock=18, move_exhausted=1
- **EVAL::WHALE_MOMENTUM** (total=40992): momentum_reject=34573, recent_ticks_insufficient=3538, basic_filters_failed=2881

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=25): execution:overextended=25
- **DIVERGENCE_CONTINUATION** (total=258): setup_compat:regime_VOLATILE_UNSUITABLE=235, setup_compat:regime_BREAKOUT_EXPANSION=12, execution:overextended=11
- **FAILED_AUCTION_RECLAIM** (total=437): setup_compat:regime_STRONG_TREND=289, execution:overextended=148
- **FUNDING_EXTREME_SIGNAL** (total=469): execution:trigger_not_confirmed=469
- **LIQUIDITY_SWEEP_REVERSAL** (total=2408): execution:overextended=946, execution:trigger_not_confirmed=758, setup_compat:regime_STRONG_TREND=704
- **MA_CROSS_TREND_SHIFT** (total=12): setup_compat:regime_DIRTY_RANGE=4, execution:trigger_not_confirmed=3, execution:overextended=2, setup_compat:regime_CLEAN_RANGE=2, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=2704): setup_compat:regime_WEAK_TREND=1201, setup_compat:regime_STRONG_TREND=1119, execution:overextended=384
- **MOVER_AVWAP_SCALP** (total=674): execution:overextended=335, execution:trigger_not_confirmed=212, entry_quality=127
- **MOVER_TREND_PULLBACK** (total=10954): execution:trigger_not_confirmed=5595, execution:overextended=3755, entry_quality=1604
- **RANGE_FADE** (total=2069): setup_compat:regime_STRONG_TREND=870, setup_compat:regime_WEAK_TREND=869, setup_compat:regime_VOLATILE_UNSUITABLE=172, execution:overextended=114, context_edge=37, setup_compat:regime_BREAKOUT_EXPANSION=7
- **TREND_PULLBACK_EMA** (total=1188): setup_compat:regime_CLEAN_RANGE=752, setup_compat:regime_DIRTY_RANGE=337, entry_quality=55, setup_compat:regime_VOLATILE_UNSUITABLE=44
- **VOLUME_SURGE_BREAKOUT** (total=1): execution:overextended=1

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 124545 | 44.2% |
| TRENDING_DOWN | 54695 | 19.4% |
| TRENDING_UP | 52529 | 18.6% |
| QUIET | 34133 | 12.1% |
| VOLATILE | 15885 | 5.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **84**
- Average confidence gap to threshold: **10.30** (samples=84) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ARBUSDT=13, ADAUSDT=10, ASTERUSDT=7, HYPEUSDT=6, ZECUSDT=5, XMRUSDT=5, DOGEUSDT=5, TAOUSDT=4, XRPUSDT=4, PUMPUSDT=4

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 25 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 23 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 158 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 9 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 73 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 53 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 52 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 64 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 3 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 96 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 19 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 128 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 3 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 5 |
| MEAN_REVERT | filtered | min_confidence | 51 |
| MEAN_REVERT | kept | min_confidence_pass | 3 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 251 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 6 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 131 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1481 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 19 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 3665 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 22 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 12 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 41 |
| SR_FLIP_RETEST | filtered | min_confidence | 28 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 1 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 35 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 46 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 8 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 93 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 6 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 23 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 25 | 52.36 | 63.56 | 11.20 | 17.53 | 17.44 | 20.00 | 3.40 | 18.88 |
| BREAKDOWN_SHORT | kept | 23 | 70.73 | 65.00 | -5.73 | 18.95 | 15.60 | 20.00 | 4.09 | 2.78 |
| DIVERGENCE_CONTINUATION | filtered | 167 | 56.15 | 64.08 | 7.93 | 21.44 | 19.72 | 17.68 | 0.85 | 12.13 |
| DIVERGENCE_CONTINUATION | kept | 73 | 69.92 | 65.00 | -4.92 | 20.94 | 19.78 | 17.68 | 2.36 | 3.37 |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 50.60 | 64.43 | 13.83 | 20.58 | 18.29 | 20.00 | 2.15 | 10.70 |
| FAILED_AUCTION_RECLAIM | kept | 52 | 69.67 | 65.00 | -4.67 | 20.70 | 19.49 | 20.00 | 3.78 | 3.61 |
| FUNDING_EXTREME_SIGNAL | filtered | 64 | 50.82 | 62.75 | 11.93 | 19.78 | 13.63 | 16.66 | 4.59 | 11.00 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 65.90 | 65.00 | -0.90 | 19.47 | 15.10 | 17.60 | 2.00 | 5.60 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 115 | 55.35 | 64.86 | 9.51 | 20.46 | 18.71 | 18.57 | 1.96 | 13.73 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 68.69 | 65.00 | -3.69 | 20.27 | 18.68 | 17.66 | 2.55 | 1.24 |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 56.27 | 61.00 | 4.73 | 20.37 | 19.43 | 15.80 | 0.00 | 17.00 |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.46 | 65.00 | -3.46 | 21.42 | 18.86 | 15.80 | 0.00 | 4.92 |
| MEAN_REVERT | filtered | 51 | 49.98 | 65.00 | 15.02 | 18.81 | 16.72 | 14.43 | 0.00 | 17.46 |
| MEAN_REVERT | kept | 3 | 63.70 | 65.00 | 1.30 | 21.00 | 14.00 | 17.40 | 0.00 | 20.00 |
| MOVER_AVWAP_SCALP | filtered | 262 | 57.97 | 63.58 | 5.61 | 19.31 | 14.67 | 15.80 | 4.37 | 17.46 |
| MOVER_AVWAP_SCALP | kept | 131 | 76.87 | 65.00 | -11.87 | 19.71 | 16.34 | 15.80 | 4.58 | 3.67 |
| MOVER_TREND_PULLBACK | filtered | 1500 | 57.36 | 64.45 | 7.09 | 19.87 | 18.73 | 15.80 | 4.04 | 15.86 |
| MOVER_TREND_PULLBACK | kept | 3665 | 76.17 | 65.00 | -11.17 | 20.38 | 18.40 | 15.80 | 4.30 | 2.08 |
| QUIET_COMPRESSION_BREAK | filtered | 34 | 55.48 | 64.29 | 8.81 | 20.57 | 19.45 | 20.00 | 0.00 | 12.81 |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.19 | 65.00 | -9.19 | 22.39 | 19.17 | 20.00 | 0.00 | 0.12 |
| SR_FLIP_RETEST | filtered | 29 | 48.63 | 63.48 | 14.85 | 19.84 | 20.00 | 16.97 | 1.83 | 20.72 |
| SR_FLIP_RETEST | kept | 35 | 73.33 | 65.00 | -8.33 | 20.50 | 20.00 | 15.30 | 1.90 | 1.38 |
| TREND_PULLBACK_EMA | filtered | 54 | 51.97 | 65.00 | 13.03 | 20.26 | 19.93 | 18.67 | 5.15 | 21.44 |
| TREND_PULLBACK_EMA | kept | 93 | 78.68 | 65.00 | -13.68 | 21.40 | 19.52 | 17.45 | 4.96 | 1.61 |
| VOLUME_SURGE_BREAKOUT | filtered | 6 | 51.00 | 65.00 | 14.00 | 20.53 | 17.90 | 20.00 | 3.50 | 6.30 |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 77.81 | 65.00 | -12.81 | 18.81 | 19.00 | 20.00 | 5.09 | 4.38 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 25 | 52.36 | 17.72 | 15.76 | 12.00 | 14.00 | 5.00 | 3.38 | 3.40 |
| BREAKDOWN_SHORT | kept | 23 | 70.73 | 17.26 | 14.52 | 12.00 | 11.39 | 5.78 | 8.47 | 4.09 |
| DIVERGENCE_CONTINUATION | filtered | 167 | 56.15 | 22.08 | 13.63 | 4.90 | 12.60 | 5.82 | 8.39 | 0.85 |
| DIVERGENCE_CONTINUATION | kept | 73 | 69.92 | 23.79 | 15.95 | 5.10 | 13.08 | 5.12 | 8.02 | 2.36 |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 50.60 | 20.28 | 17.25 | 4.58 | 13.13 | 5.96 | 6.43 | 2.15 |
| FAILED_AUCTION_RECLAIM | kept | 52 | 69.67 | 23.46 | 15.08 | 5.88 | 13.13 | 5.97 | 5.99 | 3.78 |
| FUNDING_EXTREME_SIGNAL | filtered | 64 | 50.82 | 23.88 | 12.84 | 6.94 | 11.66 | 6.34 | 4.49 | 4.59 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 65.90 | 25.00 | 15.33 | 6.00 | 12.67 | 6.17 | 4.33 | 2.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 115 | 55.35 | 23.16 | 14.80 | 4.85 | 11.99 | 5.52 | 6.81 | 1.96 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 68.69 | 24.19 | 14.52 | 4.92 | 12.10 | 5.44 | 6.32 | 2.55 |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 56.27 | 22.33 | 14.00 | 5.00 | 16.00 | 6.17 | 9.77 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.46 | 21.80 | 14.00 | 7.20 | 14.60 | 5.90 | 9.86 | 0.00 |
| MEAN_REVERT | filtered | 51 | 49.98 | 15.55 | 14.31 | 11.88 | 13.00 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 3 | 63.70 | 25.00 | 18.00 | 15.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 262 | 57.97 | 19.31 | 18.07 | 12.41 | 13.46 | 6.98 | 6.23 | 4.37 |
| MOVER_AVWAP_SCALP | kept | 131 | 76.87 | 19.98 | 18.08 | 11.15 | 14.37 | 6.45 | 7.53 | 4.58 |
| MOVER_TREND_PULLBACK | filtered | 1500 | 57.36 | 18.31 | 18.00 | 7.67 | 12.63 | 5.77 | 8.99 | 4.04 |
| MOVER_TREND_PULLBACK | kept | 3665 | 76.17 | 19.29 | 18.04 | 7.87 | 13.49 | 6.48 | 9.06 | 4.30 |
| QUIET_COMPRESSION_BREAK | filtered | 34 | 55.48 | 18.18 | 16.59 | 12.00 | 14.09 | 5.59 | 5.36 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.19 | 18.76 | 15.85 | 10.46 | 14.22 | 7.39 | 8.80 | 0.00 |
| SR_FLIP_RETEST | filtered | 29 | 48.63 | 21.41 | 17.66 | 4.55 | 12.34 | 5.12 | 6.44 | 1.83 |
| SR_FLIP_RETEST | kept | 35 | 73.33 | 20.89 | 18.00 | 4.11 | 14.57 | 5.71 | 9.70 | 1.90 |
| TREND_PULLBACK_EMA | filtered | 54 | 51.97 | 16.48 | 18.00 | 7.72 | 14.61 | 6.46 | 8.32 | 5.15 |
| TREND_PULLBACK_EMA | kept | 93 | 78.68 | 18.77 | 18.00 | 7.77 | 14.16 | 7.65 | 9.11 | 4.96 |
| VOLUME_SURGE_BREAKOUT | filtered | 6 | 51.00 | 17.00 | 18.00 | 12.00 | 12.50 | 5.00 | 4.30 | 3.50 |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 77.81 | 21.17 | 16.43 | 12.26 | 13.57 | 5.09 | 8.58 | 5.09 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 25 | 52.36 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.92 | **1.92** |
| BREAKDOWN_SHORT | kept | 23 | 70.73 | 0.00 | 0.00 | 0.21 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.21** |
| DIVERGENCE_CONTINUATION | filtered | 167 | 56.15 | 0.00 | 0.00 | 3.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.53** |
| DIVERGENCE_CONTINUATION | kept | 73 | 69.92 | 0.00 | 0.00 | 1.42 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.42** |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 50.60 | 0.00 | 0.00 | 3.32 | 0.00 | 0.00 | 0.38 | 0.00 | 0.00 | **3.70** |
| FAILED_AUCTION_RECLAIM | kept | 52 | 69.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 64 | 50.82 | 0.00 | 0.00 | 3.37 | 0.00 | 0.00 | 0.09 | 0.00 | 0.00 | **3.46** |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 65.90 | 0.00 | 0.00 | 5.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **5.60** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 115 | 55.35 | 0.00 | 0.00 | 3.70 | 0.00 | 1.92 | 0.00 | 0.00 | 0.00 | **5.62** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 68.69 | 0.00 | 0.00 | 0.59 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.59** |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 56.27 | 0.00 | 0.00 | 2.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.67** |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 51 | 49.98 | 0.00 | 0.00 | 0.82 | 0.00 | 0.94 | 0.00 | 0.00 | 0.00 | **1.76** |
| MEAN_REVERT | kept | 3 | 63.70 | 0.00 | 0.00 | 8.00 | 0.00 | 12.00 | 0.00 | 0.00 | 0.00 | **20.00** |
| MOVER_AVWAP_SCALP | filtered | 262 | 57.97 | 0.29 | 0.00 | 2.78 | 0.00 | 3.46 | 0.00 | 0.00 | 0.19 | **6.72** |
| MOVER_AVWAP_SCALP | kept | 131 | 76.87 | 0.00 | 0.00 | 0.20 | 0.00 | 0.88 | 0.05 | 0.00 | 0.74 | **1.87** |
| MOVER_TREND_PULLBACK | filtered | 1500 | 57.36 | 0.00 | 0.00 | 2.87 | 0.00 | 0.60 | 0.00 | 0.00 | 0.00 | **3.47** |
| MOVER_TREND_PULLBACK | kept | 3665 | 76.17 | 0.00 | 0.00 | 1.06 | 0.00 | 0.30 | 0.00 | 0.00 | 0.00 | **1.36** |
| QUIET_COMPRESSION_BREAK | filtered | 34 | 55.48 | 0.00 | 0.00 | 0.85 | 0.00 | 0.76 | 1.12 | 0.00 | 2.22 | **4.95** |
| QUIET_COMPRESSION_BREAK | kept | 41 | 74.19 | 0.00 | 0.00 | 0.70 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | **0.80** |
| SR_FLIP_RETEST | filtered | 29 | 48.63 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 35 | 73.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 54 | 51.97 | 0.00 | 0.00 | 5.99 | 0.00 | 4.98 | 0.00 | 0.00 | 0.00 | **10.97** |
| TREND_PULLBACK_EMA | kept | 93 | 78.68 | 0.00 | 0.00 | 1.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.10** |
| VOLUME_SURGE_BREAKOUT | filtered | 6 | 51.00 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 77.81 | 0.00 | 0.00 | 0.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.70** |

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
- Outcomes recorded: **223122 held of 1195496 seen** across 21 strategies; 5041 cells past the sample floor; **2815 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51391 | 614/50777/0 | 46% | -0.11 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28572 | 219/28353/0 | 45% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18650 | 314/18336/0 | 46% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17285 | 338/16947/0 | 39% | -0.26 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16467 | 97/16370/0 | 40% | -0.28 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15370 | 198/15172/0 | 41% | -0.33 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10470 | 590/9880/0 | 47% | -0.08 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8854 | 0/0/8854 | 42% | -0.12 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.96R) | OVERLAP/QUIET/NORMAL/BTC_RISING (-0.97R) |
| SR_FLIP_RETEST | 8698 | 41/8657/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8499 | 0/0/8499 | 35% | -0.15 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.44R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8316 | 0/0/8316 | 35% | -0.39 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.03R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL (-0.95R) |
| MEAN_REVERT | 6511 | 92/6419/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5656 | 10/5646/0 | 33% | -0.40 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.09R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5248 | 0/5248/0 | 35% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4748 | 6/4742/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3850 | 6/3844/0 | 49% | +0.14 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2104 | 0/0/2104 | 50% | -0.12 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1295 | 130/1165/0 | 35% | -0.29 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 608 | 0/608/0 | 33% | -0.33 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 328 | 52/276/0 | 44% | -0.18 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 202 | 16/186/0 | 65% | +0.33 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 607 | 29% / -0.50R | 607 | 52% / -0.08R | +0.42 | **ATR** |
| LIQUIDATION_REVERSAL | 43 | 23% / -0.66R | 43 | 44% / -0.37R | +0.30 | **ATR** |
| TREND_PULLBACK_EMA | 1809 | 40% / -0.34R | 1809 | 52% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2606 | 46% / -0.31R | 2606 | 58% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| SR_FLIP_RETEST | 1044 | 48% / -0.26R | 1044 | 53% / -0.12R | +0.14 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 314 | 37% / -0.16R | 314 | 48% / -0.02R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 107 | 48% / -0.12R | 107 | 53% / +0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 537 | 47% / -0.28R | 537 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3424 | 47% / -0.13R | 3424 | 53% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 115 | 43% / -0.11R | 115 | 49% / -0.01R | +0.09 | **ATR** |
| MOVER_TREND_PULLBACK | 9994 | 50% / -0.09R | 9994 | 55% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2070 | 42% / -0.21R | 2070 | 43% / -0.13R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2640 | 48% / -0.12R | 2640 | 53% / -0.05R | +0.07 | **ATR** |
| RANGE_FADE | 228 | 43% / +0.01R | 228 | 50% / +0.07R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1918 | 49% / -0.07R | 1918 | 50% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 618 | 46% / -0.17R | 618 | 45% / -0.17R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13055 | 28% | -0.20R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3424 | 51% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 198 | 47% | -0.03R | 87 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2292 | 34% / -0.14R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3014 | 40% / -0.11R | +0.90 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4094 | 37% / -0.14R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12120 | 38% / -0.03R | +0.50 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3032 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 193 | 34% / -0.27R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1856 | 37% / -0.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1758 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 472 | 34% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 747 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 502 | 48% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 187 | 44% / +0.10R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 166 | 45% / +0.02R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 877 | 35% / -0.27R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 159 | 33% / +0.20R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 57 | 37% / -0.55R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 58 | 52% / +0.28R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `dark_resolution` — 2 of 126 open dark rows are not being advanced (worst: 币安人生USDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 126/120) (sustained 126 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.67R (bound 0.3) (streak 218/6) (sustained 218 cycles)
- **ALERT** `range_fade_emission` — 638 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3844, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 32/6) (sustained 32 cycles)
- **ALERT** `tuned_variants` — 231 non-stamps — atr_arm_uncomputable=231 (seen=5661 stamped=854 skipped=4576) (streak 217/6) (sustained 217 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 43 fed / 0 quiet / 0 never delivered of 43 subscribed; 52003545 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 44 arms current, none stalled; covering 2126/2126 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 56m ago | 0 |
| atr_trail_live_arms | ok | 86 arms current, none stalled; covering 1130/1130 signals (100%) | 0 |
| auto_dispatch | ok | 89 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=89. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 201/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 47542.90 | 0 |
| candle_coverage | ok | 81/81 symbols with ≥20 15m candles, 81/81 updated within 45m [fresh=81; 73 Tier-1 futures + 8 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 437 dup bars, 0 undedupable; ws 0 out-of-order, 179 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +45 / upstream +14 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1453/1472 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 4 promoted today, nothing refused | 0 |
| dark_resolution | violating | 2 of 126 open dark rows are not being advanced (worst: 币安人生USDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 126/120) | 126 |
| dark_sar_arms | ok | no open arms; covering 1437/1456 signals (99%) | 0 |
| depth_feed | ok | 43/43 books fresh (stale 0, never 0, thin 0); 15474084 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.67R (bound 0.3) (streak 218/6) | 218 |
| emission_controller | ok | last cycle 1019s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=582, MOVER_AVWAP_SCALP=298, MOVER_TREND_PULLBACK=4275, RANGE_FADE=574, TREND_PULLBACK_EMA=271), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 7076 evaluated, 2251 suppressed, 1733 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,320 reads/day of 50,000 [engine 1,320, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 5160 sealed bars over 43 symbols; 2082 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +6 / upstream +286 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 92112 frozen value(s) avoided; 438864 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6419 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +21 / upstream +286 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 8 held, 8 with scan counts, 7 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 11 locked / 11 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2328 rows held, 4238114 evicted (sampled: execution:trigger_not_confirmed 297/1471485, execution:overextended 296/1290598, setup_compat:regime_STRONG_TREND 296/754795) | 0 |
| price_action_lane | ok | 341978 evaluated, 769 emitted; layer1 769 stamped / 0 blind; cooldown=49307, delta_opposed=32059, no_footprint=143678, no_opposing_target=74, no_sweep=86356, rr_below_floor=29735 | 0 |
| promoted_pair_integrity | ok | 8/8 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 638 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3844, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 32/6) | 32 |
| range_fade_path | ok | output +31 / upstream +286 | 0 |
| sar_alignment_crosscheck | ok | 524/17618 disagreed (3.0%) | 0 |
| sar_exit_shadow | ok | output +10 / upstream +286 | 0 |
| sar_hold_arm | ok | 1820 held arms settled, 180 unscored, 86 still walking (75 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 1/70 unfetchable (1%); top cause: located bar does not contain the stamp; symbols: SAPIENUSDT | 0 |
| sar_live_arms | ok | 86 arms current, none stalled; covering 1128/1128 signals (100%) | 0 |
| sar_refresh_budget | ok | 14 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 5 resolved, 64 still mid-window | 0 |
| scan_cycle | ok | last 156.39s, worst 252.81s over 4019 lifetime cycles; lifetime 338 over 60s, 98 over 120s (plus 1/1 during boot warm-up, not counted); recent 2/2 warn/kill breaches in 20/20 cycles; heartbeat age 0.36s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 132275 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 3m ago | 0 |
| snapshot_writer | ok | last cycle 139s ago (126.51s to run, worst 177.05s), 1264 overrun(s) of 4292 cycles, TTL 900s; slowest engine_state=29.47s, signals=15.63s, desk=15.29s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +61 / upstream +286 | 0 |
| structural_snap | ok | 6000/6000 measured, 39 blind, 0 levels moved (refusals: redetect_cooldown=1113) | 0 |
| structural_veto_lane | ok | 1850 stamped; 0 with no readable level book, 22 with clear air ahead, 1235 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +286 / upstream +14 | 0 |
| tuned_variants | violating | 231 non-stamps — atr_arm_uncomputable=231 (seen=5661 stamped=854 skipped=4576) (streak 217/6) | 217 |
| unlock_shorts | ok | 14 open, 44 scheduled, calendar 16.6h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1405422`
- `Path funnel` emissions: `33`
- `Regime distribution` emissions: `33`
- `QUIET_SCALP_BLOCK` events: `84`
- `confidence_gate` events: `6638`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **8**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 26589 | 26589 | 26589 | 0 |
| futures_aggtrade | 5 | 25215 | 31355 | 37906 | 0 |
| futures_depth | 1 | 28818 | 28818 | 28818 | 0 |
| futures_liq | 1 | 8986 | 8986 | 8986 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=203583] state[populated=203583] buckets[many=203583] sources[none] quality[none]
- funding_rate: presence[absent=21368, present=182215] state[empty=21368, populated=182215] buckets[few=182215, none=21368] sources[none] quality[none]
- liquidation_clusters: presence[absent=107572, present=96011] state[empty=107572, populated=96011] buckets[few=74027, none=107572, some=21984] sources[none] quality[none]
- oi_snapshot: presence[absent=21368, present=182215] state[empty=21368, populated=182215] buckets[few=278, many=180346, none=21368, some=1591] sources[none] quality[none]
- order_book: presence[absent=82324, present=121259] state[populated=121259, unavailable=82324] buckets[few=121259, none=82324] sources[book_ticker=121259, unavailable=82324] quality[none=82324, top_of_book_only=121259]
- orderblocks: presence[absent=203583] state[empty=203583] buckets[none=203583] sources[measured_dark=203583] quality[none]
- recent_ticks: presence[present=203583] state[populated=203583] buckets[many=203583] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `6.097091913223267` sec
- Median create→first breach: `3807.2179629802704` sec
- Median create→terminal: `3807.218047142029` sec
- Median first breach→terminal: `6.890296936035156e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.3}, "under_180s": {"count": 1, "pct": 1.3}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.3}}`
- ~3 minute terminal-close behavior: `{"count": 2, "pct": 2.7}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 2.3659114206938954 | 2.656722230877084 | 0.8854650392314429 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 1.8723349228649029 | 2.092508412005941 | 0.8968519827047257 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 10 | 10 | 1.2942591337461296 | 1.3911458545241007 | 0.8595143252028945 | 0 | 10 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 0.7606701641563564 | 1.326064357034066 | 0.8056540096018022 | 1 | 2 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 3.951803841215419 | 2.095494914991929 | 1.674472760251576 | 2 | 0 |
| MOVER_AVWAP_SCALP | 5 | 5 | 2.2886509382214903 | 2.8556101851851854 | 0.9972205535928781 | 2 | 2 |
| MOVER_TREND_PULLBACK | 40 | 40 | 3.994726507286224 | 3.0 | 1.3315755024287412 | 33 | 6 |
| QUIET_COMPRESSION_BREAK | 11 | 11 | 1.2498224311709292 | 1.4267469439883258 | 0.8695006115102486 | 0 | 9 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 5.613190196634665 | 3.548869847841528 | 0 | 0 | 0 | 2 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 2 | 2.907852158656115 | 2.808502253924712 | 0 | 0 | 0 | 2 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 10 | 1.799049809369881 | 1.9413898927984923 | 4 | 0 | 0 | 4 | 1 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 1.920798781519711 | 1.888214888071146 | 2 | 0 | 0 | 1 | 0 | 0 |
| MA_CROSS_TREND_SHIFT | 2 | 9.17994660456809 | 2.73466824910663 | 0 | 0 | 0 | 2 | 0 | 0 |
| MOVER_AVWAP_SCALP | 5 | 2.28866666666667 | 3.7622628333333297 | 3 | 2 | 1 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 40 | 6.13807661650562 | 3.9877723741007216 | 9 | 4 | 4 | 31 | 5 | 0 |
| QUIET_COMPRESSION_BREAK | 11 | 3.2986160370084887 | 1.874732801190546 | 0 | 0 | 0 | 9 | 1 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 100.0 | 0.0 | 100.0 | 0.0 | 3.5489 | 16487.763810038567 | 16488.533545017242 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.2179 | 2464.9917850494385 | 2465.0849529504776 |
| FAILED_AUCTION_RECLAIM | 10 | 10 | 30.0 | 60.0 | 30.0 | 0.0 | -0.3574 | 6502.612788915634 | 6504.283457875252 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.0089 | 4378.4117431640625 | 4379.130082130432 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.1253 | 7199.45209312439 | 7199.452114105225 |
| MOVER_AVWAP_SCALP | 5 | 5 | 20.0 | 0.0 | 20.0 | 0.0 | 0.421 | 2267.2089989185333 | 2267.20902299881 |
| MOVER_TREND_PULLBACK | 40 | 40 | 45.0 | 25.0 | 45.0 | 0.0 | 1.0915 | 2373.697662115097 | 2374.6014820337296 |
| QUIET_COMPRESSION_BREAK | 11 | 11 | 9.1 | 36.4 | 9.1 | 0.0 | -0.2838 | 9640.581264019012 | 9640.581287145615 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 286 | 5 | 162 | 0.0 | 0.0 | None | None | 124 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1319 | 21 | 1026 | 0.0 | 0.0 | None | None | 293 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-116`
- Gating Δ: `-4371`
- No-generation Δ: `118437`
- Fast failures Δ: `0`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.2445, "current_avg_pnl": -0.3574, "current_win_rate": 30.0, "previous_avg_pnl": -0.6019, "previous_win_rate": 0.0, "win_rate_delta": 30.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.2554, "current_avg_pnl": -0.0089, "current_win_rate": 33.3, "previous_avg_pnl": 0.2465, "previous_win_rate": 50.0, "win_rate_delta": -16.7}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.5937, "current_avg_pnl": 0.421, "current_win_rate": 20.0, "previous_avg_pnl": 2.0147, "previous_win_rate": 80.0, "win_rate_delta": -60.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.3637, "current_avg_pnl": 1.0915, "current_win_rate": 45.0, "previous_avg_pnl": 0.7278, "previous_win_rate": 43.3, "win_rate_delta": 1.7}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.646, "current_avg_pnl": -0.2838, "current_win_rate": 9.1, "previous_avg_pnl": -0.9298, "previous_win_rate": 0.0, "win_rate_delta": 9.1}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 3, "geometry_changed_delta": 0, "geometry_preserved_delta": -15, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 0, "geometry_changed_delta": 0, "geometry_preserved_delta": 134, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -2700.15, "median_terminal_delta_sec": -2700.15, "sl_rate_delta": -100.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **MOVER_TREND_PULLBACK**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
