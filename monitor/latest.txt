# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `2100` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 38 | 38 | 35 | 0 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 11175 | 11175 | 10424 | 13 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 96062 | 96086 | 4 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 95020 | 95020 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 94602 | 91194 | 3810 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 95061 | 94164 | 982 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 94994 | 94802 | 229 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 86879 | 86897 | 3 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 95156 | 95182 | 16 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 95205 | 93469 | 2468 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 99239 | 104043 | 425 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::MOVER_TREND_PULLBACK | 96098 | 90856 | 8335 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 94615 | 94615 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 95022 | 95050 | 4 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 94551 | 94259 | 333 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 95943 | 93628 | 3009 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 94134 | 94079 | 423 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 85999 | 82646 | 3685 | 0 | 0 | 0 | low-sample (adx_reject) |
| EVAL::TREND_PULLBACK | 86341 | 85706 | 715 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 96032 | 96001 | 55 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 86903 | 86922 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3360 | 3360 | 2542 | 12 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 772 | 772 | 96 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 6 | 6 | 0 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 16586 | 16586 | 15630 | 45 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 25 | 25 | 8 | 6 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 6189 | 6189 | 4558 | 5 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 991 | 991 | 340 | 23 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 21519 | 21519 | 9018 | 303 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 19 | 19 | 19 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 1201 | 1201 | 778 | 35 | low-sample (none) |
| RANGE_FADE | 0 | 0 | 6937 | 6937 | 6377 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 1080 | 1080 | 285 | 7 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 2679 | 2679 | 2210 | 20 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 108 | 108 | 5 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=96086): breakout_not_found=44034, basic_filters_failed=35865, move_not_fresh=11033, breakout_stale=4037, retest_proximity_failed=919, volume_spike_missing=184, missing_fvg_or_orderblock=11, move_exhausted=3
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=95020): cls_disabled_merged_into_lsr=95020
- **EVAL::DIVERGENCE_CONTINUATION** (total=91194): cvd_divergence_failed=34013, basic_filters_failed=32626, h1_trend_not_aligned=18063, ema_alignment_reject=5636, retest_proximity_failed=536, missing_fvg_or_orderblock=320
- **EVAL::FAILED_AUCTION_RECLAIM** (total=94164): auction_not_detected=52873, basic_filters_failed=32006, reclaim_hold_failed=4062, tail_too_small=2669, regime_blocked=2548, rsi_reject=6
- **EVAL::FUNDING_EXTREME** (total=94802): funding_not_extreme=56286, basic_filters_failed=31132, missing_funding_rate=3755, ema_alignment_reject=1941, rsi_reject=1079, momentum_reject=287, cvd_divergence_failed=279, missing_fvg_or_orderblock=43
- **EVAL::LIQUIDATION_REVERSAL** (total=86897): cascade_threshold_not_met=53870, basic_filters_failed=32437, cvd_divergence_failed=341, rsi_reject=240, missing_fvg_or_orderblock=8, volume_spike_missing=1
- **EVAL::MA_CROSS_TREND_SHIFT** (total=95182): no_ma_cross=61504, basic_filters_failed=32648, ma_cross_cooldown=778, ma_cross_htf_misaligned=252
- **EVAL::MEAN_REVERT** (total=93469): no_extension=71881, basic_filters_failed=21588
- **EVAL::MOVER_AVWAP_SCALP** (total=104043): basic_filters_failed=36168, no_mover_leg=33893, no_avwap_tag=26959, avwap_slope_against=4363, avwap_reclaim_no_volume=1602, no_avwap_reclaim=996, anchor_too_recent=62
- **EVAL::MOVER_TREND_PULLBACK** (total=90856): mover_run_too_small=42494, basic_filters_failed=36022, no_reclaim=10639, no_pullback_tag=1701
- **EVAL::OPENING_RANGE_BREAKOUT** (total=94615): feature_disabled=94615
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=95050): regime_blocked=61762, breakout_not_found=20939, basic_filters_failed=7350, adx_reject=4956, ema_alignment_reject=43
- **EVAL::QUIET_COMPRESSION_BREAK** (total=94259): regime_blocked=35686, basic_filters_failed=24633, compression_not_detected=19180, breakout_not_detected=13746, volume_confirmation_failed=943, rsi_reject=40, missing_fvg_or_orderblock=22, macd_reject=9
- **EVAL::RANGE_FADE** (total=93628): no_range_edge=72035, basic_filters_failed=21593
- **EVAL::SR_FLIP_RETEST** (total=94079): flip_close_not_confirmed=52778, basic_filters_failed=31962, regime_blocked=2532, retest_out_of_zone=2098, long_break_volume_thin=1967, h1_break_not_confirmed=1377, reclaim_hold_failed=925, long_acceptance_not_held=135, wick_quality_failed=124, ema_alignment_reject=110, whipsaw_flip=58, missing_fvg_or_orderblock=13
- **EVAL::STANDARD** (total=82646): adx_reject=25464, momentum_reject=24291, basic_filters_failed=15109, sweeps_not_detected=8225, macd_reject=4713, ema_alignment_reject=3754, htf_poi_unanchored=999, rsi_reject=53, invalid_sl_geometry=37, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=85706): h1_trend_not_aligned=27944, basic_filters_failed=15234, h1_pullback_not_confirmed=14604, ema_alignment_reject=10302, no_ema_reclaim_close=5299, ema_not_tested_prev=3758, body_conviction_fail=3601, rsi_reject=2871, prev_already_below_emas=991, no_prev_low_break=512, prev_already_above_emas=237, no_prev_high_break=157, momentum_flat=137, missing_fvg_or_orderblock=25, momentum_reject=17, ema21_not_tagged=17
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=96001): breakout_not_found=49542, basic_filters_failed=35863, move_not_fresh=6792, breakout_stale=2812, retest_proximity_failed=885, volume_spike_missing=102, missing_fvg_or_orderblock=5
- **EVAL::WHALE_MOMENTUM** (total=86922): momentum_reject=60612, recent_ticks_insufficient=15834, basic_filters_failed=10476

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=173): setup_compat:regime_VOLATILE_UNSUITABLE=173
- **FAILED_AUCTION_RECLAIM** (total=593): execution:overextended=361, setup_compat:regime_STRONG_TREND=232
- **FUNDING_EXTREME_SIGNAL** (total=625): execution:trigger_not_confirmed=625
- **LIQUIDATION_REVERSAL** (total=6): execution:trigger_not_confirmed=6
- **LIQUIDITY_SWEEP_REVERSAL** (total=4011): execution:trigger_not_confirmed=1582, execution:overextended=1433, setup_compat:regime_STRONG_TREND=996
- **MA_CROSS_TREND_SHIFT** (total=27): setup_compat:regime_DIRTY_RANGE=9, execution:trigger_not_confirmed=8, setup_compat:regime_CLEAN_RANGE=7, execution:overextended=2, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=3784): setup_compat:regime_WEAK_TREND=1920, setup_compat:regime_STRONG_TREND=1555, execution:overextended=283, entry_quality=26
- **MOVER_AVWAP_SCALP** (total=752): execution:overextended=532, execution:trigger_not_confirmed=143, entry_quality=77
- **MOVER_TREND_PULLBACK** (total=10378): execution:trigger_not_confirmed=5629, execution:overextended=2768, entry_quality=1981
- **QUIET_COMPRESSION_BREAK** (total=55): execution:trigger_not_confirmed=55
- **RANGE_FADE** (total=3622): setup_compat:regime_WEAK_TREND=1498, setup_compat:regime_STRONG_TREND=1034, setup_compat:regime_VOLATILE_UNSUITABLE=642, execution:overextended=375, setup_compat:regime_BREAKOUT_EXPANSION=64, context_edge=9
- **TREND_PULLBACK_EMA** (total=2472): setup_compat:regime_CLEAN_RANGE=1849, setup_compat:regime_DIRTY_RANGE=469, entry_quality=139, setup_compat:regime_VOLATILE_UNSUITABLE=15

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 173244 | 34.2% |
| QUIET | 161496 | 31.8% |
| TRENDING_DOWN | 74418 | 14.7% |
| TRENDING_UP | 71950 | 14.2% |
| VOLATILE | 26079 | 5.1% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **331**
- Average confidence gap to threshold: **11.85** (samples=331) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: AAVEUSDT=58, TAOUSDT=38, 1000PEPEUSDT=26, ARBUSDT=24, FILUSDT=17, BCHUSDT=15, ETHUSDT=13, AKEUSDT=13, SUIUSDT=12, PUMPUSDT=9

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 3 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 114 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 5 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 94 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 370 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 24 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 32 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 86 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 10 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 192 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 59 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 244 |
| MA_CROSS_TREND_SHIFT | filtered | quiet_scalp_min_confidence | 2 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 9 |
| MEAN_REVERT | filtered | min_confidence | 91 |
| MEAN_REVERT | kept | min_confidence_pass | 59 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 254 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 175 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 2248 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 44 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 3674 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 153 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 67 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 182 |
| SR_FLIP_RETEST | filtered | min_confidence | 91 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 26 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 116 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 125 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 15 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 149 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 95 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 6 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 3 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 70.50 | 65.00 | -5.50 | 16.60 | 17.60 | 20.00 | 4.00 | 3.00 |
| DIVERGENCE_CONTINUATION | filtered | 119 | 51.22 | 64.39 | 13.17 | 20.00 | 19.48 | 18.24 | 2.49 | 14.89 |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.31 | 65.00 | -3.31 | 20.90 | 19.60 | 18.55 | 2.37 | 0.99 |
| FAILED_AUCTION_RECLAIM | filtered | 394 | 49.08 | 63.75 | 14.67 | 20.61 | 18.92 | 20.00 | 2.28 | 12.34 |
| FAILED_AUCTION_RECLAIM | kept | 32 | 70.87 | 65.00 | -5.87 | 21.12 | 18.97 | 20.00 | 2.78 | 6.19 |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 50.31 | 64.02 | 13.71 | 19.56 | 14.79 | 17.50 | 2.94 | 5.57 |
| FUNDING_EXTREME_SIGNAL | kept | 10 | 74.00 | 65.00 | -9.00 | 18.30 | 20.00 | 17.00 | 0.00 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 251 | 56.55 | 64.65 | 8.10 | 21.65 | 19.31 | 18.00 | 2.10 | 12.90 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 244 | 69.63 | 65.00 | -4.63 | 21.31 | 19.56 | 17.67 | 2.64 | 0.28 |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 57.67 | 63.67 | 6.00 | 20.73 | 19.20 | 15.80 | 0.00 | 10.93 |
| MA_CROSS_TREND_SHIFT | kept | 9 | 69.79 | 65.00 | -4.79 | 20.36 | 17.96 | 15.80 | 0.00 | 0.47 |
| MEAN_REVERT | filtered | 91 | 54.23 | 63.31 | 9.08 | 19.09 | 16.25 | 16.19 | 0.00 | 16.76 |
| MEAN_REVERT | kept | 59 | 70.59 | 65.00 | -5.59 | 19.53 | 19.45 | 14.32 | 0.00 | 0.50 |
| MOVER_AVWAP_SCALP | filtered | 254 | 56.77 | 64.98 | 8.21 | 19.54 | 14.64 | 15.80 | 4.44 | 11.93 |
| MOVER_AVWAP_SCALP | kept | 175 | 76.12 | 65.00 | -11.12 | 19.90 | 15.04 | 15.80 | 4.22 | 1.12 |
| MOVER_TREND_PULLBACK | filtered | 2292 | 56.26 | 63.96 | 7.70 | 19.68 | 18.35 | 15.80 | 3.84 | 15.85 |
| MOVER_TREND_PULLBACK | kept | 3674 | 75.84 | 65.00 | -10.84 | 19.58 | 18.45 | 15.80 | 4.24 | 1.93 |
| QUIET_COMPRESSION_BREAK | filtered | 220 | 53.99 | 64.76 | 10.77 | 21.52 | 19.47 | 20.00 | 0.00 | 13.86 |
| QUIET_COMPRESSION_BREAK | kept | 182 | 72.73 | 65.00 | -7.73 | 22.16 | 19.71 | 20.00 | 0.00 | 1.54 |
| SR_FLIP_RETEST | filtered | 117 | 53.93 | 64.57 | 10.64 | 20.54 | 20.00 | 15.24 | 2.00 | 13.59 |
| SR_FLIP_RETEST | kept | 116 | 69.71 | 65.00 | -4.71 | 20.61 | 20.00 | 15.55 | 1.94 | 1.78 |
| TREND_PULLBACK_EMA | filtered | 140 | 57.83 | 65.00 | 7.17 | 19.86 | 19.95 | 17.26 | 5.36 | 18.05 |
| TREND_PULLBACK_EMA | kept | 149 | 81.48 | 65.00 | -16.48 | 21.06 | 19.70 | 16.86 | 4.90 | -0.63 |
| VOLUME_SURGE_BREAKOUT | filtered | 95 | 57.42 | 65.00 | 7.58 | 18.81 | 18.11 | 19.87 | 4.52 | 6.99 |
| VOLUME_SURGE_BREAKOUT | kept | 6 | 68.48 | 65.00 | -3.48 | 20.02 | 17.58 | 20.00 | 5.33 | 3.60 |
| WHALE_MOMENTUM | filtered | 3 | 55.00 | 65.00 | 10.00 | 23.13 | 14.00 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 70.50 | 17.00 | 14.00 | 12.00 | 14.00 | 2.50 | 10.00 | 4.00 |
| DIVERGENCE_CONTINUATION | filtered | 119 | 51.22 | 23.99 | 11.70 | 5.22 | 11.93 | 5.30 | 8.13 | 2.49 |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.31 | 21.94 | 13.00 | 5.87 | 13.44 | 5.88 | 7.73 | 2.37 |
| FAILED_AUCTION_RECLAIM | filtered | 394 | 49.08 | 18.57 | 17.43 | 6.35 | 12.17 | 6.76 | 6.38 | 2.28 |
| FAILED_AUCTION_RECLAIM | kept | 32 | 70.87 | 23.00 | 16.88 | 8.25 | 13.59 | 8.05 | 5.45 | 2.78 |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 50.31 | 23.88 | 10.37 | 5.41 | 13.12 | 7.80 | 4.47 | 2.94 |
| FUNDING_EXTREME_SIGNAL | kept | 10 | 74.00 | 25.00 | 18.00 | 9.00 | 14.00 | 5.00 | 8.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 251 | 56.55 | 20.74 | 14.69 | 5.73 | 12.42 | 5.85 | 7.95 | 2.10 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 244 | 69.63 | 23.84 | 14.57 | 4.89 | 11.53 | 5.74 | 7.06 | 2.64 |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 57.67 | 19.67 | 14.00 | 3.00 | 17.00 | 6.50 | 8.43 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 9 | 69.79 | 22.11 | 14.00 | 5.33 | 14.00 | 7.44 | 7.70 | 0.00 |
| MEAN_REVERT | filtered | 91 | 54.23 | 21.22 | 16.02 | 9.40 | 12.38 | 5.00 | 6.98 | 0.00 |
| MEAN_REVERT | kept | 59 | 70.59 | 22.29 | 15.76 | 9.46 | 13.00 | 5.00 | 5.58 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 254 | 56.77 | 18.17 | 18.04 | 12.35 | 12.89 | 6.78 | 6.19 | 4.44 |
| MOVER_AVWAP_SCALP | kept | 175 | 76.12 | 20.14 | 18.11 | 12.44 | 13.81 | 7.24 | 7.29 | 4.22 |
| MOVER_TREND_PULLBACK | filtered | 2292 | 56.26 | 18.03 | 18.05 | 7.73 | 12.78 | 6.05 | 8.67 | 3.84 |
| MOVER_TREND_PULLBACK | kept | 3674 | 75.84 | 19.03 | 18.02 | 8.01 | 13.21 | 6.44 | 8.97 | 4.24 |
| QUIET_COMPRESSION_BREAK | filtered | 220 | 53.99 | 18.93 | 16.78 | 12.01 | 14.06 | 7.17 | 6.67 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 182 | 72.73 | 17.53 | 17.47 | 10.65 | 14.27 | 6.26 | 8.30 | 0.00 |
| SR_FLIP_RETEST | filtered | 117 | 53.93 | 19.97 | 15.78 | 3.64 | 13.53 | 5.09 | 7.51 | 2.00 |
| SR_FLIP_RETEST | kept | 116 | 69.71 | 21.60 | 14.38 | 4.89 | 14.22 | 6.08 | 8.86 | 1.94 |
| TREND_PULLBACK_EMA | filtered | 140 | 57.83 | 17.13 | 18.00 | 8.06 | 14.00 | 5.45 | 9.15 | 5.36 |
| TREND_PULLBACK_EMA | kept | 149 | 81.48 | 20.15 | 18.00 | 8.07 | 15.11 | 7.02 | 9.14 | 4.90 |
| VOLUME_SURGE_BREAKOUT | filtered | 95 | 57.42 | 18.02 | 17.18 | 13.86 | 13.43 | 4.87 | 4.85 | 4.52 |
| VOLUME_SURGE_BREAKOUT | kept | 6 | 68.48 | 19.83 | 19.00 | 12.50 | 14.50 | 4.58 | 6.33 | 5.33 |
| WHALE_MOMENTUM | filtered | 3 | 55.00 | 25.00 | 8.00 | 3.00 | 14.00 | 5.00 | 10.00 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 70.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 119 | 51.22 | 0.00 | 0.00 | 1.78 | 0.00 | 0.81 | 0.00 | 0.00 | 0.00 | **2.59** |
| DIVERGENCE_CONTINUATION | kept | 94 | 68.31 | 0.00 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.05** |
| FAILED_AUCTION_RECLAIM | filtered | 394 | 49.08 | 0.00 | 0.00 | 1.44 | 0.00 | 2.05 | 0.00 | 0.00 | 0.00 | **3.49** |
| FAILED_AUCTION_RECLAIM | kept | 32 | 70.87 | 0.00 | 0.00 | 1.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.75** |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 50.31 | 0.00 | 0.00 | 2.70 | 0.00 | 0.56 | 0.00 | 0.00 | 0.00 | **3.26** |
| FUNDING_EXTREME_SIGNAL | kept | 10 | 74.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 251 | 56.55 | 0.00 | 0.00 | 1.60 | 0.00 | 1.53 | 0.00 | 0.00 | 0.00 | **3.13** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 244 | 69.63 | 0.00 | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.04** |
| MA_CROSS_TREND_SHIFT | filtered | 3 | 57.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 9 | 69.79 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | 0.00 | 0.00 | 0.00 | **0.80** |
| MEAN_REVERT | filtered | 91 | 54.23 | 0.00 | 0.00 | 2.07 | 0.00 | 2.72 | 0.00 | 0.00 | 0.00 | **4.79** |
| MEAN_REVERT | kept | 59 | 70.59 | 0.00 | 0.00 | 0.41 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.41** |
| MOVER_AVWAP_SCALP | filtered | 254 | 56.77 | 0.00 | 0.00 | 0.68 | 0.00 | 0.43 | 0.00 | 0.00 | 0.40 | **1.51** |
| MOVER_AVWAP_SCALP | kept | 175 | 76.12 | 0.05 | 0.00 | 0.07 | 0.00 | 0.82 | 0.00 | 0.00 | 0.08 | **1.02** |
| MOVER_TREND_PULLBACK | filtered | 2292 | 56.26 | 0.35 | 0.00 | 1.10 | 0.00 | 0.64 | 0.04 | 0.00 | 0.00 | **2.13** |
| MOVER_TREND_PULLBACK | kept | 3674 | 75.84 | 0.04 | 0.00 | 1.01 | 0.00 | 0.03 | 0.01 | 0.00 | 0.00 | **1.09** |
| QUIET_COMPRESSION_BREAK | filtered | 220 | 53.99 | 0.00 | 0.00 | 0.00 | 0.00 | 0.32 | 0.00 | 0.00 | 3.26 | **3.58** |
| QUIET_COMPRESSION_BREAK | kept | 182 | 72.73 | 0.00 | 0.00 | 0.00 | 0.00 | 1.18 | 0.00 | 0.00 | 0.00 | **1.18** |
| SR_FLIP_RETEST | filtered | 117 | 53.93 | 0.00 | 0.00 | 0.66 | 0.00 | 1.11 | 0.00 | 0.00 | 0.00 | **1.77** |
| SR_FLIP_RETEST | kept | 116 | 69.71 | 0.00 | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.57** |
| TREND_PULLBACK_EMA | filtered | 140 | 57.83 | 0.00 | 0.00 | 0.72 | 0.00 | 1.23 | 0.00 | 0.00 | 0.00 | **1.95** |
| TREND_PULLBACK_EMA | kept | 149 | 81.48 | 0.00 | 0.00 | 0.14 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.14** |
| VOLUME_SURGE_BREAKOUT | filtered | 95 | 57.42 | 0.00 | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 2.36 | **3.03** |
| VOLUME_SURGE_BREAKOUT | kept | 6 | 68.48 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | **0.60** |
| WHALE_MOMENTUM | filtered | 3 | 55.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **210201 held of 1073156 seen** across 21 strategies; 4764 cells past the sample floor; **2619 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 49813 | 557/49256/0 | 44% | -0.19 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/MAJOR (+1.19R) | OVERLAP/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| MOVER_AVWAP_SCALP | 27311 | 191/27120/0 | 43% | -0.19 | ASIA/MARKUP/EXPANDED/BTC_NEUTRAL/MAJOR (+1.30R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 17114 | 290/16824/0 | 48% | -0.10 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.86R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 16301 | 232/16069/0 | 38% | -0.27 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.69R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 15373 | 86/15287/0 | 39% | -0.30 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 13193 | 169/13024/0 | 39% | -0.41 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10136 | 518/9618/0 | 45% | -0.11 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.96R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8640 | 0/0/8640 | 42% | -0.11 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.58R) | OVERLAP/MARKDOWN/EXPANDED/BTC_FALLING (-0.95R) |
| SHADOW_RANGE_FADE | 8204 | 0/0/8204 | 35% | -0.15 | ASIA/MARKDOWN/NORMAL/BTC_FALLING (+0.73R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SR_FLIP_RETEST | 8095 | 37/8058/0 | 47% | -0.29 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.68R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_FUNDING_FADE | 7876 | 0/0/7876 | 35% | -0.39 | NY/QUIET/COMPRESSED/BTC_NEUTRAL (+0.12R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6380 | 85/6295/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5212 | 4/5208/0 | 33% | -0.41 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 4676 | 0/4676/0 | 33% | -0.31 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4506 | 4/4502/0 | 47% | -0.28 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3543 | 6/3537/0 | 52% | +0.26 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 1875 | 0/0/1875 | 52% | -0.09 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (+0.18R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-0.62R) |
| BREAKDOWN_SHORT | 909 | 86/823/0 | 33% | -0.30 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 288 | 46/242/0 | 47% | -0.13 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 160 | 14/146/0 | 57% | +0.17 | ASIA/MARKUP/NORMAL/BTC_RISING (-0.02R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 540 | 28% / -0.54R | 540 | 51% / -0.10R | +0.44 | **ATR** |
| TREND_PULLBACK_EMA | 1619 | 39% / -0.36R | 1619 | 50% / -0.09R | +0.28 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2109 | 44% / -0.36R | 2109 | 56% / -0.12R | +0.24 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 271 | 38% / -0.17R | 271 | 49% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 931 | 47% / -0.26R | 931 | 52% / -0.13R | +0.13 | **ATR** |
| MOVER_TREND_PULLBACK | 9519 | 47% / -0.15R | 9519 | 52% / -0.04R | +0.11 | **ATR** |
| MA_CROSS_TREND_SHIFT | 92 | 50% / -0.10R | 92 | 54% / +0.00R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3160 | 47% / -0.13R | 3160 | 53% / -0.03R | +0.10 | **ATR** |
| WHALE_MOMENTUM | 492 | 47% / -0.29R | 492 | 49% / -0.19R | +0.10 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 28 | 68% / +0.09R | 28 | 68% / +0.00R | -0.09 | **FIXED** |
| FAILED_AUCTION_RECLAIM | 1851 | 42% / -0.21R | 1851 | 44% / -0.13R | +0.09 | **ATR** |
| BREAKDOWN_SHORT | 66 | 41% / -0.15R | 66 | 45% / -0.08R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2337 | 47% / -0.12R | 2337 | 52% / -0.06R | +0.06 | **ATR** |
| RANGE_FADE | 203 | 44% / +0.06R | 203 | 51% / +0.10R | +0.04 | **ATR** |
| MEAN_REVERT | 578 | 45% / -0.18R | 578 | 44% / -0.19R | -0.01 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 1833 | 48% / -0.08R | 1833 | 48% / -0.08R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12598 | 27% | -0.22R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3160 | 51% | -0.02R | 248 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 172 | 49% | -0.04R | 80 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2048 | 33% / -0.16R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2440 | 40% / -0.14R | +0.87 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3770 | 36% / -0.14R | +0.70 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11627 | 36% / -0.14R | +0.39 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2688 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 177 | 34% / -0.38R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1781 | 37% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1557 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 402 | 33% / -0.23R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 654 | 31% / -0.30R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 476 | 48% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 115 | 44% / +0.19R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 145 | 46% / +0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 793 | 36% / -0.23R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 140 | 32% / +0.08R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 45 | 49% / +0.40R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 137/6) (sustained 137 cycles)
- **ALERT** `range_fade_emission` — 5265 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.26R over n=3537, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 137/6) (sustained 137 cycles)
- **ALERT** `tuned_variants` — 72 non-stamps — atr_arm_uncomputable=72 (seen=4140 stamped=377 skipped=3691) (streak 35/6) (sustained 35 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 13522509 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 36 arms current, none stalled; covering 2065/2065 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 12m ago | 0 |
| atr_trail_live_arms | ok | 69 arms current, none stalled; covering 1064/1064 signals (100%) | 0 |
| auto_dispatch | ok | 36 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=36. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 169/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 59428.70 | 0 |
| candle_coverage | ok | 80/80 symbols with ≥20 15m candles, 80/80 updated within 45m [fresh=80; 73 Tier-1 futures + 7 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 2843 dup bars, 0 undedupable; ws 0 out-of-order, 272 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 65 cohorts, 21 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +62 / upstream +34 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1346/1365 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 3 promoted today, nothing refused | 0 |
| dark_resolution | violating | 7 of 115 open dark rows are not being advanced (worst: DOSUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 11/120) | 11 |
| dark_sar_arms | ok | no open arms; covering 1341/1360 signals (99%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 4246559 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 137/6) | 137 |
| emission_controller | ok | last cycle 412s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | violating | 2 declared feature(s) absent on EVERY stamp of their path: TREND_PULLBACK_EMA.campaign_prev_age_h[first_leg×203],TREND_PULLBACK_EMA.campaign_prev_won[first_leg×203]; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) (streak 1/6) | 1 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=130. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,329 reads/day of 50,000 [engine 1,307, signing 22]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +12 / upstream +392 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 32744 frozen value(s) avoided; 283154 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6295 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +20 / upstream +392 | 0 |
| mover_admission_metadata | ok | 958 symbols known, 249 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 7 held, 7 with scan counts, 7 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 10 locked / 10 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2277 rows held, 4012528 evicted (sampled: execution:trigger_not_confirmed 285/1395227, execution:overextended 285/1216618, setup_compat:regime_STRONG_TREND 285/711422) | 0 |
| price_action_lane | ok | 391287 evaluated, 333 emitted; layer1 333 stamped / 0 blind; cooldown=48641, delta_opposed=40823, no_footprint=121174, no_opposing_target=214, no_sweep=142259, rr_below_floor=37843 | 0 |
| promoted_pair_integrity | ok | 7/7 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 5265 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.26R over n=3537, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 137/6) | 137 |
| range_fade_path | ok | output +33 / upstream +392 | 0 |
| sar_alignment_crosscheck | ok | 412/10981 disagreed (3.8%) | 0 |
| sar_exit_shadow | ok | output +8 / upstream +392 | 0 |
| sar_hold_arm | ok | 1836 held arms settled, 164 unscored, 68 still walking (59 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 8/109 unfetchable (7%); top cause: gap or duplicate bar in the 15m window; symbols: BLURUSDT, BTWUSDT, IDOLUSDT, TAGUSDT | 0 |
| sar_live_arms | ok | 68 arms current, none stalled; covering 1064/1064 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 2 resolved, 99 still mid-window | 0 |
| scan_cycle | ok | last 50.23s, worst 142.74s over 5042 lifetime cycles; lifetime 77 over 60s, 8 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 14.61s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 129006 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 3m ago | 0 |
| snapshot_writer | ok | last cycle 11s ago (23.49s to run, worst 131.14s), 412 overrun(s) of 3139 cycles, TTL 900s; slowest desk=18.19s, tickers=8.52s, signals=1.49s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +154 / upstream +392 | 0 |
| structural_snap | ok | 6000/6000 measured, 47 blind, 0 levels moved (refusals: redetect_cooldown=1037) | 0 |
| structural_veto_lane | ok | 1401 stamped; 0 with no readable level book, 10 with clear air ahead, 1048 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +392 / upstream +34 | 0 |
| tuned_variants | violating | 72 non-stamps — atr_arm_uncomputable=72 (seen=4140 stamped=377 skipped=3691) (streak 35/6) | 35 |
| unlock_shorts | ok | 14 open, 47 scheduled, calendar 17.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2532282`
- `Path funnel` emissions: `65`
- `Regime distribution` emissions: `65`
- `QUIET_SCALP_BLOCK` events: `331`
- `confidence_gate` events: `8818`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **18**
- Total REST-fallback activations: **2**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 4 | 17938 | 45179 | 46029 | 0 |
| futures_aggtrade | 1 | 22325 | 22325 | 22325 | 0 |
| futures_depth | 2 | 6636 | 6636 | 40034 | 0 |
| futures_liq | 11 | 6846 | 14962 | 26660 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 2 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=358040] state[populated=358040] buckets[many=358040] sources[none] quality[none]
- funding_rate: presence[absent=28502, present=329538] state[empty=28502, populated=329538] buckets[few=329538, none=28502] sources[none] quality[none]
- liquidation_clusters: presence[absent=217893, present=140147] state[empty=217893, populated=140147] buckets[few=118330, none=217893, some=21817] sources[none] quality[none]
- oi_snapshot: presence[absent=25971, present=332069] state[empty=25971, populated=332069] buckets[few=37, many=331754, none=25971, some=278] sources[none] quality[none]
- order_book: presence[absent=103493, present=254547] state[populated=254547, unavailable=103493] buckets[few=254547, none=103493] sources[book_ticker=254547, unavailable=103493] quality[none=103493, top_of_book_only=254547]
- orderblocks: presence[absent=358040] state[empty=358040] buckets[none=358040] sources[measured_dark=358040] quality[none]
- recent_ticks: presence[present=358040] state[populated=358040] buckets[many=358040] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.525274038314819` sec
- Median create→first breach: `2978.6122858524323` sec
- Median create→terminal: `2978.612365961075` sec
- Median first breach→terminal: `8.20159912109375e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 3.6}, "under_180s": {"count": 3, "pct": 5.5}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.8}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 1.8}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 2.8763010408326677 | 3.0 | 0.9587670136108892 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 1.0606863939895572 | 1.9059155165436308 | 0.6696465785845934 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 4 | 4 | 1.3773211377020365 | 1.4723386006389143 | 0.8937851639340881 | 0 | 4 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 1.4883377786833518 | 3.0 | 0.4961125928944506 | 0 | 2 |
| MEAN_REVERT | 1 | 1 | 0.7128325757334989 | 0.8281754483159471 | 0.8607265250171421 | 0 | 1 |
| MOVER_AVWAP_SCALP | 2 | 2 | 4.395472034130544 | 2.9817000000000062 | 1.4742371311731743 | 2 | 0 |
| MOVER_TREND_PULLBACK | 39 | 39 | 3.9068114124994993 | 3.0 | 1.3706934784577207 | 34 | 5 |
| QUIET_COMPRESSION_BREAK | 2 | 2 | 1.0311389999460387 | 1.1479993461686275 | 0.8992757424750745 | 0 | 2 |
| SR_FLIP_RETEST | 1 | 1 | 0.9867844844334722 | 2.321262766945221 | 0.4251067558939393 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 4.923939151321051 | 4.314451561248995 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 2 | 2.7994896269486502 | 2.674180856944748 | 0 | 0 | 0 | 1 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 4 | 2.223298438674067 | 2.2659817065530676 | 1 | 0 | 0 | 2 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3.6851229249842437 | 3.7470329901239765 | 2 | 1 | 0 | 0 | 0 | 1 |
| MEAN_REVERT | 1 | 0.7768047299659812 | 0.7836406115896789 | 0 | 0 | 0 | 0 | 0 | 1 |
| MOVER_AVWAP_SCALP | 2 | 4.3953821271671725 | 3.94745357624831 | 0 | 0 | 0 | 2 | 1 | 0 |
| MOVER_TREND_PULLBACK | 39 | 5.447434774995624 | 4.017000000000008 | 8 | 4 | 2 | 31 | 3 | 0 |
| QUIET_COMPRESSION_BREAK | 2 | 2.803440566806418 | 1.5467084997685934 | 0 | 0 | 0 | 2 | 0 | 0 |
| SR_FLIP_RETEST | 1 | 3.8532961931290703 | 3.8532961931290703 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.8763 | 15079.902235031128 | 15079.902301073074 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -1.8518 | 4007.816794037819 | 4007.8168560266495 |
| FAILED_AUCTION_RECLAIM | 4 | 4 | 0.0 | 50.0 | 0.0 | 0.0 | -0.7158 | 11904.947323441505 | 11904.947386026382 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 33.3 | 33.3 | 33.3 | 0.0 | 0.7397 | 2665.5090341567993 | 2665.5091211795807 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.8282 | 952.2414290904999 | 952.2415080070496 |
| MOVER_AVWAP_SCALP | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.4779 | 19588.359045624733 | 19588.456160068512 |
| MOVER_TREND_PULLBACK | 39 | 39 | 33.3 | 41.0 | 33.3 | 0.0 | 0.4214 | 2323.360328912735 | 2323.872393846512 |
| QUIET_COMPRESSION_BREAK | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.2291 | 36096.012030005455 | 36096.29914808273 |
| SR_FLIP_RETEST | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.3213 | 157.2448968887329 | 157.24501395225525 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 1080 | 7 | 285 | 0.0 | 100.0 | 157.2448968887329 | 157.24501395225525 | 795 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 2679 | 20 | 2210 | 0.0 | 0.0 | None | None | 469 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `48`
- Gating Δ: `-6929`
- No-generation Δ: `80733`
- Fast failures Δ: `3`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -1.3145, "current_avg_pnl": -0.7158, "current_win_rate": 0.0, "previous_avg_pnl": 0.5987, "previous_win_rate": 66.7, "win_rate_delta": -66.7}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.6394, "current_avg_pnl": 0.7397, "current_win_rate": 33.3, "previous_avg_pnl": 1.3791, "previous_win_rate": 80.0, "win_rate_delta": -46.7}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 2.4028, "current_avg_pnl": 0.4779, "current_win_rate": 50.0, "previous_avg_pnl": -1.9249, "previous_win_rate": 0.0, "win_rate_delta": 50.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.9086, "current_avg_pnl": 0.4214, "current_win_rate": 33.3, "previous_avg_pnl": 1.33, "previous_win_rate": 36.8, "win_rate_delta": -3.5}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.2165, "current_avg_pnl": 0.2291, "current_win_rate": 50.0, "previous_avg_pnl": 0.4456, "previous_win_rate": 46.2, "win_rate_delta": 3.8}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 1, "geometry_changed_delta": 0, "geometry_preserved_delta": 387, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -9034.48, "median_terminal_delta_sec": -9034.48, "sl_rate_delta": 100.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 4, "geometry_changed_delta": 0, "geometry_preserved_delta": 117, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
