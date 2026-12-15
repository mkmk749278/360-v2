# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: TREND_PULLBACK_EMA
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `1` sec (warning=False)
- Latest performance record age: `6155` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 51 | 51 | 21 | 8 | active-low-quality (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 4126 | 4126 | 3509 | 13 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 33679 | 33666 | 23 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 32113 | 32113 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 31894 | 30954 | 1151 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 32129 | 31660 | 520 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 32094 | 31984 | 126 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 26297 | 26306 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 32184 | 32195 | 9 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 32206 | 31402 | 1137 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 36304 | 39904 | 390 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 33691 | 29770 | 6497 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 31867 | 31867 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 32116 | 32124 | 2 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 31881 | 31866 | 26 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 32542 | 31713 | 1132 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 31639 | 31753 | 101 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 25900 | 24600 | 1471 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 26073 | 25957 | 161 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 33656 | 33668 | 10 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 26308 | 26313 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1562 | 1562 | 1297 | 15 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 428 | 428 | 188 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 4 | 4 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 7182 | 7182 | 6505 | 64 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 16 | 16 | 6 | 5 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 2761 | 2761 | 1986 | 5 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 896 | 896 | 309 | 38 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 16985 | 16985 | 7088 | 461 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 7 | 7 | 2 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 79 | 79 | 59 | 10 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 2538 | 2538 | 2280 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 320 | 320 | 55 | 9 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 849 | 849 | 666 | 36 | active-healthy (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 48 | 48 | 23 | 4 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=33666): breakout_not_found=17001, basic_filters_failed=8527, move_not_fresh=4530, breakout_stale=1657, volume_spike_missing=1297, retest_proximity_failed=648, missing_fvg_or_orderblock=5, move_exhausted=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=32113): cls_disabled_merged_into_lsr=32113
- **EVAL::DIVERGENCE_CONTINUATION** (total=30954): cvd_divergence_failed=13664, basic_filters_failed=7532, h1_trend_not_aligned=6955, ema_alignment_reject=2150, retest_proximity_failed=477, missing_fvg_or_orderblock=176
- **EVAL::FAILED_AUCTION_RECLAIM** (total=31660): auction_not_detected=19567, basic_filters_failed=7339, reclaim_hold_failed=1789, tail_too_small=1519, regime_blocked=1437, rsi_reject=9
- **EVAL::FUNDING_EXTREME** (total=31984): funding_not_extreme=22882, basic_filters_failed=7427, ema_alignment_reject=748, rsi_reject=508, missing_funding_rate=239, cvd_divergence_failed=94, momentum_reject=73, missing_fvg_or_orderblock=13
- **EVAL::LIQUIDATION_REVERSAL** (total=26306): cascade_threshold_not_met=18587, basic_filters_failed=7418, cvd_divergence_failed=162, rsi_reject=126, missing_fvg_or_orderblock=10, volume_spike_missing=3
- **EVAL::MA_CROSS_TREND_SHIFT** (total=32195): no_ma_cross=24179, basic_filters_failed=7545, ma_cross_cooldown=382, ma_cross_htf_misaligned=89
- **EVAL::MEAN_REVERT** (total=31402): no_extension=25928, basic_filters_failed=5474
- **EVAL::MOVER_AVWAP_SCALP** (total=39904): no_avwap_tag=17906, basic_filters_failed=8628, no_mover_leg=7969, avwap_slope_against=2894, avwap_reclaim_no_volume=1336, no_avwap_reclaim=1111, anchor_too_recent=60
- **EVAL::MOVER_TREND_PULLBACK** (total=29770): mover_run_too_small=11211, no_reclaim=8726, basic_filters_failed=8569, no_pullback_tag=1264
- **EVAL::OPENING_RANGE_BREAKOUT** (total=31867): feature_disabled=31867
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=32124): regime_blocked=20416, breakout_not_found=7790, basic_filters_failed=2605, adx_reject=1248, ema_alignment_reject=65
- **EVAL::QUIET_COMPRESSION_BREAK** (total=31866): regime_blocked=13068, compression_not_detected=12384, basic_filters_failed=4726, breakout_not_detected=870, macd_reject=416, volume_reject=331, volume_confirmation_failed=58, rsi_reject=12, missing_fvg_or_orderblock=1
- **EVAL::RANGE_FADE** (total=31713): no_range_edge=26240, basic_filters_failed=5473
- **EVAL::SR_FLIP_RETEST** (total=31753): flip_close_not_confirmed=19731, basic_filters_failed=7323, regime_blocked=1427, retest_out_of_zone=1283, h1_break_not_confirmed=715, long_break_volume_thin=666, reclaim_hold_failed=424, wick_quality_failed=57, ema_alignment_reject=56, long_acceptance_not_held=30, whipsaw_flip=27, missing_fvg_or_orderblock=14
- **EVAL::STANDARD** (total=24600): momentum_reject=7290, adx_reject=5203, basic_filters_failed=4267, sweeps_not_detected=3328, macd_reject=2272, ema_alignment_reject=1810, htf_poi_unanchored=342, rsi_reject=43, mtf_reject=35, invalid_sl_geometry=10
- **EVAL::TREND_PULLBACK** (total=25957): h1_trend_not_aligned=7927, h1_pullback_not_confirmed=6033, ema_alignment_reject=3780, basic_filters_failed=3075, ema_not_tested_prev=1745, no_ema_reclaim_close=1500, body_conviction_fail=691, rsi_reject=614, prev_already_below_emas=230, no_prev_low_break=153, prev_already_above_emas=69, momentum_flat=46, no_prev_high_break=46, ema21_not_tagged=27, missing_fvg_or_orderblock=13, momentum_reject=8
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=33668): breakout_not_found=19463, basic_filters_failed=8527, move_not_fresh=2684, volume_spike_missing=1277, breakout_stale=1122, retest_proximity_failed=540, move_exhausted=41, missing_fvg_or_orderblock=14
- **EVAL::WHALE_MOMENTUM** (total=26313): momentum_reject=18691, recent_ticks_insufficient=5111, basic_filters_failed=2511

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=81): setup_compat:regime_VOLATILE_UNSUITABLE=71, setup_compat:regime_BREAKOUT_EXPANSION=7, execution:overextended=3
- **FAILED_AUCTION_RECLAIM** (total=538): execution:overextended=306, setup_compat:regime_STRONG_TREND=225, setup_compat:regime_VOLATILE_UNSUITABLE=7
- **FUNDING_EXTREME_SIGNAL** (total=373): execution:trigger_not_confirmed=373
- **LIQUIDATION_REVERSAL** (total=4): execution:trigger_not_confirmed=4
- **LIQUIDITY_SWEEP_REVERSAL** (total=2164): execution:overextended=873, execution:trigger_not_confirmed=684, setup_compat:regime_STRONG_TREND=607
- **MA_CROSS_TREND_SHIFT** (total=12): setup_compat:regime_DIRTY_RANGE=5, execution:overextended=3, setup_compat:regime_CLEAN_RANGE=3, execution:trigger_not_confirmed=1
- **MEAN_REVERT** (total=1482): setup_compat:regime_STRONG_TREND=731, setup_compat:regime_WEAK_TREND=494, execution:overextended=244, entry_quality=13
- **MOVER_AVWAP_SCALP** (total=634): execution:overextended=396, execution:trigger_not_confirmed=150, entry_quality=88
- **MOVER_TREND_PULLBACK** (total=7848): execution:trigger_not_confirmed=3805, execution:overextended=2471, entry_quality=1572
- **RANGE_FADE** (total=1732): setup_compat:regime_STRONG_TREND=695, setup_compat:regime_WEAK_TREND=659, execution:overextended=249, setup_compat:regime_VOLATILE_UNSUITABLE=115, context_edge=7, setup_compat:regime_BREAKOUT_EXPANSION=7
- **TREND_PULLBACK_EMA** (total=756): setup_compat:regime_CLEAN_RANGE=425, setup_compat:regime_DIRTY_RANGE=238, setup_compat:regime_VOLATILE_UNSUITABLE=66, entry_quality=24, execution:overextended=3
- **VOLUME_SURGE_BREAKOUT** (total=4): execution:overextended=4

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 83488 | 45.6% |
| TRENDING_DOWN | 41496 | 22.7% |
| TRENDING_UP | 24018 | 13.1% |
| QUIET | 23771 | 13.0% |
| VOLATILE | 10142 | 5.5% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **106**
- Average confidence gap to threshold: **11.30** (samples=106) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: TAOUSDT=27, TRUMPUSDT=12, ETHUSDT=11, ADAUSDT=8, AAVEUSDT=8, UNIUSDT=7, NEARUSDT=6, TRXUSDT=6, EULUSDT=5, ONDOUSDT=4

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 2 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 26 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 97 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 12 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 83 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 148 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 46 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 23 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 68 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 3 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 223 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 7 |
| MEAN_REVERT | filtered | min_confidence | 17 |
| MEAN_REVERT | kept | min_confidence_pass | 7 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 177 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 144 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1176 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 79 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 3188 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 5 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 6 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 2 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 10 |
| SR_FLIP_RETEST | filtered | min_confidence | 30 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 48 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 8 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 6 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 94 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 20 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 5 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 63.20 | 65.00 | 1.80 | 21.20 | 18.00 | 20.00 | 4.50 | 3.30 |
| BREAKDOWN_SHORT | kept | 26 | 74.30 | 65.00 | -9.30 | 19.95 | 17.80 | 20.00 | 4.42 | 3.18 |
| DIVERGENCE_CONTINUATION | filtered | 109 | 56.37 | 64.64 | 8.27 | 20.83 | 19.84 | 17.25 | 1.52 | 12.76 |
| DIVERGENCE_CONTINUATION | kept | 83 | 71.15 | 65.00 | -6.15 | 20.07 | 19.62 | 18.11 | 1.02 | 0.13 |
| FAILED_AUCTION_RECLAIM | filtered | 148 | 54.80 | 64.49 | 9.69 | 21.08 | 18.94 | 20.00 | 2.79 | 7.80 |
| FAILED_AUCTION_RECLAIM | kept | 46 | 70.47 | 65.00 | -5.47 | 20.37 | 18.99 | 20.00 | 3.33 | 4.12 |
| FUNDING_EXTREME_SIGNAL | filtered | 23 | 45.56 | 62.26 | 16.70 | 21.08 | 14.17 | 17.11 | 3.22 | 7.55 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 59.02 | 64.94 | 5.92 | 20.15 | 18.47 | 18.32 | 2.80 | 8.59 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 69.76 | 65.00 | -4.76 | 20.65 | 18.43 | 17.80 | 2.33 | 0.86 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 42.00 | 61.00 | 19.00 | 21.20 | 18.70 | 15.80 | 0.00 | 32.00 |
| MA_CROSS_TREND_SHIFT | kept | 7 | 69.23 | 65.00 | -4.23 | 20.71 | 19.34 | 15.80 | 0.00 | 1.03 |
| MEAN_REVERT | filtered | 17 | 54.34 | 61.59 | 7.25 | 20.21 | 15.94 | 15.81 | 0.00 | 15.19 |
| MEAN_REVERT | kept | 7 | 70.86 | 65.00 | -5.86 | 20.41 | 15.54 | 15.73 | 0.00 | 1.54 |
| MOVER_AVWAP_SCALP | filtered | 180 | 55.03 | 63.66 | 8.63 | 20.72 | 16.13 | 15.80 | 3.56 | 12.05 |
| MOVER_AVWAP_SCALP | kept | 144 | 78.90 | 65.00 | -13.90 | 20.71 | 15.07 | 15.80 | 4.23 | 2.68 |
| MOVER_TREND_PULLBACK | filtered | 1255 | 56.27 | 64.42 | 8.15 | 20.04 | 18.68 | 15.80 | 4.02 | 15.51 |
| MOVER_TREND_PULLBACK | kept | 3188 | 75.84 | 65.00 | -10.84 | 20.29 | 18.68 | 15.80 | 4.11 | 1.75 |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 65.00 | -16.30 | 21.20 | 20.00 | 16.80 | 5.10 | 6.00 |
| QUIET_COMPRESSION_BREAK | filtered | 8 | 52.40 | 65.00 | 12.60 | 20.53 | 19.07 | 20.00 | 0.00 | 18.33 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 76.36 | 65.00 | -11.36 | 20.76 | 19.16 | 20.00 | 0.00 | 0.86 |
| SR_FLIP_RETEST | filtered | 30 | 54.86 | 65.00 | 10.14 | 20.67 | 20.00 | 17.71 | 1.88 | 15.15 |
| SR_FLIP_RETEST | kept | 48 | 70.61 | 65.00 | -5.61 | 20.99 | 20.00 | 15.59 | 1.93 | -0.02 |
| TREND_PULLBACK_EMA | filtered | 14 | 57.56 | 63.71 | 6.15 | 20.55 | 19.99 | 19.41 | 5.32 | 11.74 |
| TREND_PULLBACK_EMA | kept | 94 | 78.78 | 65.00 | -13.78 | 21.87 | 19.78 | 19.25 | 4.47 | -0.51 |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 58.87 | 62.70 | 3.83 | 21.09 | 17.38 | 20.00 | 3.67 | 4.98 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 70.96 | 65.00 | -5.96 | 21.02 | 18.26 | 20.00 | 5.30 | 5.80 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 63.20 | 2.00 | 18.00 | 15.00 | 14.00 | 5.00 | 8.00 | 4.50 |
| BREAKDOWN_SHORT | kept | 26 | 74.30 | 18.85 | 15.23 | 12.35 | 13.65 | 4.81 | 8.18 | 4.42 |
| DIVERGENCE_CONTINUATION | filtered | 109 | 56.37 | 23.68 | 13.78 | 4.49 | 13.00 | 5.68 | 8.36 | 1.52 |
| DIVERGENCE_CONTINUATION | kept | 83 | 71.15 | 23.27 | 17.28 | 4.05 | 13.05 | 4.95 | 9.12 | 1.02 |
| FAILED_AUCTION_RECLAIM | filtered | 148 | 54.80 | 21.46 | 16.62 | 5.15 | 12.82 | 5.41 | 5.24 | 2.79 |
| FAILED_AUCTION_RECLAIM | kept | 46 | 70.47 | 23.04 | 16.78 | 5.48 | 13.35 | 7.38 | 5.56 | 3.33 |
| FUNDING_EXTREME_SIGNAL | filtered | 23 | 45.56 | 23.96 | 9.30 | 4.96 | 12.91 | 7.28 | 5.17 | 3.22 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 59.02 | 20.15 | 14.34 | 7.01 | 12.51 | 5.18 | 5.58 | 2.80 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 69.76 | 23.20 | 14.47 | 5.64 | 12.54 | 5.92 | 6.56 | 2.33 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 42.00 | 25.00 | 14.00 | 3.00 | 17.00 | 5.00 | 10.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 7 | 69.23 | 20.43 | 14.00 | 6.86 | 13.57 | 7.50 | 7.99 | 0.00 |
| MEAN_REVERT | filtered | 17 | 54.34 | 21.71 | 17.76 | 4.94 | 13.00 | 5.00 | 7.12 | 0.00 |
| MEAN_REVERT | kept | 7 | 70.86 | 23.86 | 16.29 | 8.14 | 12.57 | 5.00 | 6.54 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 180 | 55.03 | 19.10 | 18.16 | 10.83 | 13.99 | 6.47 | 4.89 | 3.56 |
| MOVER_AVWAP_SCALP | kept | 144 | 78.90 | 20.18 | 18.12 | 12.32 | 13.26 | 6.53 | 7.78 | 4.23 |
| MOVER_TREND_PULLBACK | filtered | 1255 | 56.27 | 18.01 | 18.05 | 7.90 | 12.25 | 6.30 | 8.90 | 4.02 |
| MOVER_TREND_PULLBACK | kept | 3188 | 75.84 | 19.16 | 18.02 | 8.03 | 12.50 | 6.74 | 9.18 | 4.11 |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 20.20 | 18.00 | 15.00 | 14.00 | 5.00 | 10.00 | 5.10 |
| QUIET_COMPRESSION_BREAK | filtered | 8 | 52.40 | 18.00 | 17.00 | 12.00 | 14.00 | 6.25 | 3.48 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 76.36 | 19.40 | 17.20 | 10.80 | 14.00 | 7.45 | 9.27 | 0.00 |
| SR_FLIP_RETEST | filtered | 30 | 54.86 | 19.60 | 18.00 | 3.50 | 14.50 | 5.00 | 7.54 | 1.88 |
| SR_FLIP_RETEST | kept | 48 | 70.61 | 20.50 | 13.83 | 7.00 | 13.94 | 5.15 | 8.87 | 1.93 |
| TREND_PULLBACK_EMA | filtered | 14 | 57.56 | 13.79 | 18.00 | 7.50 | 14.43 | 7.43 | 8.63 | 5.32 |
| TREND_PULLBACK_EMA | kept | 94 | 78.78 | 19.30 | 18.00 | 7.52 | 14.09 | 6.91 | 9.32 | 4.47 |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 58.87 | 17.40 | 18.20 | 14.40 | 16.25 | 5.00 | 3.92 | 3.67 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 70.96 | 25.00 | 17.20 | 13.20 | 14.60 | 5.00 | 5.46 | 5.30 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 63.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| BREAKDOWN_SHORT | kept | 26 | 74.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.46 | 0.00 | 0.00 | 0.35 | **0.81** |
| DIVERGENCE_CONTINUATION | filtered | 109 | 56.37 | 0.00 | 0.00 | 1.41 | 0.00 | 1.30 | 0.00 | 0.00 | 0.00 | **2.71** |
| DIVERGENCE_CONTINUATION | kept | 83 | 71.15 | 0.00 | 0.00 | 0.96 | 0.00 | 0.00 | 0.07 | 0.00 | 0.00 | **1.03** |
| FAILED_AUCTION_RECLAIM | filtered | 148 | 54.80 | 0.00 | 0.00 | 0.75 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | **0.99** |
| FAILED_AUCTION_RECLAIM | kept | 46 | 70.47 | 0.00 | 0.00 | 0.70 | 0.00 | 0.26 | 0.00 | 0.00 | 0.00 | **0.96** |
| FUNDING_EXTREME_SIGNAL | filtered | 23 | 45.56 | 0.00 | 0.00 | 3.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.20** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 59.02 | 0.00 | 0.00 | 2.37 | 0.00 | 1.76 | 0.42 | 0.00 | 0.00 | **4.55** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 69.76 | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 | 0.04 | 0.00 | 0.00 | **0.10** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 42.00 | 0.00 | 0.00 | 12.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **12.00** |
| MA_CROSS_TREND_SHIFT | kept | 7 | 69.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 17 | 54.34 | 0.00 | 0.00 | 3.29 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.29** |
| MEAN_REVERT | kept | 7 | 70.86 | 0.00 | 0.00 | 0.69 | 0.00 | 0.00 | 0.86 | 0.00 | 0.00 | **1.55** |
| MOVER_AVWAP_SCALP | filtered | 180 | 55.03 | 0.00 | 0.00 | 1.43 | 0.00 | 2.40 | 0.13 | 0.00 | 3.26 | **7.22** |
| MOVER_AVWAP_SCALP | kept | 144 | 78.90 | 0.10 | 0.00 | 0.54 | 0.00 | 0.33 | 0.11 | 0.00 | 0.68 | **1.76** |
| MOVER_TREND_PULLBACK | filtered | 1255 | 56.27 | 0.51 | 0.00 | 2.09 | 0.00 | 1.17 | 0.21 | 0.00 | 0.01 | **3.99** |
| MOVER_TREND_PULLBACK | kept | 3188 | 75.84 | 0.07 | 0.00 | 0.71 | 0.00 | 0.28 | 0.05 | 0.00 | 0.00 | **1.11** |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 8 | 52.40 | 0.00 | 0.00 | 2.00 | 0.00 | 2.75 | 0.00 | 0.00 | 8.10 | **12.85** |
| QUIET_COMPRESSION_BREAK | kept | 10 | 76.36 | 0.00 | 0.00 | 0.00 | 0.00 | 0.43 | 0.00 | 0.00 | 0.00 | **0.43** |
| SR_FLIP_RETEST | filtered | 30 | 54.86 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 48 | 70.61 | 0.00 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.10** |
| TREND_PULLBACK_EMA | filtered | 14 | 57.56 | 0.00 | 0.00 | 2.06 | 0.00 | 7.71 | 1.29 | 0.00 | 0.00 | **11.06** |
| TREND_PULLBACK_EMA | kept | 94 | 78.78 | 0.00 | 0.00 | 0.31 | 0.00 | 0.00 | 0.19 | 0.00 | 0.00 | **0.50** |
| VOLUME_SURGE_BREAKOUT | filtered | 20 | 58.87 | 0.00 | 0.00 | 3.36 | 0.00 | 0.00 | 0.00 | 0.00 | 1.62 | **4.98** |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 70.96 | 0.00 | 0.00 | 2.56 | 0.00 | 0.00 | 0.00 | 0.00 | 1.44 | **4.00** |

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
- Outcomes recorded: **231481 held of 1270025 seen** across 21 strategies; 5237 cells past the sample floor; **2946 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51776 | 701/51075/0 | 46% | -0.13 | LONDON/MARKUP/NORMAL/BTC_FALLING/MAJOR (+1.14R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 29152 | 246/28906/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19353 | 324/19029/0 | 47% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | NY/MARKUP/CASCADE/BTC_NEUTRAL (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18360 | 425/17935/0 | 39% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16938 | 114/16824/0 | 41% | -0.26 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 16039 | 252/15787/0 | 42% | -0.31 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10936 | 668/10268/0 | 48% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SR_FLIP_RETEST | 9139 | 47/9092/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_MEAN_REVERT | 9042 | 0/0/9042 | 41% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.89R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SHADOW_RANGE_FADE | 8723 | 0/0/8723 | 35% | -0.16 | ASIA/MARKUP/COMPRESSED/BTC_RISING (+0.44R) | LONDON/QUIET/EXPANDED/BTC_RISING (-1.13R) |
| SHADOW_FUNDING_FADE | 8579 | 0/0/8579 | 35% | -0.39 | OVERLAP/MARKDOWN/COMPRESSED/BTC_RISING (+0.10R) | NY/QUIET/COMPRESSED/BTC_FALLING (-0.95R) |
| MEAN_REVERT | 7020 | 99/6921/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.45R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6219 | 12/6207/0 | 32% | -0.43 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5787 | 8/5779/0 | 46% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5601 | 0/5601/0 | 34% | -0.24 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/CASCADE/BTC_NEUTRAL/MIDCAP (-1.19R) |
| RANGE_FADE | 3952 | 6/3946/0 | 47% | +0.11 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2205 | 0/0/2205 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.16R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1436 | 158/1278/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 634 | 0/634/0 | 32% | -0.36 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 350 | 60/290/0 | 45% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.75R (n=21, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 697 | 30% / -0.50R | 697 | 52% / -0.09R | +0.40 | **ATR** |
| LIQUIDATION_REVERSAL | 47 | 23% / -0.68R | 47 | 43% / -0.41R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1886 | 40% / -0.34R | 1886 | 52% / -0.07R | +0.26 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2836 | 47% / -0.29R | 2836 | 59% / -0.09R | +0.21 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 341 | 35% / -0.19R | 341 | 47% / -0.03R | +0.15 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| SR_FLIP_RETEST | 1125 | 48% / -0.26R | 1125 | 53% / -0.12R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 112 | 48% / -0.11R | 112 | 54% / +0.00R | +0.11 | **ATR** |
| WHALE_MOMENTUM | 716 | 48% / -0.27R | 716 | 51% / -0.16R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3600 | 48% / -0.13R | 3600 | 54% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 131 | 44% / -0.11R | 131 | 48% / -0.01R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10206 | 50% / -0.10R | 10206 | 55% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2272 | 42% / -0.20R | 2272 | 44% / -0.13R | +0.07 | **ATR** |
| RANGE_FADE | 236 | 42% / -0.02R | 236 | 50% / +0.05R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2795 | 48% / -0.11R | 2795 | 53% / -0.05R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 2037 | 49% / -0.08R | 2037 | 49% / -0.08R | +0.00 | **ATR** |
| MEAN_REVERT | 663 | 45% / -0.18R | 663 | 44% / -0.18R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13201 | 29% | -0.16R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3600 | 52% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 219 | 46% | -0.04R | 93 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2408 | 34% / -0.15R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3270 | 41% / -0.12R | +0.89 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4279 | 37% / -0.14R | +0.70 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12318 | 38% / -0.03R | +0.50 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3183 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 245 | 33% / -0.34R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1972 | 37% / -0.13R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1946 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 515 | 33% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 837 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 544 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 212 | 43% / +0.09R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 174 | 44% / -0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 959 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 170 | 32% / +0.16R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 62 | 34% / -0.64R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **2** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.81R (bound 0.3) (streak 34/6) (sustained 34 cycles)
- **ALERT** `range_fade_emission` — 322 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3946, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 18/6) (sustained 18 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 5365632 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 24 arms current, none stalled; covering 2038/2038 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 120h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 46 arms current, none stalled; covering 1040/1040 signals (100%) | 0 |
| auto_dispatch | ok | 11 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=11. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 174/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 45600.80 | 0 |
| candle_coverage | ok | 86/86 symbols with ≥20 15m candles, 86/86 updated within 45m [fresh=86; 75 Tier-1 futures + 11 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 431 dup bars, 0 undedupable; ws 0 out-of-order, 126 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +54 / upstream +19 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1202/1221 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 5 promoted today, nothing refused | 0 |
| dark_resolution | violating | 3 of 149 open dark rows are not being advanced (worst: BLESSUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 34/120) | 34 |
| dark_sar_arms | ok | no open arms; covering 1198/1217 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 1400059 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.81R (bound 0.3) (streak 34/6) | 34 |
| emission_controller | ok | last cycle 1795s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=389, MOVER_AVWAP_SCALP=455, MOVER_TREND_PULLBACK=4432, RANGE_FADE=408, TREND_PULLBACK_EMA=316), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=35, mover_stack_15m=33, profile_reject=2. Held back in this window: cvd_aligned=25, mover_stack_15m=17, profile_reject=7. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 2/6) | 2 |
| firestore_read_budget | ok | 1,298 reads/day of 50,000 [engine 1,298, signing 0]; top site runtime_tunables.doc at 288/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 40 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +12 / upstream +474 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 2186 frozen value(s) avoided; 24319 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6921 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +79 / upstream +474 | 0 |
| mover_admission_metadata | ok | 968 symbols known, 259 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 11 held, 11 with scan counts, 11 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2386 rows held, 4408844 evicted (sampled: execution:trigger_not_confirmed 313/1536046, execution:overextended 313/1337067, setup_compat:regime_STRONG_TREND 313/784326) | 0 |
| price_action_lane | ok | 57159 evaluated, 180 emitted; layer1 180 stamped / 0 blind; cooldown=10954, delta_opposed=6343, no_footprint=23902, no_sweep=10584, rr_below_floor=5196 | 0 |
| promoted_pair_integrity | ok | 11/11 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 322 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3946, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 18/6) | 18 |
| range_fade_path | ok | output +14 / upstream +474 | 0 |
| sar_alignment_crosscheck | ok | 92/2037 disagreed (4.5%) | 0 |
| sar_exit_shadow | ok | output +18 / upstream +474 | 0 |
| sar_hold_arm | ok | 1820 held arms settled, 180 unscored, 45 still walking (37 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 16/61 unfetchable (26%); top cause: located bar does not contain the stamp; symbols: 1000PEPEUSDT, ARKUSDT, AVAXUSDT, BCHUSDT, BRUSDT +8 more | 0 |
| sar_live_arms | ok | 45 arms current, none stalled; covering 1039/1039 signals (100%) | 0 |
| sar_refresh_budget | ok | 0 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 461 records await one (45 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 47.85s, worst 199.98s over 698 lifetime cycles; lifetime 63 over 60s, 17 over 120s (plus 1/0 during boot warm-up, not counted); recent 2/1 warn/kill breaches in 20/20 cycles; heartbeat age 4.05s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 19583 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 13s ago (76.38s to run, worst 177.14s), 251 overrun(s) of 756 cycles, TTL 900s; slowest desk=19.63s, user_positions=5.37s, agents=2.77s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +22 / upstream +474 | 0 |
| structural_snap | ok | 6000/6000 measured, 46 blind, 0 levels moved (refusals: redetect_cooldown=58) | 0 |
| structural_veto_lane | ok | 182 stamped; 0 with no readable level book, 2 with clear air ahead, 146 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +474 / upstream +19 | 0 |
| tuned_variants | violating | 20 non-stamps — atr_arm_uncomputable=20 (seen=522 stamped=97 skipped=405) (streak 1/6) | 1 |
| unlock_shorts | ok | 16 open, 45 scheduled, calendar 12.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1064431`
- `Path funnel` emissions: `22`
- `Regime distribution` emissions: `22`
- `QUIET_SCALP_BLOCK` events: `106`
- `confidence_gate` events: `5764`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **61**
- Total REST-fallback activations: **12**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 12 | 27366 | 78465 | 79089 | 0 |
| futures_aggtrade | 28 | 13072 | 36815 | 167622 | 0 |
| futures_depth | 13 | 22190 | 39141 | 52715 | 0 |
| futures_liq | 3 | 10605 | 10605 | 54589 | 0 |
| futures_mover | 5 | 27460 | 33910 | 39603 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 12 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=136027] state[populated=136027] buckets[few=16, many=135533, some=478] sources[none] quality[none]
- funding_rate: presence[absent=14941, present=121086] state[empty=14941, populated=121086] buckets[few=121086, none=14941] sources[none] quality[none]
- liquidation_clusters: presence[absent=69191, present=66836] state[empty=69191, populated=66836] buckets[few=51335, none=69191, some=15501] sources[none] quality[none]
- oi_snapshot: presence[absent=14373, present=121654] state[empty=14373, populated=121654] buckets[few=98, many=121075, none=14373, some=481] sources[none] quality[none]
- order_book: presence[absent=61868, present=74159] state[populated=74159, unavailable=61868] buckets[few=74159, none=61868] sources[book_ticker=74159, unavailable=61868] quality[none=61868, top_of_book_only=74159]
- orderblocks: presence[absent=136027] state[empty=136027] buckets[none=136027] sources[measured_dark=136027] quality[none]
- recent_ticks: presence[present=136027] state[populated=136027] buckets[many=136027] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.943158507347107` sec
- Median create→first breach: `5646.746384501457` sec
- Median create→terminal: `5651.835266947746` sec
- Median first breach→terminal: `6.461143493652344e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 7 | 7 | 0.8000000000000019 | 1.820276497695851 | 0.5527461139896366 | 0 | 7 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 1.5671317338672344 | 1.7370959938527535 | 0.8972055888223592 | 0 | 7 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 1.6837025868042248 | 1.843027121175131 | 0.8592809120379356 | 0 | 4 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 3.843003180372552 | 1.5584690867787296 | 2.4658834833328838 | 1 | 0 |
| MEAN_REVERT | 1 | 1 | 1.0371531315119287 | 1.2481355651309258 | 0.8309619247193988 | 0 | 1 |
| MOVER_AVWAP_SCALP | 3 | 3 | 1.9973845441336715 | 2.3167268826937035 | 0.821606783598484 | 0 | 3 |
| MOVER_TREND_PULLBACK | 27 | 27 | 4.05846982932155 | 3.0 | 1.3528232764405166 | 21 | 6 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 1.1140805765558988 | 1.1579717211116514 | 0.9999995396550755 | 0 | 4 |
| SR_FLIP_RETEST | 2 | 2 | 0.508015011418625 | 1.3578098518236645 | 0.3744110555945228 | 0 | 2 |
| TREND_PULLBACK_EMA | 3 | 3 | 0.7800000000000089 | 1.3367504978243234 | 0.920343459711774 | 0 | 3 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 7 | 3.411608329641122 | 2.9493087557603714 | 0 | 0 | 0 | 2 | 0 | 5 |
| FAILED_AUCTION_RECLAIM | 7 | 2.799195151217831 | 2.3506976008008276 | 2 | 1 | 1 | 5 | 1 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 3.363117296048176 | 2.9192914495899935 | 1 | 0 | 0 | 3 | 0 | 0 |
| MA_CROSS_TREND_SHIFT | 1 | 5.764504770558849 | 2.0528713330304384 | 0 | 0 | 0 | 1 | 1 | 0 |
| MEAN_REVERT | 1 | 1.37401597592035 | 1.5557297696225978 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 2.3872884126407548 | 2.996077006901556 | 3 | 1 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 27 | 5.756994574192028 | 3.9659100000000085 | 6 | 3 | 0 | 20 | 2 | 1 |
| QUIET_COMPRESSION_BREAK | 9 | 2.7852003081664165 | 2.630877204732221 | 0 | 0 | 0 | 4 | 0 | 5 |
| SR_FLIP_RETEST | 2 | 1.483345459239355 | 1.483345459239355 | 0 | 0 | 0 | 0 | 0 | 2 |
| TREND_PULLBACK_EMA | 3 | 1.85233574311181 | 1.8843572534847777 | 1 | 0 | 0 | 0 | 0 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 7 | 7 | 42.9 | 14.3 | 42.9 | 0.0 | 0.9291 | 3509.235524892807 | 3511.642025947571 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 28.6 | 42.9 | 28.6 | 0.0 | 0.0338 | 7463.851127147675 | 7463.851189136505 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 0.0 | 50.0 | 0.0 | 0.0 | -0.8419 | 4248.186650514603 | 4248.1866854429245 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 2.0529 | 19989.661604881287 | 20002.432557821274 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0372 | 11485.326629161835 | 11485.3266851902 |
| MOVER_AVWAP_SCALP | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.4377 | 7481.643110990524 | 7481.643135070801 |
| MOVER_TREND_PULLBACK | 27 | 27 | 18.5 | 55.6 | 18.5 | 0.0 | -0.4961 | 4002.913089990616 | 4002.913247823715 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 44.4 | 33.3 | 44.4 | 0.0 | 0.597 | 24741.3545730114 | 24741.354596853256 |
| SR_FLIP_RETEST | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.0729 | 6530.060315608978 | 6533.241247534752 |
| TREND_PULLBACK_EMA | 3 | 3 | 66.7 | 0.0 | 66.7 | 0.0 | 1.8226 | 23083.174247980118 | 23083.649427890778 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 320 | 9 | 55 | 50.0 | 50.0 | 6530.060315608978 | 6533.241247534752 | 265 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 849 | 36 | 666 | 66.7 | 0.0 | 23083.174247980118 | 23083.649427890778 | 183 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `163`
- Gating Δ: `-17377`
- No-generation Δ: `-457609`
- Fast failures Δ: `-2`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -1.6649, "current_avg_pnl": 0.9291, "current_win_rate": 42.9, "previous_avg_pnl": 2.594, "previous_win_rate": 100.0, "win_rate_delta": -57.1}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.8341, "current_avg_pnl": 0.0338, "current_win_rate": 28.6, "previous_avg_pnl": -0.8003, "previous_win_rate": 0.0, "win_rate_delta": 28.6}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -1.1076, "current_avg_pnl": -0.8419, "current_win_rate": 0.0, "previous_avg_pnl": 0.2657, "previous_win_rate": 60.0, "win_rate_delta": -60.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.5594, "current_avg_pnl": -0.4377, "current_win_rate": 33.3, "previous_avg_pnl": 1.1217, "previous_win_rate": 42.9, "win_rate_delta": -9.6}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.8305, "current_avg_pnl": -0.4961, "current_win_rate": 18.5, "previous_avg_pnl": 0.3344, "previous_win_rate": 35.1, "win_rate_delta": -16.6}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.5555, "current_avg_pnl": 0.597, "current_win_rate": 44.4, "previous_avg_pnl": 0.0415, "previous_win_rate": 30.8, "win_rate_delta": 13.6}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": 2.0841, "current_avg_pnl": 1.8226, "current_win_rate": 66.7, "previous_avg_pnl": -0.2615, "previous_win_rate": 25.0, "win_rate_delta": 41.7}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 2, "geometry_changed_delta": 0, "geometry_preserved_delta": -39, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 6530.06, "median_terminal_delta_sec": 6533.24, "sl_rate_delta": 50.0, "win_rate_delta": 50.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 12, "geometry_changed_delta": 0, "geometry_preserved_delta": -68, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 21008.82, "median_terminal_delta_sec": 21009.29, "sl_rate_delta": -75.0, "win_rate_delta": 41.7}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **TREND_PULLBACK_EMA**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
