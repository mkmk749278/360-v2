# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: BREAKDOWN_SHORT
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `1083` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 86 | 86 | 6 | 7 | active-healthy (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 7074 | 7074 | 4923 | 40 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 55044 | 55046 | 18 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 47806 | 47808 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 47603 | 45337 | 2466 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 47817 | 47362 | 512 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 47660 | 47514 | 163 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 38098 | 38103 | 3 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 47874 | 47888 | 4 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 47892 | 46279 | 1984 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 60940 | 66211 | 744 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 55067 | 45070 | 15830 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::OPENING_RANGE_BREAKOUT | 47479 | 47481 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 47808 | 47804 | 13 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 47596 | 47587 | 16 | 0 | 0 | 0 | low-sample (compression_not_detected) |
| EVAL::RANGE_FADE | 48264 | 47114 | 1478 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 47396 | 47475 | 97 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 37728 | 35298 | 2672 | 0 | 0 | 0 | low-sample (adx_reject) |
| EVAL::TREND_PULLBACK | 37970 | 37708 | 334 | 0 | 0 | 0 | low-sample (h1_pullback_not_confirmed) |
| EVAL::VOLUME_SURGE_BREAKOUT | 55013 | 55021 | 17 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 38106 | 38119 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1656 | 1656 | 1271 | 4 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 401 | 401 | 234 | 2 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 15 | 15 | 14 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 11769 | 11769 | 10726 | 66 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 8 | 8 | 7 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 3974 | 3974 | 3680 | 6 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1540 | 1540 | 440 | 68 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 37914 | 37914 | 18884 | 782 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 25 | 25 | 25 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 33 | 33 | 21 | 0 | low-sample (none) |
| RANGE_FADE | 0 | 0 | 3106 | 3106 | 2945 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 279 | 279 | 108 | 6 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1220 | 1220 | 703 | 83 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 60 | 60 | 19 | 2 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=55046): breakout_not_found=26263, basic_filters_failed=16812, move_not_fresh=8005, breakout_stale=2403, retest_proximity_failed=1238, volume_spike_missing=286, move_exhausted=31, missing_fvg_or_orderblock=8
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=47808): cls_disabled_merged_into_lsr=47808
- **EVAL::DIVERGENCE_CONTINUATION** (total=45337): cvd_divergence_failed=24167, basic_filters_failed=12766, ema_alignment_reject=3973, h1_trend_not_aligned=3264, retest_proximity_failed=914, missing_fvg_or_orderblock=253
- **EVAL::FAILED_AUCTION_RECLAIM** (total=47362): auction_not_detected=29094, basic_filters_failed=12036, regime_blocked=2677, reclaim_hold_failed=2351, tail_too_small=1147, rsi_reject=57
- **EVAL::FUNDING_EXTREME** (total=47514): funding_not_extreme=31504, basic_filters_failed=12403, ema_alignment_reject=1275, missing_funding_rate=1196, rsi_reject=790, momentum_reject=171, cvd_divergence_failed=150, missing_fvg_or_orderblock=25
- **EVAL::LIQUIDATION_REVERSAL** (total=38103): cascade_threshold_not_met=24513, basic_filters_failed=12645, cvd_divergence_failed=519, rsi_reject=363, missing_fvg_or_orderblock=55, volume_spike_missing=8
- **EVAL::MA_CROSS_TREND_SHIFT** (total=47888): no_ma_cross=34864, basic_filters_failed=12782, ma_cross_cooldown=210, ma_cross_htf_misaligned=32
- **EVAL::MEAN_REVERT** (total=46279): no_extension=36388, basic_filters_failed=9891
- **EVAL::MOVER_AVWAP_SCALP** (total=66211): no_avwap_tag=33718, basic_filters_failed=16921, no_mover_leg=9261, avwap_slope_against=2960, avwap_reclaim_no_volume=2302, no_avwap_reclaim=1035, anchor_too_recent=14
- **EVAL::MOVER_TREND_PULLBACK** (total=45070): basic_filters_failed=16858, no_reclaim=15152, mover_run_too_small=9820, no_pullback_tag=3240
- **EVAL::OPENING_RANGE_BREAKOUT** (total=47481): feature_disabled=47481
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=47804): regime_blocked=34083, breakout_not_found=9499, basic_filters_failed=2822, adx_reject=1332, ema_alignment_reject=66, rsi_reject=2
- **EVAL::QUIET_COMPRESSION_BREAK** (total=47587): compression_not_detected=21965, regime_blocked=16353, basic_filters_failed=9201, breakout_not_detected=50, volume_confirmation_failed=18
- **EVAL::RANGE_FADE** (total=47114): no_range_edge=37220, basic_filters_failed=9894
- **EVAL::SR_FLIP_RETEST** (total=47475): flip_close_not_confirmed=28705, basic_filters_failed=12018, regime_blocked=2663, h1_break_not_confirmed=1395, retest_out_of_zone=1339, long_break_volume_thin=632, reclaim_hold_failed=479, long_acceptance_not_held=97, ema_alignment_reject=83, wick_quality_failed=27, whipsaw_flip=26, missing_fvg_or_orderblock=11
- **EVAL::STANDARD** (total=35298): adx_reject=8818, basic_filters_failed=7411, momentum_reject=7368, sweeps_not_detected=3899, macd_reject=3452, ema_alignment_reject=3112, htf_poi_unanchored=1125, invalid_sl_geometry=76, rsi_reject=33, mtf_reject=4
- **EVAL::TREND_PULLBACK** (total=37708): h1_pullback_not_confirmed=11744, basic_filters_failed=6377, ema_not_tested_prev=5021, h1_trend_not_aligned=4133, ema_alignment_reject=4076, no_ema_reclaim_close=2480, body_conviction_fail=1295, rsi_reject=1151, prev_already_below_emas=661, no_prev_low_break=492, momentum_flat=87, no_prev_high_break=62, ema21_not_tagged=55, prev_already_above_emas=44, momentum_reject=19, missing_fvg_or_orderblock=11
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=55021): breakout_not_found=31975, basic_filters_failed=16811, move_not_fresh=3100, breakout_stale=1752, retest_proximity_failed=1025, volume_spike_missing=305, move_exhausted=28, missing_fvg_or_orderblock=25
- **EVAL::WHALE_MOMENTUM** (total=38119): momentum_reject=23671, recent_ticks_insufficient=11423, basic_filters_failed=3025

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=33): context_floor=21, execution:overextended=12
- **DIVERGENCE_CONTINUATION** (total=323): setup_compat:regime_VOLATILE_UNSUITABLE=280, setup_compat:regime_BREAKOUT_EXPANSION=36, execution:overextended=7
- **FAILED_AUCTION_RECLAIM** (total=638): execution:overextended=475, setup_compat:regime_STRONG_TREND=143, setup_compat:regime_VOLATILE_UNSUITABLE=20
- **FUNDING_EXTREME_SIGNAL** (total=351): execution:trigger_not_confirmed=351
- **LIQUIDATION_REVERSAL** (total=15): execution:trigger_not_confirmed=15
- **LIQUIDITY_SWEEP_REVERSAL** (total=3373): execution:overextended=1718, setup_compat:regime_STRONG_TREND=939, execution:trigger_not_confirmed=716
- **MA_CROSS_TREND_SHIFT** (total=11): execution:overextended=4, setup_compat:regime_VOLATILE_UNSUITABLE=3, execution:trigger_not_confirmed=2, setup_compat:regime_DIRTY_RANGE=2
- **MEAN_REVERT** (total=2138): setup_compat:regime_STRONG_TREND=936, execution:overextended=689, setup_compat:regime_WEAK_TREND=511, entry_quality=2
- **MOVER_AVWAP_SCALP** (total=1165): execution:overextended=865, entry_quality=201, execution:trigger_not_confirmed=99
- **MOVER_TREND_PULLBACK** (total=21326): execution:trigger_not_confirmed=10459, execution:overextended=7517, entry_quality=3350
- **POST_DISPLACEMENT_CONTINUATION** (total=9): execution:overextended=9
- **RANGE_FADE** (total=1997): setup_compat:regime_WEAK_TREND=746, setup_compat:regime_STRONG_TREND=717, execution:overextended=290, setup_compat:regime_VOLATILE_UNSUITABLE=228, setup_compat:regime_BREAKOUT_EXPANSION=16
- **TREND_PULLBACK_EMA** (total=1126): setup_compat:regime_CLEAN_RANGE=562, setup_compat:regime_DIRTY_RANGE=401, entry_quality=110, setup_compat:regime_VOLATILE_UNSUITABLE=46, execution:overextended=7
- **VOLUME_SURGE_BREAKOUT** (total=23): execution:overextended=23

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 171414 | 58.9% |
| TRENDING_DOWN | 60643 | 20.8% |
| TRENDING_UP | 38116 | 13.1% |
| VOLATILE | 16308 | 5.6% |
| QUIET | 4691 | 1.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **49**
- Average confidence gap to threshold: **11.29** (samples=49) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: TRXUSDT=23, XLMUSDT=9, ETHUSDT=6, SOLUSDT=5, SUIUSDT=3, BCHUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 12 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 34 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 243 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 439 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 181 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 4 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 9 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 5 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 223 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 336 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MEAN_REVERT | filtered | min_confidence | 22 |
| MEAN_REVERT | kept | min_confidence_pass | 21 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 273 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 6 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 334 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1958 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 34 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 7083 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 9 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 3 |
| SR_FLIP_RETEST | filtered | min_confidence | 42 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 62 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 109 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 260 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 16 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 8 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 12 | 51.95 | 64.00 | 12.05 | 21.64 | 18.04 | 20.00 | 3.88 | 21.53 |
| BREAKDOWN_SHORT | kept | 34 | 74.05 | 65.00 | -9.05 | 20.20 | 18.36 | 20.00 | 4.85 | 7.47 |
| DIVERGENCE_CONTINUATION | filtered | 243 | 53.93 | 62.79 | 8.86 | 20.80 | 19.65 | 18.03 | 2.72 | 15.03 |
| DIVERGENCE_CONTINUATION | kept | 439 | 69.88 | 65.00 | -4.88 | 21.23 | 19.55 | 18.77 | 1.83 | 0.90 |
| FAILED_AUCTION_RECLAIM | filtered | 181 | 47.22 | 63.51 | 16.29 | 22.01 | 18.10 | 20.00 | 2.57 | 16.15 |
| FAILED_AUCTION_RECLAIM | kept | 4 | 65.40 | 65.00 | -0.40 | 20.33 | 17.65 | 20.00 | 3.12 | 8.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 9 | 45.94 | 62.78 | 16.84 | 19.91 | 15.24 | 17.00 | 3.33 | 15.22 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.72 | 65.00 | -2.72 | 19.82 | 15.06 | 16.94 | 4.00 | 2.40 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 223 | 57.20 | 64.67 | 7.47 | 20.49 | 18.62 | 18.35 | 2.11 | 11.52 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 336 | 72.53 | 65.00 | -7.53 | 21.05 | 19.24 | 18.75 | 1.39 | 2.50 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 44.70 | 61.00 | 16.30 | 21.20 | 14.00 | 15.80 | 0.00 | 24.80 |
| MEAN_REVERT | filtered | 22 | 55.50 | 63.36 | 7.86 | 20.90 | 14.49 | 16.62 | 0.00 | 16.15 |
| MEAN_REVERT | kept | 21 | 70.19 | 65.00 | -5.19 | 22.09 | 14.21 | 14.88 | 0.00 | 6.36 |
| MOVER_AVWAP_SCALP | filtered | 279 | 55.73 | 64.81 | 9.08 | 19.97 | 15.61 | 15.80 | 4.06 | 19.11 |
| MOVER_AVWAP_SCALP | kept | 334 | 77.82 | 65.00 | -12.82 | 20.21 | 16.17 | 15.80 | 4.36 | 5.92 |
| MOVER_TREND_PULLBACK | filtered | 1992 | 58.56 | 64.51 | 5.95 | 20.25 | 18.43 | 15.80 | 3.75 | 15.63 |
| MOVER_TREND_PULLBACK | kept | 7083 | 75.38 | 65.00 | -10.38 | 20.17 | 18.07 | 15.80 | 4.06 | 2.80 |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 44.79 | 64.00 | 19.21 | 21.82 | 19.42 | 20.00 | 0.00 | 11.07 |
| SR_FLIP_RETEST | filtered | 42 | 60.44 | 64.76 | 4.32 | 22.36 | 20.00 | 15.39 | 1.02 | 6.20 |
| SR_FLIP_RETEST | kept | 62 | 72.18 | 65.00 | -7.18 | 19.43 | 20.00 | 17.58 | 2.29 | -1.11 |
| TREND_PULLBACK_EMA | filtered | 109 | 59.58 | 63.14 | 3.56 | 21.45 | 19.48 | 18.07 | 4.57 | 13.93 |
| TREND_PULLBACK_EMA | kept | 260 | 77.09 | 65.00 | -12.09 | 21.21 | 19.70 | 17.75 | 4.66 | 2.76 |
| VOLUME_SURGE_BREAKOUT | filtered | 16 | 52.80 | 61.50 | 8.70 | 20.44 | 14.22 | 20.00 | 3.62 | 5.02 |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 77.77 | 65.00 | -12.77 | 20.54 | 20.00 | 20.00 | 4.25 | 3.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 12 | 51.95 | 15.17 | 16.00 | 13.25 | 14.25 | 4.79 | 6.15 | 3.88 |
| BREAKDOWN_SHORT | kept | 34 | 74.05 | 20.29 | 15.88 | 13.24 | 12.06 | 5.79 | 9.41 | 4.85 |
| DIVERGENCE_CONTINUATION | filtered | 243 | 53.93 | 22.30 | 11.34 | 5.58 | 12.37 | 5.58 | 9.06 | 2.72 |
| DIVERGENCE_CONTINUATION | kept | 439 | 69.88 | 22.61 | 15.56 | 5.75 | 12.03 | 5.21 | 8.93 | 1.83 |
| FAILED_AUCTION_RECLAIM | filtered | 181 | 47.22 | 21.31 | 17.98 | 4.56 | 14.20 | 7.22 | 3.63 | 2.57 |
| FAILED_AUCTION_RECLAIM | kept | 4 | 65.40 | 25.00 | 18.00 | 8.25 | 14.25 | 7.62 | 4.65 | 3.12 |
| FUNDING_EXTREME_SIGNAL | filtered | 9 | 45.94 | 23.22 | 10.22 | 4.33 | 11.11 | 8.39 | 7.22 | 3.33 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.72 | 20.20 | 18.00 | 4.20 | 11.20 | 6.00 | 6.52 | 4.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 223 | 57.20 | 21.48 | 14.95 | 5.52 | 11.54 | 5.45 | 7.67 | 2.11 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 336 | 72.53 | 22.90 | 16.29 | 7.96 | 12.47 | 5.26 | 8.76 | 1.39 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 44.70 | 17.00 | 14.00 | 6.00 | 14.00 | 8.50 | 10.00 | 0.00 |
| MEAN_REVERT | filtered | 22 | 55.50 | 20.27 | 17.82 | 9.14 | 11.77 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 21 | 70.19 | 23.86 | 18.00 | 9.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 279 | 55.73 | 17.82 | 18.20 | 10.67 | 14.35 | 6.22 | 6.65 | 4.06 |
| MOVER_AVWAP_SCALP | kept | 334 | 77.82 | 19.04 | 18.04 | 11.13 | 14.45 | 7.18 | 9.63 | 4.36 |
| MOVER_TREND_PULLBACK | filtered | 1992 | 58.56 | 17.66 | 18.06 | 7.58 | 12.19 | 5.66 | 9.63 | 3.75 |
| MOVER_TREND_PULLBACK | kept | 7083 | 75.38 | 19.50 | 18.03 | 7.81 | 12.55 | 6.53 | 9.75 | 4.06 |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 44.79 | 19.67 | 17.00 | 9.00 | 14.00 | 6.75 | 4.45 | 0.00 |
| SR_FLIP_RETEST | filtered | 42 | 60.44 | 17.00 | 18.00 | 4.14 | 12.00 | 5.00 | 9.47 | 1.02 |
| SR_FLIP_RETEST | kept | 62 | 72.18 | 22.94 | 17.84 | 3.53 | 12.82 | 5.15 | 9.27 | 2.29 |
| TREND_PULLBACK_EMA | filtered | 109 | 59.58 | 11.59 | 18.00 | 8.23 | 14.63 | 7.10 | 9.40 | 4.57 |
| TREND_PULLBACK_EMA | kept | 260 | 77.09 | 19.57 | 18.00 | 7.51 | 14.19 | 6.89 | 9.82 | 4.66 |
| VOLUME_SURGE_BREAKOUT | filtered | 16 | 52.80 | 18.00 | 17.50 | 12.75 | 12.12 | 5.75 | 3.07 | 3.62 |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 77.77 | 18.00 | 14.50 | 13.88 | 14.00 | 6.50 | 9.65 | 4.25 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 12 | 51.95 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.33 | 0.00 | 4.00 | **5.33** |
| BREAKDOWN_SHORT | kept | 34 | 74.05 | 0.00 | 0.00 | 0.24 | 0.00 | 0.00 | 0.29 | 0.00 | 0.00 | **0.53** |
| DIVERGENCE_CONTINUATION | filtered | 243 | 53.93 | 0.00 | 0.00 | 1.17 | 0.00 | 0.00 | 0.39 | 0.00 | 0.00 | **1.56** |
| DIVERGENCE_CONTINUATION | kept | 439 | 69.88 | 0.00 | 0.00 | 0.56 | 0.00 | 0.00 | 0.29 | 0.00 | 0.00 | **0.85** |
| FAILED_AUCTION_RECLAIM | filtered | 181 | 47.22 | 0.00 | 0.00 | 0.00 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | **0.24** |
| FAILED_AUCTION_RECLAIM | kept | 4 | 65.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 9 | 45.94 | 0.00 | 0.00 | 3.56 | 0.00 | 0.00 | 1.67 | 0.00 | 0.00 | **5.23** |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.72 | 0.00 | 0.00 | 2.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.40** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 223 | 57.20 | 0.00 | 0.00 | 2.69 | 0.00 | 0.13 | 0.77 | 0.00 | 0.00 | **3.59** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 336 | 72.53 | 0.00 | 0.00 | 0.40 | 0.00 | 0.02 | 0.21 | 0.00 | 0.00 | **0.63** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 44.70 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| MEAN_REVERT | filtered | 22 | 55.50 | 0.00 | 0.00 | 0.00 | 0.00 | 11.24 | 0.00 | 0.00 | 0.00 | **11.24** |
| MEAN_REVERT | kept | 21 | 70.19 | 0.00 | 0.00 | 0.00 | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | **0.57** |
| MOVER_AVWAP_SCALP | filtered | 279 | 55.73 | 0.81 | 0.00 | 1.35 | 0.00 | 2.01 | 0.47 | 0.00 | 0.93 | **5.57** |
| MOVER_AVWAP_SCALP | kept | 334 | 77.82 | 1.52 | 0.00 | 0.85 | 0.00 | 0.13 | 0.18 | 0.00 | 0.01 | **2.69** |
| MOVER_TREND_PULLBACK | filtered | 1992 | 58.56 | 0.41 | 0.00 | 2.92 | 0.00 | 0.28 | 0.95 | 0.00 | 0.00 | **4.56** |
| MOVER_TREND_PULLBACK | kept | 7083 | 75.38 | 0.01 | 0.00 | 1.02 | 0.00 | 0.06 | 0.22 | 0.00 | 0.00 | **1.31** |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 44.79 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 9.60 | **9.60** |
| SR_FLIP_RETEST | filtered | 42 | 60.44 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 62 | 72.18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.48 | 0.00 | 0.00 | **0.48** |
| TREND_PULLBACK_EMA | filtered | 109 | 59.58 | 0.00 | 0.00 | 1.39 | 0.00 | 1.87 | 1.56 | 0.00 | 0.00 | **4.82** |
| TREND_PULLBACK_EMA | kept | 260 | 77.09 | 0.06 | 0.00 | 0.89 | 0.00 | 0.05 | 1.12 | 0.00 | 0.00 | **2.12** |
| VOLUME_SURGE_BREAKOUT | filtered | 16 | 52.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.90 | **3.90** |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 77.77 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **219888 held of 1150913 seen** across 21 strategies; 4961 cells past the sample floor; **2758 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 50976 | 604/50372/0 | 46% | -0.13 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28188 | 203/27985/0 | 45% | -0.16 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18142 | 305/17837/0 | 46% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17035 | 303/16732/0 | 40% | -0.25 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16367 | 91/16276/0 | 40% | -0.28 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 14875 | 194/14681/0 | 41% | -0.36 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10409 | 563/9846/0 | 47% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8781 | 0/0/8781 | 42% | -0.12 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.53R) | NY/QUIET/NORMAL/BTC_NEUTRAL (-0.89R) |
| SR_FLIP_RETEST | 8617 | 41/8576/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8422 | 0/0/8422 | 35% | -0.16 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.44R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8211 | 0/0/8211 | 34% | -0.42 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.03R) | ASIA/RANGE/NORMAL/BTC_NEUTRAL (-1.00R) |
| MEAN_REVERT | 6495 | 86/6409/0 | 38% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5509 | 8/5501/0 | 34% | -0.39 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5137 | 0/5137/0 | 36% | -0.22 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4748 | 6/4742/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3705 | 6/3699/0 | 50% | +0.20 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 2010 | 0/0/2010 | 51% | -0.10 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/MARKDOWN/CASCADE/BTC_FALLING (-0.74R) |
| BREAKDOWN_SHORT | 1157 | 118/1039/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 310 | 48/262/0 | 45% | -0.16 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 198 | 14/184/0 | 66% | +0.34 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 583 | 29% / -0.50R | 583 | 52% / -0.09R | +0.42 | **ATR** |
| TREND_PULLBACK_EMA | 1773 | 39% / -0.35R | 1773 | 51% / -0.08R | +0.27 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2479 | 45% / -0.33R | 2479 | 58% / -0.10R | +0.23 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| SR_FLIP_RETEST | 1016 | 48% / -0.26R | 1016 | 53% / -0.12R | +0.13 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 299 | 38% / -0.14R | 299 | 48% / -0.02R | +0.12 | **ATR** |
| MA_CROSS_TREND_SHIFT | 100 | 49% / -0.11R | 100 | 54% / +0.01R | +0.12 | **ATR** |
| BREAKDOWN_SHORT | 96 | 40% / -0.18R | 96 | 44% / -0.07R | +0.11 | **ATR** |
| WHALE_MOMENTUM | 537 | 47% / -0.28R | 537 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3348 | 47% / -0.14R | 3348 | 53% / -0.03R | +0.11 | **ATR** |
| MOVER_TREND_PULLBACK | 9863 | 49% / -0.11R | 9863 | 55% / -0.02R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2017 | 42% / -0.21R | 2017 | 44% / -0.13R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2551 | 48% / -0.12R | 2551 | 53% / -0.06R | +0.07 | **ATR** |
| RANGE_FADE | 211 | 44% / +0.05R | 211 | 50% / +0.10R | +0.04 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1897 | 49% / -0.07R | 1897 | 49% / -0.07R | +0.01 | **ATR** |
| MEAN_REVERT | 605 | 46% / -0.17R | 605 | 45% / -0.17R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12944 | 29% | -0.22R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3348 | 51% | -0.02R | 251 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 188 | 48% | -0.03R | 84 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2241 | 34% / -0.15R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2864 | 40% / -0.11R | +0.90 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3995 | 36% / -0.16R | +0.68 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11970 | 38% / -0.06R | +0.48 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2933 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 193 | 34% / -0.27R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1839 | 37% / -0.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1701 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 447 | 34% / -0.15R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 711 | 32% / -0.32R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 492 | 48% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 158 | 44% / +0.06R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 150 | 46% / +0.05R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 855 | 35% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 150 | 33% / +0.12R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 56 | 54% / +0.34R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **1** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 33/6) (sustained 33 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 7831427 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 30 arms current, none stalled; covering 2032/2032 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 8m ago | 0 |
| atr_trail_live_arms | ok | 62 arms current, none stalled; covering 1036/1036 signals (100%) | 0 |
| auto_dispatch | ok | 8 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=8. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 361/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 44758.80 | 0 |
| candle_coverage | ok | 105/105 symbols with ≥20 15m candles, 105/105 updated within 45m [fresh=105; 75 Tier-1 futures + 30 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1369 dup bars, 0 undedupable; ws 0 out-of-order, 136 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 66 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +70 / upstream +23 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1771/1790 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 4 promoted today, nothing refused | 0 |
| dark_resolution | violating | 12 of 183 open dark rows are not being advanced (worst: SKYAIUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 33/120) | 33 |
| dark_sar_arms | ok | no open arms; covering 1739/1758 signals (99%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 1205137 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 33/6) | 33 |
| emission_controller | ok | last cycle 804s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=162, MOVER_AVWAP_SCALP=212, MOVER_TREND_PULLBACK=5547, RANGE_FADE=35, TREND_PULLBACK_EMA=44), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 1444 evaluated, 527 suppressed, 917 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,309 reads/day of 50,000 [engine 1,309, signing 0]; top site kill_switch.global_doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 0 incomplete, 3 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +22 / upstream +412 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 5619 frozen value(s) avoided; 31651 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6409 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | violating | upstream +412 but output +0 (streak 1/72) | 1 |
| mover_admission_metadata | ok | 961 symbols known, 252 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 30 held, 30 with scan counts, 28 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 3 locked / 3 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2244 rows held, 4161386 evicted (sampled: execution:trigger_not_confirmed 282/1442243, execution:overextended 282/1264420, setup_compat:regime_STRONG_TREND 282/743060) | 0 |
| price_action_lane | ok | 104738 evaluated, 93 emitted; layer1 93 stamped / 0 blind; cooldown=9951, delta_opposed=10343, no_footprint=47201, no_opposing_target=289, no_sweep=27336, rr_below_floor=9525 | 0 |
| promoted_pair_integrity | ok | 30/30 promoted pairs present in universe | 0 |
| range_fade_emission | ok | backlog 50 detections since last progress | 0 |
| range_fade_path | ok | output +4 / upstream +412 | 0 |
| sar_alignment_crosscheck | ok | 35/2814 disagreed (1.2%) | 0 |
| sar_exit_shadow | ok | output +8 / upstream +412 | 0 |
| sar_hold_arm | ok | 1814 held arms settled, 186 unscored, 61 still walking (48 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 31/129 unfetchable (24%); top cause: gap or duplicate bar in the 15m window; symbols: CKBUSDT, COMPUSDT, DASHUSDT, DOTUSDT, ETCUSDT +9 more | 0 |
| sar_live_arms | ok | 61 arms current, none stalled; covering 1037/1037 signals (100%) | 0 |
| sar_refresh_budget | ok | 2 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 1 resolved, 97 still mid-window | 0 |
| scan_cycle | ok | last 57.62s, worst 182.54s over 1027 lifetime cycles; lifetime 35 over 60s, 4 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 0.41s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 32127 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 3m ago | 0 |
| snapshot_writer | ok | last cycle 23s ago (32.08s to run, worst 114.0s), 132 overrun(s) of 827 cycles, TTL 900s; slowest desk=19.11s, signals=0.16s, data_intake=0.05s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +30 / upstream +412 | 0 |
| structural_snap | ok | 6000/6000 measured, 37 blind, 0 levels moved (refusals: redetect_cooldown=68) | 0 |
| structural_veto_lane | ok | 217 stamped; 0 with no readable level book, 2 with clear air ahead, 159 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +412 / upstream +23 | 0 |
| tuned_variants | ok | seen=1115 stamped=204 skipped=907, residue 4 (atr_arm_uncomputable=4) | 0 |
| unlock_shorts | ok | 12 open, 46 scheduled, calendar 1.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1837597`
- `Path funnel` emissions: `30`
- `Regime distribution` emissions: `30`
- `QUIET_SCALP_BLOCK` events: `49`
- `confidence_gate` events: `11727`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **88**
- Total REST-fallback activations: **17**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 17 | 10367 | 49195 | 57870 | 0 |
| futures_aggtrade | 70 | 9357 | 39812 | 47002 | 0 |
| futures_mover | 1 | 8319 | 8319 | 8319 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 17 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=202268] state[populated=202268] buckets[many=202252, some=16] sources[none] quality[none]
- funding_rate: presence[absent=43770, present=158498] state[empty=43770, populated=158498] buckets[few=158498, none=43770] sources[none] quality[none]
- liquidation_clusters: presence[absent=98201, present=104067] state[empty=98201, populated=104067] buckets[few=72052, none=98201, some=32015] sources[none] quality[none]
- oi_snapshot: presence[absent=42157, present=160111] state[empty=42157, populated=160111] buckets[many=160111, none=42157] sources[none] quality[none]
- order_book: presence[absent=87778, present=114490] state[populated=114490, unavailable=87778] buckets[few=114490, none=87778] sources[book_ticker=114490, unavailable=87778] quality[none=87778, top_of_book_only=114490]
- orderblocks: presence[absent=202268] state[empty=202268] buckets[none=202268] sources[measured_dark=202268] quality[none]
- recent_ticks: presence[present=202268] state[populated=202268] buckets[many=202268] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.398434400558472` sec
- Median create→first breach: `3531.853980064392` sec
- Median create→terminal: `3531.854045033455` sec
- Median first breach→terminal: `0.00013339519500732422` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 3.8}, "under_180s": {"count": 2, "pct": 3.8}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 2, "pct": 3.8}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 4 | 4 | 1.2541204650662017 | 2.048470012284402 | 0.6498520987964742 | 0 | 4 |
| DIVERGENCE_CONTINUATION | 9 | 9 | 1.3370249812486836 | 1.991954911140403 | 0.6089634120844655 | 0 | 9 |
| FAILED_AUCTION_RECLAIM | 3 | 3 | 2.3678172016048213 | 2.6607142857142776 | 0.8899178744286604 | 0 | 3 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 1.8285309278350352 | 3.0 | 0.609510309278345 | 0 | 1 |
| MEAN_REVERT | 1 | 1 | 1.3168984407922322 | 1.9876387133024274 | 0.6625441696113014 | 0 | 1 |
| MOVER_AVWAP_SCALP | 2 | 2 | 3.4251989212960865 | 2.9983499999999985 | 1.1421692593447508 | 1 | 1 |
| MOVER_TREND_PULLBACK | 31 | 31 | 4.271596195052106 | 3.0 | 1.423865398350702 | 27 | 4 |
| QUIET_COMPRESSION_BREAK | 1 | 1 | 1.2815911639858588 | 1.4385610692449837 | 0.8908840864562606 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 4 | 3.0748450424852845 | 2.837347276822034 | 1 | 0 | 0 | 1 | 0 | 2 |
| DIVERGENCE_CONTINUATION | 9 | 2.833751150318918 | 2.584987592422185 | 2 | 2 | 2 | 1 | 0 | 6 |
| FAILED_AUCTION_RECLAIM | 3 | 3.486643485939796 | 3.551726429287863 | 1 | 0 | 0 | 2 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 4.90979381443299 | 5.089492268041244 | 1 | 1 | 0 | 0 | 0 | 0 |
| MEAN_REVERT | 1 | 1.944444444444432 | 1.9792499999999922 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 2 | 4.394696570453225 | 3.7833447043089223 | 0 | 0 | 0 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 31 | 6.500701262272085 | 4.0294800000000155 | 3 | 1 | 1 | 27 | 4 | 1 |
| QUIET_COMPRESSION_BREAK | 1 | 3.7455848322662106 | 1.922386745978798 | 0 | 0 | 0 | 1 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 4 | 4 | 75.0 | 0.0 | 75.0 | 0.0 | 2.2343 | 7982.345623016357 | 7982.984859466553 |
| DIVERGENCE_CONTINUATION | 9 | 9 | 33.3 | 0.0 | 33.3 | 0.0 | 0.9943 | 4012.4358410835266 | 4013.1109461784363 |
| FAILED_AUCTION_RECLAIM | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.4399 | 8031.833234071732 | 8031.833303928375 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 5.0895 | 1434.5536091327667 | 1435.1917629241943 |
| MEAN_REVERT | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3550.221956014633 | 3550.222044944763 |
| MOVER_AVWAP_SCALP | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.8119 | 1922.1077513694763 | 1922.7269948720932 |
| MOVER_TREND_PULLBACK | 31 | 31 | 38.7 | 32.3 | 38.7 | 0.0 | 1.3455 | 2714.7585270404816 | 2714.758658885956 |
| QUIET_COMPRESSION_BREAK | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 60685.94504785538 | 60685.94518280029 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 279 | 6 | 108 | 0.0 | 0.0 | None | None | 171 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1220 | 83 | 703 | 0.0 | 0.0 | None | None | 517 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `184`
- Gating Δ: `10200`
- No-generation Δ: `189740`
- Fast failures Δ: `0`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 3.3831, "current_avg_pnl": 2.2343, "current_win_rate": 75.0, "previous_avg_pnl": -1.1488, "previous_win_rate": 0.0, "win_rate_delta": 75.0}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -0.3325, "current_avg_pnl": 0.9943, "current_win_rate": 33.3, "previous_avg_pnl": 1.3268, "previous_win_rate": 40.0, "win_rate_delta": -6.7}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -0.9317, "current_avg_pnl": -1.4399, "current_win_rate": 0.0, "previous_avg_pnl": -0.5082, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 6.5733, "current_avg_pnl": 5.0895, "current_win_rate": 100.0, "previous_avg_pnl": -1.4838, "previous_win_rate": 0.0, "win_rate_delta": 100.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 1.422, "current_avg_pnl": 1.3455, "current_win_rate": 38.7, "previous_avg_pnl": -0.0765, "previous_win_rate": 30.8, "win_rate_delta": 7.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -2.8893, "current_avg_pnl": 0.0, "current_win_rate": 0.0, "previous_avg_pnl": 2.8893, "previous_win_rate": 66.7, "win_rate_delta": -66.7}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 3, "geometry_changed_delta": 0, "geometry_preserved_delta": 83, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 37, "geometry_changed_delta": 0, "geometry_preserved_delta": -1, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -4488.38, "median_terminal_delta_sec": -4488.38, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **BREAKDOWN_SHORT**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
