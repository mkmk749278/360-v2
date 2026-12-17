# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, MOVER_AVWAP_SCALP
- Top promising signals/paths: FAILED_AUCTION_RECLAIM
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `3085` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 32 | 32 | 5 | 5 | active-low-quality (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 4340 | 4340 | 3627 | 22 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 45641 | 45647 | 6 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 44279 | 44280 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 44073 | 42877 | 1395 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 44298 | 43527 | 840 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 44155 | 43957 | 217 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 37054 | 37062 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 44371 | 44390 | 7 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 44397 | 43251 | 1618 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 48113 | 52928 | 506 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 45657 | 42002 | 6087 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 43836 | 43837 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 44280 | 44297 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 44056 | 44012 | 57 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 44873 | 43451 | 1938 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 43722 | 43922 | 112 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 36657 | 35032 | 1861 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 36899 | 36666 | 272 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 45613 | 45589 | 47 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 37064 | 37069 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2291 | 2291 | 1770 | 18 | active-healthy (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 699 | 699 | 232 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 1 | 1 | 1 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 8491 | 8491 | 7703 | 63 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 11 | 11 | 2 | 3 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 3830 | 3830 | 2472 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1199 | 1199 | 201 | 61 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 15289 | 15289 | 7875 | 329 | active-low-quality (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 141 | 141 | 35 | 14 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4408 | 4408 | 3004 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 251 | 251 | 149 | 13 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 882 | 882 | 671 | 31 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 111 | 111 | 18 | 5 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=45647): breakout_not_found=25399, basic_filters_failed=11370, move_not_fresh=5291, breakout_stale=2079, volume_spike_missing=984, retest_proximity_failed=489, move_exhausted=30, missing_fvg_or_orderblock=5
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=44280): cls_disabled_merged_into_lsr=44280
- **EVAL::DIVERGENCE_CONTINUATION** (total=42877): cvd_divergence_failed=17863, h1_trend_not_aligned=11762, basic_filters_failed=9408, ema_alignment_reject=3145, retest_proximity_failed=530, missing_fvg_or_orderblock=169
- **EVAL::FAILED_AUCTION_RECLAIM** (total=43527): auction_not_detected=28072, basic_filters_failed=9233, reclaim_hold_failed=3137, tail_too_small=1982, regime_blocked=1047, rsi_reject=56
- **EVAL::FUNDING_EXTREME** (total=43957): funding_not_extreme=30663, basic_filters_failed=9168, ema_alignment_reject=1496, missing_funding_rate=1479, rsi_reject=749, momentum_reject=198, cvd_divergence_failed=167, missing_fvg_or_orderblock=37
- **EVAL::LIQUIDATION_REVERSAL** (total=37062): cascade_threshold_not_met=27303, basic_filters_failed=9290, cvd_divergence_failed=240, rsi_reject=219, missing_fvg_or_orderblock=9, volume_spike_missing=1
- **EVAL::MA_CROSS_TREND_SHIFT** (total=44390): no_ma_cross=34122, basic_filters_failed=9417, ma_cross_htf_misaligned=483, ma_cross_cooldown=368
- **EVAL::MEAN_REVERT** (total=43251): no_extension=36727, basic_filters_failed=6524
- **EVAL::MOVER_AVWAP_SCALP** (total=52928): no_avwap_tag=23320, no_mover_leg=11869, basic_filters_failed=11500, avwap_slope_against=3757, avwap_reclaim_no_volume=1373, no_avwap_reclaim=1086, anchor_too_recent=23
- **EVAL::MOVER_TREND_PULLBACK** (total=42002): mover_run_too_small=20714, basic_filters_failed=11445, no_reclaim=8593, no_pullback_tag=1250
- **EVAL::OPENING_RANGE_BREAKOUT** (total=43837): feature_disabled=43837
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=44297): regime_blocked=27304, breakout_not_found=12501, basic_filters_failed=2696, adx_reject=1711, ema_alignment_reject=85
- **EVAL::QUIET_COMPRESSION_BREAK** (total=44012): regime_blocked=17944, compression_not_detected=17095, basic_filters_failed=6529, breakout_not_detected=1499, macd_reject=822, volume_confirmation_failed=107, missing_fvg_or_orderblock=14, rsi_reject=2
- **EVAL::RANGE_FADE** (total=43451): no_range_edge=36924, basic_filters_failed=6527
- **EVAL::SR_FLIP_RETEST** (total=43922): flip_close_not_confirmed=28568, basic_filters_failed=9216, long_break_volume_thin=2014, retest_out_of_zone=1227, regime_blocked=1041, h1_break_not_confirmed=1039, reclaim_hold_failed=413, long_acceptance_not_held=185, ema_alignment_reject=96, whipsaw_flip=70, wick_quality_failed=51, missing_fvg_or_orderblock=2
- **EVAL::STANDARD** (total=35032): momentum_reject=11765, adx_reject=8468, basic_filters_failed=4924, sweeps_not_detected=4325, macd_reject=2668, ema_alignment_reject=2339, htf_poi_unanchored=481, rsi_reject=49, invalid_sl_geometry=13
- **EVAL::TREND_PULLBACK** (total=36666): h1_trend_not_aligned=12511, h1_pullback_not_confirmed=5598, ema_alignment_reject=5304, basic_filters_failed=4676, ema_not_tested_prev=3082, no_ema_reclaim_close=2269, body_conviction_fail=1250, rsi_reject=1093, prev_already_below_emas=253, no_prev_low_break=179, prev_already_above_emas=173, no_prev_high_break=151, momentum_flat=66, ema21_not_tagged=28, missing_fvg_or_orderblock=23, momentum_reject=10
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=45589): breakout_not_found=24109, basic_filters_failed=11368, move_not_fresh=6263, breakout_stale=2048, volume_spike_missing=1095, retest_proximity_failed=685, move_exhausted=13, missing_fvg_or_orderblock=8
- **EVAL::WHALE_MOMENTUM** (total=37069): momentum_reject=27215, recent_ticks_insufficient=7617, basic_filters_failed=2237

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=9): context_floor=9
- **DIVERGENCE_CONTINUATION** (total=81): setup_compat:regime_VOLATILE_UNSUITABLE=67, setup_compat:regime_BREAKOUT_EXPANSION=12, execution:overextended=2
- **FAILED_AUCTION_RECLAIM** (total=925): setup_compat:regime_STRONG_TREND=571, execution:overextended=354
- **FUNDING_EXTREME_SIGNAL** (total=573): execution:trigger_not_confirmed=573
- **LIQUIDATION_REVERSAL** (total=1): execution:trigger_not_confirmed=1
- **LIQUIDITY_SWEEP_REVERSAL** (total=2520): execution:overextended=979, setup_compat:regime_STRONG_TREND=903, execution:trigger_not_confirmed=638
- **MA_CROSS_TREND_SHIFT** (total=4): setup_compat:regime_DIRTY_RANGE=2, execution:trigger_not_confirmed=1, setup_compat:regime_CLEAN_RANGE=1
- **MEAN_REVERT** (total=2274): setup_compat:regime_STRONG_TREND=1023, setup_compat:regime_WEAK_TREND=955, execution:overextended=294, entry_quality=2
- **MOVER_AVWAP_SCALP** (total=774): execution:overextended=477, entry_quality=163, execution:trigger_not_confirmed=134
- **MOVER_TREND_PULLBACK** (total=7479): execution:trigger_not_confirmed=3664, execution:overextended=2601, entry_quality=1214
- **QUIET_COMPRESSION_BREAK** (total=1): execution:trigger_not_confirmed=1
- **RANGE_FADE** (total=3391): setup_compat:regime_STRONG_TREND=1533, setup_compat:regime_WEAK_TREND=1044, execution:overextended=589, setup_compat:regime_VOLATILE_UNSUITABLE=158, setup_compat:regime_BREAKOUT_EXPANSION=42, context_edge=25
- **TREND_PULLBACK_EMA** (total=669): setup_compat:regime_CLEAN_RANGE=330, setup_compat:regime_DIRTY_RANGE=229, entry_quality=78, setup_compat:regime_VOLATILE_UNSUITABLE=32
- **VOLUME_SURGE_BREAKOUT** (total=11): execution:overextended=11

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 101439 | 43.7% |
| TRENDING_UP | 50803 | 21.9% |
| TRENDING_DOWN | 41438 | 17.8% |
| QUIET | 31071 | 13.4% |
| VOLATILE | 7626 | 3.3% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **88**
- Average confidence gap to threshold: **9.81** (samples=88) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ENAUSDT=15, DOTUSDT=12, TRXUSDT=9, AVAXUSDT=9, HBARUSDT=6, AAVEUSDT=6, ADAUSDT=5, SUIUSDT=5, CAPUSDT=5, XLMUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 13 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 78 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 8 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 94 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 115 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 3 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 77 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 73 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 1 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 2 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 59 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 2 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 223 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 4 |
| MEAN_REVERT | kept | min_confidence_pass | 2 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 185 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 324 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 963 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 30 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2588 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 58 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 28 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 13 |
| SR_FLIP_RETEST | filtered | min_confidence | 11 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 7 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 16 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 18 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 4 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 88 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 61 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 5 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 13 | 77.75 | 65.00 | -12.75 | 20.82 | 18.49 | 20.00 | 4.58 | 1.38 |
| DIVERGENCE_CONTINUATION | filtered | 86 | 52.43 | 63.91 | 11.48 | 20.43 | 19.80 | 17.31 | 1.99 | 15.30 |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.39 | 65.00 | -3.39 | 19.95 | 19.65 | 17.71 | 1.43 | 3.54 |
| FAILED_AUCTION_RECLAIM | filtered | 118 | 54.94 | 63.10 | 8.16 | 21.62 | 19.22 | 20.00 | 2.30 | 6.48 |
| FAILED_AUCTION_RECLAIM | kept | 77 | 70.51 | 65.00 | -5.51 | 20.99 | 19.17 | 20.00 | 3.11 | 0.87 |
| FUNDING_EXTREME_SIGNAL | filtered | 74 | 45.24 | 63.69 | 18.45 | 20.73 | 14.56 | 16.71 | 3.54 | 16.76 |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 66.15 | 65.00 | -1.15 | 20.90 | 14.00 | 17.00 | 3.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 61 | 59.27 | 65.00 | 5.73 | 20.17 | 19.00 | 17.61 | 1.43 | 10.94 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 68.80 | 65.00 | -3.80 | 21.44 | 18.93 | 17.72 | 2.48 | 0.49 |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.90 | 65.00 | -2.90 | 20.73 | 20.00 | 15.80 | 0.00 | 1.52 |
| MEAN_REVERT | kept | 2 | 68.35 | 65.00 | -3.35 | 22.55 | 14.30 | 15.95 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 190 | 59.34 | 64.08 | 4.74 | 20.22 | 16.19 | 15.80 | 3.48 | 11.62 |
| MOVER_AVWAP_SCALP | kept | 324 | 79.55 | 65.00 | -14.55 | 20.31 | 16.90 | 15.80 | 4.36 | 2.49 |
| MOVER_TREND_PULLBACK | filtered | 993 | 56.51 | 64.20 | 7.69 | 20.50 | 18.60 | 15.80 | 4.10 | 12.95 |
| MOVER_TREND_PULLBACK | kept | 2588 | 76.88 | 65.00 | -11.88 | 20.61 | 18.60 | 15.80 | 4.31 | 1.15 |
| QUIET_COMPRESSION_BREAK | filtered | 86 | 49.46 | 64.44 | 14.98 | 21.02 | 18.63 | 20.00 | 0.00 | 8.16 |
| QUIET_COMPRESSION_BREAK | kept | 13 | 74.28 | 65.00 | -9.28 | 20.82 | 19.12 | 20.00 | 0.00 | 2.70 |
| SR_FLIP_RETEST | filtered | 18 | 56.89 | 65.00 | 8.11 | 20.13 | 20.00 | 17.19 | 1.58 | 9.56 |
| SR_FLIP_RETEST | kept | 16 | 70.33 | 65.00 | -5.33 | 20.73 | 20.00 | 16.56 | 1.88 | 1.95 |
| TREND_PULLBACK_EMA | filtered | 22 | 62.83 | 64.45 | 1.62 | 19.39 | 19.80 | 18.25 | 4.50 | 14.41 |
| TREND_PULLBACK_EMA | kept | 88 | 76.55 | 65.00 | -11.55 | 20.83 | 19.79 | 17.90 | 4.88 | 0.33 |
| VOLUME_SURGE_BREAKOUT | filtered | 61 | 56.63 | 62.66 | 6.03 | 20.24 | 17.55 | 20.00 | 4.55 | 12.57 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 74.64 | 65.00 | -9.64 | 19.96 | 17.94 | 20.00 | 4.70 | 3.56 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 13 | 77.75 | 18.23 | 17.38 | 12.69 | 11.85 | 5.00 | 9.41 | 4.58 |
| DIVERGENCE_CONTINUATION | filtered | 86 | 52.43 | 22.58 | 13.23 | 5.27 | 12.38 | 5.01 | 8.66 | 1.99 |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.39 | 23.30 | 15.34 | 5.52 | 13.01 | 5.70 | 8.64 | 1.43 |
| FAILED_AUCTION_RECLAIM | filtered | 118 | 54.94 | 20.05 | 16.98 | 4.81 | 12.76 | 7.40 | 3.86 | 2.30 |
| FAILED_AUCTION_RECLAIM | kept | 77 | 70.51 | 22.40 | 16.39 | 4.75 | 13.73 | 6.13 | 5.45 | 3.11 |
| FUNDING_EXTREME_SIGNAL | filtered | 74 | 45.24 | 24.78 | 8.41 | 4.95 | 12.14 | 7.71 | 5.95 | 3.54 |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 66.15 | 17.00 | 13.00 | 9.00 | 10.50 | 7.00 | 6.65 | 3.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 61 | 59.27 | 23.13 | 15.05 | 5.80 | 12.56 | 6.28 | 5.97 | 1.43 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 68.80 | 23.52 | 14.47 | 4.59 | 12.52 | 5.74 | 5.99 | 2.48 |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.90 | 21.00 | 14.00 | 4.50 | 14.75 | 7.62 | 8.30 | 0.00 |
| MEAN_REVERT | kept | 2 | 68.35 | 17.00 | 16.00 | 12.00 | 13.00 | 5.00 | 5.35 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 190 | 59.34 | 19.44 | 18.00 | 12.31 | 14.12 | 6.04 | 4.91 | 3.48 |
| MOVER_AVWAP_SCALP | kept | 324 | 79.55 | 20.28 | 18.00 | 11.44 | 13.56 | 6.68 | 8.56 | 4.36 |
| MOVER_TREND_PULLBACK | filtered | 993 | 56.51 | 17.88 | 18.02 | 7.86 | 12.31 | 6.47 | 8.97 | 4.10 |
| MOVER_TREND_PULLBACK | kept | 2588 | 76.88 | 19.48 | 18.03 | 7.78 | 12.74 | 6.84 | 9.11 | 4.31 |
| QUIET_COMPRESSION_BREAK | filtered | 86 | 49.46 | 17.93 | 15.30 | 11.86 | 14.00 | 6.84 | 4.42 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 13 | 74.28 | 19.46 | 17.08 | 11.77 | 14.46 | 6.54 | 8.17 | 0.00 |
| SR_FLIP_RETEST | filtered | 18 | 56.89 | 20.11 | 14.11 | 3.67 | 12.83 | 5.00 | 9.11 | 1.58 |
| SR_FLIP_RETEST | kept | 16 | 70.33 | 21.00 | 17.38 | 5.25 | 13.38 | 5.22 | 8.36 | 1.88 |
| TREND_PULLBACK_EMA | filtered | 22 | 62.83 | 19.55 | 18.27 | 8.11 | 14.00 | 5.59 | 9.26 | 4.50 |
| TREND_PULLBACK_EMA | kept | 88 | 76.55 | 18.32 | 18.00 | 7.53 | 14.14 | 6.96 | 9.13 | 4.88 |
| VOLUME_SURGE_BREAKOUT | filtered | 61 | 56.63 | 21.07 | 16.07 | 12.15 | 11.93 | 5.00 | 6.08 | 4.55 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 74.64 | 20.20 | 14.80 | 12.60 | 14.60 | 5.60 | 8.74 | 4.70 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 13 | 77.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.46 | **0.46** |
| DIVERGENCE_CONTINUATION | filtered | 86 | 52.43 | 0.00 | 0.00 | 1.82 | 0.00 | 0.14 | 0.00 | 0.00 | 0.00 | **1.96** |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.39 | 0.00 | 0.00 | 0.10 | 0.00 | 0.13 | 0.00 | 0.00 | 0.00 | **0.23** |
| FAILED_AUCTION_RECLAIM | filtered | 118 | 54.94 | 0.00 | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.04** |
| FAILED_AUCTION_RECLAIM | kept | 77 | 70.51 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 74 | 45.24 | 0.00 | 0.00 | 4.49 | 0.00 | 0.16 | 0.00 | 0.00 | 0.00 | **4.65** |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 66.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 61 | 59.27 | 0.00 | 0.00 | 3.67 | 0.00 | 3.15 | 0.00 | 0.00 | 0.00 | **6.82** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 223 | 68.80 | 0.00 | 0.00 | 0.07 | 0.00 | 0.11 | 0.00 | 0.00 | 0.00 | **0.18** |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.90 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | kept | 2 | 68.35 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 190 | 59.34 | 0.87 | 0.00 | 0.13 | 0.00 | 6.11 | 0.00 | 0.00 | 1.62 | **8.73** |
| MOVER_AVWAP_SCALP | kept | 324 | 79.55 | 0.00 | 0.00 | 0.94 | 0.00 | 0.28 | 0.00 | 0.00 | 0.02 | **1.24** |
| MOVER_TREND_PULLBACK | filtered | 993 | 56.51 | 0.75 | 0.00 | 3.55 | 0.00 | 0.97 | 0.07 | 0.00 | 0.01 | **5.35** |
| MOVER_TREND_PULLBACK | kept | 2588 | 76.88 | 0.01 | 0.00 | 0.38 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | **0.49** |
| QUIET_COMPRESSION_BREAK | filtered | 86 | 49.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 | 0.00 | 0.00 | 4.88 | **4.98** |
| QUIET_COMPRESSION_BREAK | kept | 13 | 74.28 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 0.00 | 0.00 | 0.83 | **1.16** |
| SR_FLIP_RETEST | filtered | 18 | 56.89 | 0.00 | 0.00 | 0.00 | 0.00 | 1.20 | 0.00 | 0.00 | 0.00 | **1.20** |
| SR_FLIP_RETEST | kept | 16 | 70.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 22 | 62.83 | 0.00 | 0.00 | 2.95 | 0.00 | 5.89 | 0.00 | 0.00 | 0.00 | **8.84** |
| TREND_PULLBACK_EMA | kept | 88 | 76.55 | 0.00 | 0.00 | 0.35 | 0.00 | 0.55 | 0.00 | 0.00 | 0.00 | **0.90** |
| VOLUME_SURGE_BREAKOUT | filtered | 61 | 56.63 | 0.00 | 0.00 | 3.34 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.34** |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 74.64 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.60** |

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
- Outcomes recorded: **232785 held of 1283466 seen** across 21 strategies; 5267 cells past the sample floor; **2969 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51856 | 707/51149/0 | 46% | -0.13 | LONDON/MARKUP/NORMAL/BTC_FALLING/MAJOR (+1.14R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.24R) |
| MOVER_AVWAP_SCALP | 29294 | 251/29043/0 | 44% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19452 | 323/19129/0 | 47% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18469 | 444/18025/0 | 39% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 17087 | 116/16971/0 | 41% | -0.25 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 16225 | 268/15957/0 | 43% | -0.31 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10981 | 677/10304/0 | 48% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SR_FLIP_RETEST | 9217 | 49/9168/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_MEAN_REVERT | 9071 | 0/0/9071 | 41% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.64R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SHADOW_RANGE_FADE | 8770 | 0/0/8770 | 35% | -0.15 | ASIA/MARKUP/COMPRESSED/BTC_RISING (+0.44R) | LONDON/QUIET/EXPANDED/BTC_RISING (-1.13R) |
| SHADOW_FUNDING_FADE | 8640 | 0/0/8640 | 35% | -0.39 | OVERLAP/MARKDOWN/COMPRESSED/BTC_RISING (+0.10R) | OFF_HOURS/QUIET/COMPRESSED/BTC_FALLING (-0.93R) |
| MEAN_REVERT | 7030 | 105/6925/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.45R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6337 | 12/6325/0 | 32% | -0.42 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5787 | 8/5779/0 | 46% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5679 | 0/5679/0 | 34% | -0.24 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/CASCADE/BTC_NEUTRAL/MIDCAP (-1.19R) |
| RANGE_FADE | 3976 | 6/3970/0 | 47% | +0.11 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2224 | 0/0/2224 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.16R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.83R) |
| BREAKDOWN_SHORT | 1460 | 164/1296/0 | 36% | -0.27 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+0.95R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 634 | 0/634/0 | 32% | -0.36 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 356 | 60/296/0 | 45% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.75R (n=21, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 727 | 31% / -0.48R | 727 | 52% / -0.09R | +0.39 | **ATR** |
| LIQUIDATION_REVERSAL | 47 | 23% / -0.68R | 47 | 43% / -0.41R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1921 | 40% / -0.34R | 1921 | 52% / -0.07R | +0.26 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2900 | 46% / -0.30R | 2900 | 58% / -0.10R | +0.20 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 353 | 36% / -0.17R | 353 | 47% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1152 | 48% / -0.26R | 1152 | 53% / -0.12R | +0.13 | **ATR** |
| WHALE_MOMENTUM | 716 | 48% / -0.27R | 716 | 51% / -0.16R | +0.11 | **ATR** |
| MA_CROSS_TREND_SHIFT | 113 | 49% / -0.10R | 113 | 54% / +0.01R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 135 | 43% / -0.12R | 135 | 47% / -0.02R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3642 | 48% / -0.13R | 3642 | 54% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10252 | 50% / -0.10R | 10252 | 55% / -0.01R | +0.09 | **ATR** |
| RANGE_FADE | 240 | 42% / -0.02R | 240 | 49% / +0.04R | +0.07 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2309 | 42% / -0.20R | 2309 | 44% / -0.13R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2842 | 48% / -0.11R | 2842 | 53% / -0.05R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 2054 | 49% / -0.08R | 2054 | 49% / -0.07R | +0.00 | **ATR** |
| MEAN_REVERT | 667 | 45% / -0.18R | 667 | 44% / -0.18R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13233 | 28% | -0.17R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3642 | 52% | -0.02R | 256 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 224 | 46% | -0.04R | 94 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2449 | 34% / -0.15R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3348 | 41% / -0.12R | +0.89 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4325 | 37% / -0.15R | +0.69 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12355 | 38% / -0.02R | +0.51 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3226 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 245 | 33% / -0.34R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1981 | 37% / -0.13R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1979 | 33% / -0.25R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 527 | 33% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 865 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 549 | 47% / -0.11R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 217 | 43% / +0.07R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 180 | 42% / -0.03R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 978 | 36% / -0.25R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 173 | 32% / +0.15R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 62 | 34% / -0.64R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **2** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 112/6) (sustained 112 cycles)
- **ALERT** `tuned_variants` — 90 non-stamps — atr_arm_uncomputable=90 (seen=2476 stamped=468 skipped=1918) (streak 101/6) (sustained 101 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 41 fed / 0 quiet / 0 never delivered of 41 subscribed; 27971973 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 26 arms current, none stalled; covering 2078/2078 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 154h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 50 arms current, none stalled; covering 1076/1076 signals (100%) | 0 |
| auto_dispatch | ok | 39 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=39. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 138/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 45030.00 | 0 |
| candle_coverage | ok | 80/80 symbols with ≥20 15m candles, 80/80 updated within 45m [fresh=80; 73 Tier-1 futures + 7 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1379 dup bars, 0 undedupable; ws 0 out-of-order, 302 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +60 / upstream +18 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1362/1381 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | violating | 7 of 135 open dark rows are not being advanced (worst: 币安人生USDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 75/120) | 75 |
| dark_sar_arms | ok | no open arms; covering 1355/1374 signals (99%) | 0 |
| depth_feed | ok | 41/41 books fresh (stale 0, never 0, thin 0); 7790656 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 112/6) | 112 |
| emission_controller | ok | last cycle 4s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=329, MOVER_AVWAP_SCALP=268, MOVER_TREND_PULLBACK=4482, RANGE_FADE=710, TREND_PULLBACK_EMA=211), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=68, profile_reject=2. Held back in this window: session_quality=124, profile_reject=6. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,307 reads/day of 50,000 [engine 1,307, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 4920 sealed bars over 41 symbols; 1880 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | counter reset | 0 |
| geometry_ab | ok | output +17 / upstream +203 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 27604 frozen value(s) avoided; 94401 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6925 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +4 / upstream +203 | 0 |
| mover_admission_metadata | ok | 973 symbols known, 264 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 7 held, 7 with scan counts, 7 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2326 rows held, 4433963 evicted (sampled: execution:trigger_not_confirmed 301/1544215, execution:overextended 301/1344218, setup_compat:regime_STRONG_TREND 301/790133) | 0 |
| price_action_lane | ok | 162817 evaluated, 437 emitted; layer1 437 stamped / 0 blind; cooldown=24222, delta_opposed=16790, no_footprint=64594, no_opposing_target=234, no_sweep=41625, rr_below_floor=14915 | 0 |
| promoted_pair_integrity | ok | 7/7 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 155 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3970, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 3/6) | 3 |
| range_fade_path | ok | output +35 / upstream +203 | 0 |
| sar_alignment_crosscheck | ok | 358/7182 disagreed (5.0%) | 0 |
| sar_exit_shadow | ok | output +8 / upstream +203 | 0 |
| sar_hold_arm | ok | 1804 held arms settled, 197 unscored, 49 still walking (39 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 33/131 unfetchable (25%); top cause: gap or duplicate bar in the 15m window; symbols: ADAUSDT, BNBUSDT, BTCUSDT, CFXUSDT, INJUSDT +2 more | 0 |
| sar_live_arms | ok | 50 arms current, none stalled; covering 1075/1075 signals (100%) | 0 |
| sar_refresh_budget | ok | 3 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 8 resolved, 90 still mid-window | 0 |
| scan_cycle | ok | last 79.58s, worst 286.0s over 1961 lifetime cycles; lifetime 220 over 60s, 81 over 120s (plus 1/1 during boot warm-up, not counted); recent 2/1 warn/kill breaches in 20/20 cycles; heartbeat age 5.21s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 68258 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 58s ago (56.39s to run, worst 186.71s), 799 overrun(s) of 2098 cycles, TTL 900s; slowest router_delivery=20.75s, desk=12.67s, positions_diag=11.93s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | counter reset | 0 |
| strategy_edge | ok | output +51 / upstream +203 | 0 |
| structural_snap | ok | 6000/6000 measured, 40 blind, 0 levels moved (refusals: redetect_cooldown=519) | 0 |
| structural_veto_lane | ok | 931 stamped; 0 with no readable level book, 11 with clear air ahead, 685 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +203 / upstream +18 | 0 |
| tuned_variants | violating | 90 non-stamps — atr_arm_uncomputable=90 (seen=2476 stamped=468 skipped=1918) (streak 101/6) | 101 |
| unlock_shorts | ok | 17 open, 44 scheduled, calendar 7.5h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1223849`
- `Path funnel` emissions: `27`
- `Regime distribution` emissions: `27`
- `QUIET_SCALP_BLOCK` events: `88`
- `confidence_gate` events: `5158`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **10**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 10701 | 10701 | 10701 | 0 |
| futures_aggtrade | 6 | 9082 | 38929 | 40260 | 0 |
| futures_liq | 3 | 4152 | 4152 | 10060 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=173604] state[populated=173604] buckets[many=173297, some=307] sources[none] quality[none]
- funding_rate: presence[absent=22061, present=151543] state[empty=22061, populated=151543] buckets[few=151543, none=22061] sources[none] quality[none]
- liquidation_clusters: presence[absent=97055, present=76549] state[empty=97055, populated=76549] buckets[few=63720, none=97055, some=12829] sources[none] quality[none]
- oi_snapshot: presence[absent=20424, present=153180] state[empty=20424, populated=153180] buckets[few=296, many=151198, none=20424, some=1686] sources[none] quality[none]
- order_book: presence[absent=74393, present=99211] state[populated=99211, unavailable=74393] buckets[few=99211, none=74393] sources[book_ticker=99211, unavailable=74393] quality[none=74393, top_of_book_only=99211]
- orderblocks: presence[absent=173604] state[empty=173604] buckets[none=173604] sources[measured_dark=173604] quality[none]
- recent_ticks: presence[present=173604] state[populated=173604] buckets[many=173604] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `7.440341949462891` sec
- Median create→first breach: `4221.043823003769` sec
- Median create→terminal: `4221.043884038925` sec
- Median first breach→terminal: `7.295608520507812e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.4}, "under_180s": {"count": 3, "pct": 4.3}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 1.4}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 1.7089576246803078 | 2.4442755825734563 | 0.8556607186533614 | 0 | 3 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 1.274251419497177 | 3.0 | 0.4247504731657257 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 1.361345176334963 | 1.6134588883785002 | 0.8742701206910615 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 1.1930917855097947 | 1.470342213375123 | 0.8857054995302521 | 0 | 7 |
| MEAN_REVERT | 2 | 2 | 2.0093043059484845 | 2.3231333276270365 | 0.8657761232493012 | 0 | 2 |
| MOVER_AVWAP_SCALP | 3 | 3 | 2.200536210680343 | 2.7695512727272815 | 0.9894291648549732 | 1 | 2 |
| MOVER_TREND_PULLBACK | 36 | 36 | 3.608678529003085 | 3.0 | 1.3037015815094786 | 29 | 7 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.5678928252325508 | 1.6595879530044382 | 0.8603869671043425 | 0 | 9 |
| SR_FLIP_RETEST | 1 | 1 | 0.9317115666992936 | 1.0058682272864634 | 0.9262759687844772 | 0 | 1 |
| TREND_PULLBACK_EMA | 1 | 1 | 2.5900616896550854 | 3.0 | 0.8633538965516951 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3.4093764754934495 | 3.3768138614800547 | 0 | 0 | 0 | 1 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 1 | 4.1909457642312855 | 4.1909457642312855 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 5 | 2.100296653312912 | 2.0420190745689952 | 2 | 1 | 1 | 2 | 1 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 2.3074308579342047 | 2.095939310695226 | 3 | 0 | 0 | 4 | 0 | 0 |
| MEAN_REVERT | 2 | 2.915724731481426 | 3.079752459817212 | 2 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 3.255303584491594 | 3.300414533040725 | 3 | 1 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 36 | 5.273428827888406 | 3.9696149999999912 | 9 | 5 | 1 | 27 | 4 | 0 |
| QUIET_COMPRESSION_BREAK | 10 | 3.772928585518133 | 2.5027965566435855 | 0 | 0 | 0 | 7 | 3 | 3 |
| SR_FLIP_RETEST | 1 | 1.1190709264038448 | 1.3975673500489405 | 1 | 1 | 0 | 0 | 0 | 0 |
| TREND_PULLBACK_EMA | 1 | 5.849093390524461 | 5.849093390524461 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 33.3 | 33.3 | 33.3 | 0.0 | 0.7605 | 9427.031774997711 | 9427.03180193901 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 66.96499013900757 | 66.96504211425781 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 100.0 | 0.0 | 100.0 | 0.0 | 2.1463 | 7477.632611989975 | 7478.709015846252 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 0.0 | 71.4 | 0.0 | 0.0 | -0.9087 | 5403.450422048569 | 5403.450443029404 |
| MEAN_REVERT | 2 | 2 | 0.0 | 50.0 | 0.0 | 0.0 | -1.5 | 7820.9193950891495 | 7820.91945707798 |
| MOVER_AVWAP_SCALP | 3 | 3 | 33.3 | 0.0 | 33.3 | 0.0 | 0.7865 | 7487.352856874466 | 7487.3529047966 |
| MOVER_TREND_PULLBACK | 36 | 36 | 36.1 | 33.3 | 36.1 | 0.0 | 0.6805 | 2717.5682364702225 | 2717.7903096675873 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 40.0 | 30.0 | 40.0 | 0.0 | 0.7613 | 19825.474949002266 | 19825.609815478325 |
| SR_FLIP_RETEST | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 1.3976 | 8516.580200910568 | 8518.641829967499 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 9139.816233158112 | 9139.816256046295 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 251 | 13 | 149 | 100.0 | 0.0 | 8516.580200910568 | 8518.641829967499 | 102 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 882 | 31 | 671 | 0.0 | 0.0 | 9139.816233158112 | 9139.816256046295 | 211 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `9`
- Gating Δ: `924`
- No-generation Δ: `-8799`
- Fast failures Δ: `3`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 3.1853, "current_avg_pnl": 0.7605, "current_win_rate": 33.3, "previous_avg_pnl": -2.4248, "previous_win_rate": 0.0, "win_rate_delta": 33.3}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 2.7567, "current_avg_pnl": 2.1463, "current_win_rate": 100.0, "previous_avg_pnl": -0.6104, "previous_win_rate": 25.0, "win_rate_delta": 75.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -1.1772, "current_avg_pnl": -0.9087, "current_win_rate": 0.0, "previous_avg_pnl": 0.2685, "previous_win_rate": 42.9, "win_rate_delta": -42.9}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 1.8757, "current_avg_pnl": 0.7865, "current_win_rate": 33.3, "previous_avg_pnl": -1.0892, "previous_win_rate": 20.0, "win_rate_delta": 13.3}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.32, "current_avg_pnl": 0.6805, "current_win_rate": 36.1, "previous_avg_pnl": 0.3605, "previous_win_rate": 38.5, "win_rate_delta": -2.4}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 1.2186, "current_avg_pnl": 0.7613, "current_win_rate": 40.0, "previous_avg_pnl": -0.4573, "previous_win_rate": 0.0, "win_rate_delta": 40.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 5, "geometry_changed_delta": 0, "geometry_preserved_delta": -159, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -41.34, "median_terminal_delta_sec": -39.28, "sl_rate_delta": -100.0, "win_rate_delta": 100.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -8, "geometry_changed_delta": 0, "geometry_preserved_delta": -60, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -13943.36, "median_terminal_delta_sec": -13943.83, "sl_rate_delta": 0.0, "win_rate_delta": -100.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **FAILED_AUCTION_RECLAIM**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
