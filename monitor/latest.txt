# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `15` sec (warning=False)
- Latest performance record age: `2577` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 41 | 41 | 30 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 4017 | 4017 | 3505 | 18 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 51371 | 51375 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 46283 | 46283 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 46059 | 44785 | 1490 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 46308 | 45237 | 1141 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 46521 | 46418 | 119 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 40668 | 40678 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 46385 | 46412 | 3 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 46418 | 45399 | 1357 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 53647 | 57505 | 479 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 51389 | 46726 | 6880 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 46266 | 46266 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 46287 | 46288 | 14 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 46048 | 46033 | 24 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 46760 | 46049 | 892 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 45779 | 45861 | 168 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 39968 | 37801 | 2362 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 40169 | 39822 | 392 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 51340 | 51353 | 13 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 40681 | 40682 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2786 | 2786 | 2091 | 22 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 459 | 459 | 171 | 1 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 9710 | 9710 | 8922 | 61 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 4 | 4 | 1 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 3098 | 3098 | 1956 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1095 | 1095 | 319 | 41 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 16315 | 16315 | 8892 | 311 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 23 | 23 | 18 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 54 | 54 | 5 | 9 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 1861 | 1861 | 1506 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 480 | 480 | 224 | 11 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1197 | 1197 | 861 | 46 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 44 | 44 | 2 | 7 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=51375): breakout_not_found=29253, basic_filters_failed=13023, move_not_fresh=5845, breakout_stale=2284, retest_proximity_failed=769, volume_spike_missing=156, move_exhausted=40, missing_fvg_or_orderblock=5
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=46283): cls_disabled_merged_into_lsr=46283
- **EVAL::DIVERGENCE_CONTINUATION** (total=44785): cvd_divergence_failed=18481, h1_trend_not_aligned=12206, basic_filters_failed=10212, ema_alignment_reject=3376, retest_proximity_failed=382, missing_fvg_or_orderblock=128
- **EVAL::FAILED_AUCTION_RECLAIM** (total=45237): auction_not_detected=28454, basic_filters_failed=10067, reclaim_hold_failed=3024, tail_too_small=2340, regime_blocked=1297, rsi_reject=55
- **EVAL::FUNDING_EXTREME** (total=46418): funding_not_extreme=32370, basic_filters_failed=9436, missing_funding_rate=3029, ema_alignment_reject=932, rsi_reject=432, cvd_divergence_failed=119, momentum_reject=74, missing_fvg_or_orderblock=26
- **EVAL::LIQUIDATION_REVERSAL** (total=40678): cascade_threshold_not_met=30095, basic_filters_failed=10108, cvd_divergence_failed=260, rsi_reject=203, missing_fvg_or_orderblock=9, volume_spike_missing=3
- **EVAL::MA_CROSS_TREND_SHIFT** (total=46412): no_ma_cross=35405, basic_filters_failed=10236, ma_cross_cooldown=428, ma_cross_htf_misaligned=343
- **EVAL::MEAN_REVERT** (total=45399): no_extension=37273, basic_filters_failed=8126
- **EVAL::MOVER_AVWAP_SCALP** (total=57505): no_avwap_tag=21438, no_mover_leg=14450, basic_filters_failed=13139, avwap_slope_against=5147, avwap_reclaim_no_volume=1736, no_avwap_reclaim=1528, anchor_too_recent=67
- **EVAL::MOVER_TREND_PULLBACK** (total=46726): mover_run_too_small=22434, basic_filters_failed=13082, no_reclaim=9301, no_pullback_tag=1909
- **EVAL::OPENING_RANGE_BREAKOUT** (total=46266): feature_disabled=46266
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=46288): regime_blocked=27615, breakout_not_found=13169, basic_filters_failed=3393, adx_reject=2012, ema_alignment_reject=99
- **EVAL::QUIET_COMPRESSION_BREAK** (total=46033): regime_blocked=19858, compression_not_detected=18568, basic_filters_failed=6658, breakout_not_detected=868, volume_confirmation_failed=77, rsi_reject=4
- **EVAL::RANGE_FADE** (total=46049): no_range_edge=37921, basic_filters_failed=8128
- **EVAL::SR_FLIP_RETEST** (total=45861): flip_close_not_confirmed=29380, basic_filters_failed=10046, long_break_volume_thin=1962, retest_out_of_zone=1594, regime_blocked=1289, h1_break_not_confirmed=751, reclaim_hold_failed=556, long_acceptance_not_held=98, ema_alignment_reject=78, wick_quality_failed=65, whipsaw_flip=36, missing_fvg_or_orderblock=6
- **EVAL::STANDARD** (total=37801): momentum_reject=11877, adx_reject=8924, basic_filters_failed=6294, sweeps_not_detected=3939, macd_reject=3255, ema_alignment_reject=2885, htf_poi_unanchored=535, mtf_reject=35, rsi_reject=33, invalid_sl_geometry=24
- **EVAL::TREND_PULLBACK** (total=39822): h1_trend_not_aligned=14533, ema_alignment_reject=6947, basic_filters_failed=4984, h1_pullback_not_confirmed=4298, ema_not_tested_prev=2958, no_ema_reclaim_close=2615, body_conviction_fail=1410, rsi_reject=1011, prev_already_below_emas=349, no_prev_low_break=261, prev_already_above_emas=155, no_prev_high_break=146, momentum_flat=75, ema21_not_tagged=38, momentum_reject=26, missing_fvg_or_orderblock=16
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=51353): breakout_not_found=30067, basic_filters_failed=13019, move_not_fresh=5223, breakout_stale=2104, retest_proximity_failed=698, volume_spike_missing=176, move_exhausted=50, missing_fvg_or_orderblock=16
- **EVAL::WHALE_MOMENTUM** (total=40682): momentum_reject=30455, recent_ticks_insufficient=6865, basic_filters_failed=3362

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=29): execution:overextended=21, context_floor=8
- **DIVERGENCE_CONTINUATION** (total=72): setup_compat:regime_VOLATILE_UNSUITABLE=46, setup_compat:regime_BREAKOUT_EXPANSION=16, execution:overextended=10
- **FAILED_AUCTION_RECLAIM** (total=1026): setup_compat:regime_STRONG_TREND=543, execution:overextended=483
- **FUNDING_EXTREME_SIGNAL** (total=385): execution:trigger_not_confirmed=385
- **LIQUIDITY_SWEEP_REVERSAL** (total=2305): setup_compat:regime_STRONG_TREND=853, execution:overextended=739, execution:trigger_not_confirmed=713
- **MA_CROSS_TREND_SHIFT** (total=2): execution:overextended=2
- **MEAN_REVERT** (total=2022): setup_compat:regime_STRONG_TREND=1125, setup_compat:regime_WEAK_TREND=692, execution:overextended=204, entry_quality=1
- **MOVER_AVWAP_SCALP** (total=648): execution:overextended=425, execution:trigger_not_confirmed=129, entry_quality=94
- **MOVER_TREND_PULLBACK** (total=8966): execution:trigger_not_confirmed=4813, execution:overextended=2853, entry_quality=1300
- **RANGE_FADE** (total=1382): setup_compat:regime_STRONG_TREND=700, setup_compat:regime_WEAK_TREND=349, execution:overextended=207, setup_compat:regime_VOLATILE_UNSUITABLE=124, context_edge=2
- **TREND_PULLBACK_EMA** (total=1086): setup_compat:regime_CLEAN_RANGE=623, setup_compat:regime_DIRTY_RANGE=358, entry_quality=84, setup_compat:regime_VOLATILE_UNSUITABLE=21

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 112134 | 44.3% |
| TRENDING_DOWN | 52035 | 20.6% |
| TRENDING_UP | 50555 | 20.0% |
| QUIET | 28771 | 11.4% |
| VOLATILE | 9708 | 3.8% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **87**
- Average confidence gap to threshold: **11.57** (samples=87) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ICNTUSDT=30, TRXUSDT=7, SOLUSDT=5, NEARUSDT=5, MEMEUSDT=4, TRUMPUSDT=4, 1000PEPEUSDT=4, AAVEUSDT=3, BNBUSDT=3, ATUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 3 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 44 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 3 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 173 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 179 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 8 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 102 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 35 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 1 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 60 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 11 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 185 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 2 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 165 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 257 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 734 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 45 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2575 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 5 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 11 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 8 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 10 |
| SR_FLIP_RETEST | filtered | min_confidence | 45 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 6 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 33 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 21 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 5 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 156 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 30 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 9 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 77.07 | 65.00 | -12.07 | 20.97 | 18.47 | 20.00 | 4.50 | 4.00 |
| DIVERGENCE_CONTINUATION | filtered | 47 | 54.66 | 63.57 | 8.91 | 20.38 | 19.57 | 17.66 | 0.49 | 11.19 |
| DIVERGENCE_CONTINUATION | kept | 173 | 70.34 | 65.00 | -5.34 | 19.56 | 19.63 | 18.39 | 1.06 | 0.29 |
| FAILED_AUCTION_RECLAIM | filtered | 187 | 55.02 | 63.85 | 8.83 | 21.34 | 19.49 | 20.00 | 2.53 | 8.72 |
| FAILED_AUCTION_RECLAIM | kept | 102 | 71.19 | 65.00 | -6.19 | 20.72 | 18.62 | 20.00 | 4.07 | 1.24 |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 49.14 | 62.28 | 13.14 | 20.32 | 15.69 | 17.22 | 2.86 | 6.03 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 73.30 | 65.00 | -8.30 | 21.10 | 14.00 | 17.40 | 7.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 58.64 | 65.00 | 6.36 | 19.45 | 18.83 | 18.32 | 1.80 | 9.79 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 185 | 69.63 | 65.00 | -4.63 | 20.47 | 18.18 | 18.05 | 2.30 | 0.48 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 47.75 | 61.00 | 13.25 | 21.60 | 19.05 | 15.80 | 0.00 | 18.40 |
| MEAN_REVERT | kept | 2 | 71.20 | 65.00 | -6.20 | 20.25 | 15.60 | 15.00 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 168 | 57.59 | 63.63 | 6.04 | 20.48 | 16.18 | 15.80 | 3.39 | 8.51 |
| MOVER_AVWAP_SCALP | kept | 257 | 80.42 | 65.00 | -15.42 | 20.80 | 16.29 | 15.80 | 4.75 | 1.13 |
| MOVER_TREND_PULLBACK | filtered | 779 | 55.63 | 64.77 | 9.14 | 20.22 | 18.82 | 15.80 | 3.72 | 9.35 |
| MOVER_TREND_PULLBACK | kept | 2575 | 76.13 | 65.00 | -11.13 | 20.25 | 18.44 | 15.80 | 4.17 | 0.81 |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 65.00 | -16.30 | 21.20 | 20.00 | 16.80 | 5.10 | 6.00 |
| QUIET_COMPRESSION_BREAK | filtered | 19 | 58.66 | 65.00 | 6.34 | 19.73 | 18.49 | 20.00 | 0.00 | 6.66 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.83 | 65.00 | -7.83 | 20.87 | 18.54 | 20.00 | 0.00 | 0.35 |
| SR_FLIP_RETEST | filtered | 51 | 52.46 | 65.00 | 12.54 | 20.93 | 20.00 | 17.68 | 1.75 | 17.23 |
| SR_FLIP_RETEST | kept | 33 | 73.18 | 65.00 | -8.18 | 21.22 | 20.00 | 15.80 | 2.45 | 0.74 |
| TREND_PULLBACK_EMA | filtered | 26 | 61.22 | 64.54 | 3.32 | 19.74 | 19.68 | 18.19 | 4.50 | 14.49 |
| TREND_PULLBACK_EMA | kept | 156 | 79.66 | 65.00 | -14.66 | 21.08 | 19.81 | 18.64 | 4.87 | -0.85 |
| VOLUME_SURGE_BREAKOUT | filtered | 30 | 56.12 | 63.67 | 7.55 | 20.64 | 17.97 | 20.00 | 3.87 | 3.48 |
| VOLUME_SURGE_BREAKOUT | kept | 9 | 71.92 | 65.00 | -6.92 | 20.40 | 17.92 | 20.00 | 4.72 | 5.04 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 77.07 | 19.67 | 16.67 | 14.00 | 13.00 | 5.00 | 8.23 | 4.50 |
| DIVERGENCE_CONTINUATION | filtered | 47 | 54.66 | 22.28 | 13.96 | 5.49 | 12.96 | 5.77 | 8.41 | 0.49 |
| DIVERGENCE_CONTINUATION | kept | 173 | 70.34 | 22.60 | 17.65 | 4.08 | 12.21 | 5.18 | 8.83 | 1.06 |
| FAILED_AUCTION_RECLAIM | filtered | 187 | 55.02 | 20.85 | 16.87 | 4.83 | 12.99 | 6.68 | 4.37 | 2.53 |
| FAILED_AUCTION_RECLAIM | kept | 102 | 71.19 | 22.33 | 17.37 | 3.97 | 12.72 | 6.24 | 6.04 | 4.07 |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 49.14 | 24.33 | 12.72 | 5.17 | 13.14 | 7.79 | 4.16 | 2.86 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 73.30 | 25.00 | 8.00 | 6.00 | 9.00 | 10.00 | 8.30 | 7.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 58.64 | 20.69 | 15.46 | 6.38 | 12.32 | 5.90 | 5.86 | 1.80 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 185 | 69.63 | 23.64 | 14.39 | 4.72 | 12.83 | 5.88 | 6.36 | 2.30 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 47.75 | 25.00 | 14.00 | 3.00 | 17.00 | 5.00 | 9.65 | 0.00 |
| MEAN_REVERT | kept | 2 | 71.20 | 25.00 | 18.00 | 6.00 | 11.50 | 5.00 | 5.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 168 | 57.59 | 18.06 | 18.00 | 11.57 | 13.98 | 6.65 | 4.99 | 3.39 |
| MOVER_AVWAP_SCALP | kept | 257 | 80.42 | 20.77 | 18.00 | 10.87 | 13.47 | 6.73 | 8.34 | 4.75 |
| MOVER_TREND_PULLBACK | filtered | 779 | 55.63 | 17.90 | 18.02 | 7.80 | 12.07 | 6.15 | 8.72 | 3.72 |
| MOVER_TREND_PULLBACK | kept | 2575 | 76.13 | 18.89 | 18.03 | 7.78 | 13.12 | 6.26 | 8.93 | 4.17 |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 20.20 | 18.00 | 15.00 | 14.00 | 5.00 | 10.00 | 5.10 |
| QUIET_COMPRESSION_BREAK | filtered | 19 | 58.66 | 17.00 | 15.68 | 13.74 | 14.00 | 7.82 | 5.76 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.83 | 17.80 | 16.00 | 11.40 | 14.30 | 6.15 | 8.48 | 0.00 |
| SR_FLIP_RETEST | filtered | 51 | 52.46 | 20.14 | 16.82 | 4.76 | 14.12 | 5.18 | 6.94 | 1.75 |
| SR_FLIP_RETEST | kept | 33 | 73.18 | 23.30 | 18.00 | 4.00 | 13.27 | 5.36 | 8.35 | 2.45 |
| TREND_PULLBACK_EMA | filtered | 26 | 61.22 | 19.77 | 18.23 | 8.02 | 14.35 | 5.19 | 9.11 | 4.50 |
| TREND_PULLBACK_EMA | kept | 156 | 79.66 | 19.40 | 18.00 | 7.74 | 14.33 | 6.87 | 9.25 | 4.87 |
| VOLUME_SURGE_BREAKOUT | filtered | 30 | 56.12 | 19.93 | 16.53 | 12.70 | 13.70 | 5.00 | 2.87 | 3.87 |
| VOLUME_SURGE_BREAKOUT | kept | 9 | 71.92 | 20.56 | 16.22 | 13.00 | 14.33 | 5.33 | 7.81 | 4.72 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 77.07 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.00 | **2.00** |
| DIVERGENCE_CONTINUATION | filtered | 47 | 54.66 | 0.00 | 0.00 | 1.77 | 0.00 | 0.00 | 0.26 | 0.00 | 0.00 | **2.03** |
| DIVERGENCE_CONTINUATION | kept | 173 | 70.34 | 0.00 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.03** |
| FAILED_AUCTION_RECLAIM | filtered | 187 | 55.02 | 0.00 | 0.00 | 0.24 | 0.00 | 0.90 | 0.00 | 0.00 | 0.00 | **1.14** |
| FAILED_AUCTION_RECLAIM | kept | 102 | 71.19 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 49.14 | 0.00 | 0.00 | 2.44 | 0.00 | 0.33 | 0.00 | 0.00 | 0.00 | **2.77** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 73.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 71 | 58.64 | 0.00 | 0.00 | 1.58 | 0.00 | 2.33 | 0.08 | 0.00 | 0.00 | **3.99** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 185 | 69.63 | 0.00 | 0.00 | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 | **0.06** |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 47.75 | 0.00 | 0.00 | 8.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.40** |
| MEAN_REVERT | kept | 2 | 71.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 168 | 57.59 | 0.36 | 0.00 | 0.20 | 0.00 | 3.93 | 0.00 | 0.00 | 1.86 | **6.35** |
| MOVER_AVWAP_SCALP | kept | 257 | 80.42 | 0.00 | 0.00 | 0.56 | 0.00 | 0.17 | 0.00 | 0.00 | 0.11 | **0.84** |
| MOVER_TREND_PULLBACK | filtered | 779 | 55.63 | 0.00 | 0.00 | 3.63 | 0.00 | 0.81 | 0.00 | 0.00 | 0.02 | **4.46** |
| MOVER_TREND_PULLBACK | kept | 2575 | 76.13 | 0.00 | 0.00 | 0.27 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 | **0.32** |
| POST_DISPLACEMENT_CONTINUATION | kept | 5 | 81.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 19 | 58.66 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.98 | **3.98** |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.83 | 0.00 | 0.00 | 0.00 | 0.00 | 0.43 | 0.00 | 0.00 | 0.00 | **0.43** |
| SR_FLIP_RETEST | filtered | 51 | 52.46 | 0.00 | 0.00 | 0.00 | 0.00 | 4.42 | 0.00 | 0.00 | 0.00 | **4.42** |
| SR_FLIP_RETEST | kept | 33 | 73.18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 26 | 61.22 | 0.00 | 0.00 | 3.05 | 0.00 | 4.98 | 0.00 | 0.00 | 0.00 | **8.03** |
| TREND_PULLBACK_EMA | kept | 156 | 79.66 | 0.00 | 0.00 | 0.05 | 0.00 | 0.08 | 0.00 | 0.00 | 0.00 | **0.13** |
| VOLUME_SURGE_BREAKOUT | filtered | 30 | 56.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.08 | **1.08** |
| VOLUME_SURGE_BREAKOUT | kept | 9 | 71.92 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | **0.80** |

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
- Outcomes recorded: **232123 held of 1276448 seen** across 21 strategies; 5252 cells past the sample floor; **2957 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51812 | 705/51107/0 | 46% | -0.13 | LONDON/MARKUP/NORMAL/BTC_FALLING/MAJOR (+1.14R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 29227 | 249/28978/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19398 | 323/19075/0 | 47% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18448 | 436/18012/0 | 39% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 17053 | 114/16939/0 | 41% | -0.25 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 16116 | 261/15855/0 | 42% | -0.32 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10954 | 675/10279/0 | 47% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SR_FLIP_RETEST | 9191 | 47/9144/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_MEAN_REVERT | 9053 | 0/0/9053 | 41% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.89R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SHADOW_RANGE_FADE | 8740 | 0/0/8740 | 35% | -0.15 | ASIA/MARKUP/COMPRESSED/BTC_RISING (+0.44R) | LONDON/QUIET/EXPANDED/BTC_RISING (-1.13R) |
| SHADOW_FUNDING_FADE | 8600 | 0/0/8600 | 35% | -0.39 | OVERLAP/MARKDOWN/COMPRESSED/BTC_RISING (+0.10R) | OFF_HOURS/QUIET/COMPRESSED/BTC_FALLING (-0.93R) |
| MEAN_REVERT | 7024 | 101/6923/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.45R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6258 | 12/6246/0 | 32% | -0.43 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5787 | 8/5779/0 | 46% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5628 | 0/5628/0 | 34% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/CASCADE/BTC_NEUTRAL/MIDCAP (-1.19R) |
| RANGE_FADE | 3956 | 6/3950/0 | 47% | +0.11 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2214 | 0/0/2214 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.16R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.83R) |
| BREAKDOWN_SHORT | 1438 | 160/1278/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 634 | 0/634/0 | 32% | -0.36 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 352 | 60/292/0 | 44% | -0.20 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.75R (n=21, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 707 | 30% / -0.49R | 707 | 52% / -0.09R | +0.40 | **ATR** |
| LIQUIDATION_REVERSAL | 47 | 23% / -0.68R | 47 | 43% / -0.41R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1908 | 40% / -0.34R | 1908 | 52% / -0.07R | +0.26 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2871 | 47% / -0.30R | 2871 | 59% / -0.09R | +0.21 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 346 | 36% / -0.18R | 346 | 47% / -0.03R | +0.15 | **ATR** |
| SR_FLIP_RETEST | 1139 | 48% / -0.26R | 1139 | 53% / -0.12R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 112 | 48% / -0.11R | 112 | 54% / +0.00R | +0.11 | **ATR** |
| WHALE_MOMENTUM | 716 | 48% / -0.27R | 716 | 51% / -0.16R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 134 | 43% / -0.12R | 134 | 48% / -0.01R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3623 | 48% / -0.13R | 3623 | 54% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10226 | 50% / -0.10R | 10226 | 55% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2295 | 42% / -0.20R | 2295 | 44% / -0.13R | +0.07 | **ATR** |
| RANGE_FADE | 237 | 42% / -0.02R | 237 | 49% / +0.05R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2815 | 48% / -0.11R | 2815 | 53% / -0.05R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 2042 | 49% / -0.08R | 2042 | 49% / -0.07R | +0.00 | **ATR** |
| MEAN_REVERT | 664 | 45% / -0.18R | 664 | 44% / -0.18R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13215 | 29% | -0.17R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3623 | 52% | -0.02R | 256 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 222 | 46% | -0.04R | 94 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2430 | 34% / -0.16R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3314 | 41% / -0.12R | +0.89 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4303 | 37% / -0.15R | +0.69 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12336 | 38% / -0.01R | +0.52 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3209 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 245 | 33% / -0.34R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1976 | 37% / -0.13R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1962 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 521 | 33% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 848 | 32% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 546 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 213 | 43% / +0.08R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 174 | 44% / -0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 969 | 36% / -0.25R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 171 | 32% / +0.15R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 62 | 34% / -0.64R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 160/6) (sustained 160 cycles)
- **ALERT** `range_fade_emission` — 1644 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3950, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 144/6) (sustained 144 cycles)
- **ALERT** `tuned_variants` — 111 non-stamps — atr_arm_uncomputable=111 (seen=2985 stamped=599 skipped=2275) (streak 127/6) (sustained 127 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 41 fed / 0 quiet / 0 never delivered of 41 subscribed; 18701757 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 32 arms current, none stalled; covering 2083/2083 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 136h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 65 arms current, none stalled; covering 1085/1085 signals (100%) | 0 |
| auto_dispatch | ok | 56 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=56. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 188/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 43915.40 | 0 |
| candle_coverage | ok | 85/85 symbols with ≥20 15m candles, 85/85 updated within 45m [fresh=85; 73 Tier-1 futures + 12 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 431 dup bars, 0 undedupable; ws 0 out-of-order, 179 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +58 / upstream +16 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1446/1465 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 11 promoted today, nothing refused | 0 |
| dark_resolution | violating | 14 of 126 open dark rows are not being advanced (worst: TOWNSUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 64/120) | 64 |
| dark_sar_arms | ok | no open arms; covering 1442/1461 signals (99%) | 0 |
| depth_feed | ok | 41/41 books fresh (stale 0, never 0, thin 0); 6628331 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 160/6) | 160 |
| emission_controller | ok | last cycle 2s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=633, MOVER_AVWAP_SCALP=537, MOVER_TREND_PULLBACK=4193, RANGE_FADE=409, TREND_PULLBACK_EMA=228), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 4304 evaluated, 1490 suppressed, 1965 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,307 reads/day of 50,000 [engine 1,307, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 4920 sealed bars over 41 symbols; 1718 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +7 / upstream +377 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 62496 frozen value(s) avoided; 263186 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6923 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +43 / upstream +377 | 0 |
| mover_admission_metadata | ok | 968 symbols known, 259 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 12 held, 11 with scan counts, 12 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 7 locked / 7 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2351 rows held, 4420562 evicted (sampled: execution:trigger_not_confirmed 309/1540327, execution:overextended 310/1340253, setup_compat:regime_STRONG_TREND 309/787038) | 0 |
| price_action_lane | ok | 254199 evaluated, 658 emitted; layer1 658 stamped / 0 blind; cooldown=39762, delta_opposed=23696, no_footprint=104050, no_opposing_target=95, no_sweep=65737, rr_below_floor=20201 | 0 |
| promoted_pair_integrity | ok | 12/12 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 1644 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3950, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 144/6) | 144 |
| range_fade_path | ok | output +38 / upstream +377 | 0 |
| sar_alignment_crosscheck | ok | 455/11369 disagreed (4.0%) | 0 |
| sar_exit_shadow | ok | output +12 / upstream +377 | 0 |
| sar_hold_arm | ok | 1826 held arms settled, 174 unscored, 64 still walking (56 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 4/74 unfetchable (5%); top cause: gap or duplicate bar in the 15m window; symbols: ASTERUSDT, CFXUSDT, VTHOUSDT | 0 |
| sar_live_arms | ok | 64 arms current, none stalled; covering 1084/1084 signals (100%) | 0 |
| sar_refresh_budget | ok | 7 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 6 resolved, 64 still mid-window | 0 |
| scan_cycle | ok | last 148.54s, worst 233.88s over 2967 lifetime cycles; lifetime 282 over 60s, 60 over 120s (plus 1/0 during boot warm-up, not counted); recent 2/1 warn/kill breaches in 20/20 cycles; heartbeat age 25.23s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 93129 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 31s ago (38.61s to run, worst 177.14s), 1143 overrun(s) of 3253 cycles, TTL 900s; slowest desk=24.57s, engine_state=21.39s, signals=1.8s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=569, gate reads=0, withheld=569) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +129 / upstream +377 | 0 |
| structural_snap | ok | 5999/5999 measured, 43 blind, 0 levels moved (refusals: redetect_cooldown=422) | 0 |
| structural_veto_lane | ok | 1014 stamped; 0 with no readable level book, 29 with clear air ahead, 740 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +377 / upstream +16 | 0 |
| tuned_variants | violating | 111 non-stamps — atr_arm_uncomputable=111 (seen=2985 stamped=599 skipped=2275) (streak 127/6) | 127 |
| unlock_shorts | ok | 18 open, 44 scheduled, calendar 9.0h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1336148`
- `Path funnel` emissions: `30`
- `Regime distribution` emissions: `30`
- `QUIET_SCALP_BLOCK` events: `87`
- `confidence_gate` events: `4927`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **31**
- Total REST-fallback activations: **6**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 6 | 39227 | 63906 | 78465 | 0 |
| futures_aggtrade | 8 | 13152 | 43194 | 167622 | 0 |
| futures_depth | 10 | 20312 | 34115 | 52715 | 0 |
| futures_liq | 5 | 8524 | 11643 | 11858 | 0 |
| futures_mover | 2 | 33910 | 33910 | 39603 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 6 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=184702] state[populated=184702] buckets[few=16, many=184208, some=478] sources[none] quality[none]
- funding_rate: presence[absent=27124, present=157578] state[empty=27124, populated=157578] buckets[few=157578, none=27124] sources[none] quality[none]
- liquidation_clusters: presence[absent=107756, present=76946] state[empty=107756, populated=76946] buckets[few=64056, none=107756, some=12890] sources[none] quality[none]
- oi_snapshot: presence[absent=26556, present=158146] state[empty=26556, populated=158146] buckets[few=158, many=157349, none=26556, some=639] sources[none] quality[none]
- order_book: presence[absent=73122, present=111580] state[populated=111580, unavailable=73122] buckets[few=111580, none=73122] sources[book_ticker=111580, unavailable=73122] quality[none=73122, top_of_book_only=111580]
- orderblocks: presence[absent=184702] state[empty=184702] buckets[none=184702] sources[measured_dark=184702] quality[none]
- recent_ticks: presence[present=184702] state[populated=184702] buckets[many=184702] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.355172872543335` sec
- Median create→first breach: `5403.450422048569` sec
- Median create→terminal: `5403.450443029404` sec
- Median first breach→terminal: `7.200241088867188e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.0951712606404498 | 1.2799129804205924 | 0.8556607186533614 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 1.6829389945363968 | 1.7716253048343142 | 0.8786845613609103 | 0 | 7 |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 9 | 1.124344030358347 | 1.4145592847134185 | 0.8423597167681676 | 0 | 9 |
| MEAN_REVERT | 2 | 2 | 1.2872719978703522 | 1.6637573519273094 | 0.785156418749152 | 0 | 2 |
| MOVER_AVWAP_SCALP | 6 | 6 | 2.0448170754076145 | 2.431630439896873 | 0.8138602475801296 | 0 | 6 |
| MOVER_TREND_PULLBACK | 30 | 30 | 3.2863722463955107 | 3.0 | 1.1588702603531296 | 20 | 10 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 1.2663807541998617 | 1.5309049274870625 | 0.8413630224926107 | 0 | 4 |
| SR_FLIP_RETEST | 1 | 1 | 0.51603002283725 | 1.330636576538215 | 0.38780688276265035 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 2.209160924199434 | 1.6427543575192562 | 0 | 0 | 0 | 1 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 7 | 2.554210773834979 | 2.554210773834979 | 4 | 0 | 0 | 1 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 2.3628931796947907 | 1.935867746288788 | 2 | 1 | 0 | 5 | 0 | 2 |
| MEAN_REVERT | 2 | 1.6256459172978417 | 1.7313332934324999 | 2 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 6 | 2.626563988781284 | 3.0672261309150857 | 5 | 1 | 0 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 30 | 4.226814016390131 | 3.93524921635896 | 12 | 3 | 0 | 18 | 5 | 0 |
| QUIET_COMPRESSION_BREAK | 5 | 4.077830787189775 | 1.8995669018254397 | 0 | 0 | 0 | 3 | 1 | 2 |
| SR_FLIP_RETEST | 1 | 1.490312965722803 | 1.490312965722803 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0952 | 3289.9672441482544 | 3289.9672951698303 |
| FAILED_AUCTION_RECLAIM | 7 | 7 | 28.6 | 57.1 | 28.6 | 0.0 | -0.5789 | 7692.530673027039 | 7693.8710169792175 |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 9 | 33.3 | 44.4 | 33.3 | 0.0 | -0.0486 | 5403.450422048569 | 5403.450443029404 |
| MEAN_REVERT | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.4349 | 8138.189754128456 | 8138.390130162239 |
| MOVER_AVWAP_SCALP | 6 | 6 | 16.7 | 66.7 | 16.7 | 0.0 | -0.9077 | 6784.031434893608 | 6784.937476992607 |
| MOVER_TREND_PULLBACK | 30 | 30 | 36.7 | 40.0 | 36.7 | 0.0 | 0.2321 | 3574.678686976433 | 3575.0189909934998 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 40.0 | 20.0 | 40.0 | 0.0 | 1.0876 | 19174.87163090706 | 19174.87166285515 |
| SR_FLIP_RETEST | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.3306 | 8557.921925067902 | 8557.921945095062 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 480 | 11 | 224 | 0.0 | 100.0 | 8557.921925067902 | 8557.921945095062 | 256 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1197 | 46 | 861 | 0.0 | 0.0 | None | None | 336 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-198`
- Gating Δ: `367`
- No-generation Δ: `213834`
- Fast failures Δ: `-2`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -2.0243, "current_avg_pnl": -1.0952, "current_win_rate": 0.0, "previous_avg_pnl": 0.9291, "previous_win_rate": 42.9, "win_rate_delta": -42.9}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -0.3658, "current_avg_pnl": -0.5789, "current_win_rate": 28.6, "previous_avg_pnl": -0.2131, "previous_win_rate": 25.0, "win_rate_delta": 3.6}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.0985, "current_avg_pnl": -0.0486, "current_win_rate": 33.3, "previous_avg_pnl": 0.0499, "previous_win_rate": 50.0, "win_rate_delta": -16.7}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -4.1405, "current_avg_pnl": -0.9077, "current_win_rate": 16.7, "previous_avg_pnl": 3.2328, "previous_win_rate": 100.0, "win_rate_delta": -83.3}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.058, "current_avg_pnl": 0.2321, "current_win_rate": 36.7, "previous_avg_pnl": 0.2901, "previous_win_rate": 27.0, "win_rate_delta": 9.7}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.6905, "current_avg_pnl": 1.0876, "current_win_rate": 40.0, "previous_avg_pnl": 0.3971, "previous_win_rate": 35.7, "win_rate_delta": 4.3}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": -1.6257, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": 1.6257, "previous_win_rate": 60.0, "win_rate_delta": -60.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 5, "geometry_changed_delta": 0, "geometry_preserved_delta": 29, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 4055.72, "median_terminal_delta_sec": 4049.36, "sl_rate_delta": 100.0, "win_rate_delta": -100.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 13, "geometry_changed_delta": 0, "geometry_preserved_delta": 141, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -2353.19, "median_terminal_delta_sec": -2363.42, "sl_rate_delta": -20.0, "win_rate_delta": -60.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
