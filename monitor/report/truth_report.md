# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP, QUIET_COMPRESSION_BREAK
- Top promising signals/paths: MOVER_TREND_PULLBACK
- Recommended next investigation target: **FAILED_AUCTION_RECLAIM**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `6` sec (warning=False)
- Latest performance record age: `2534` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 53 | 53 | 43 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 11236 | 11236 | 9868 | 14 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 31839 | 31849 | 3 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 39244 | 39246 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 38861 | 34284 | 4950 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 39257 | 38954 | 344 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 38835 | 38748 | 100 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 28194 | 28204 | 2 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 39300 | 39324 | 4 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 39329 | 38498 | 1121 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 38130 | 42773 | 308 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 31857 | 26617 | 11478 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::OPENING_RANGE_BREAKOUT | 38716 | 38717 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 39245 | 39255 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 38852 | 38845 | 15 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 39623 | 38125 | 1930 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 38720 | 38788 | 40 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 27886 | 26825 | 1312 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 28141 | 28088 | 101 | 0 | 0 | 0 | low-sample (h1_pullback_not_confirmed) |
| EVAL::VOLUME_SURGE_BREAKOUT | 31812 | 31823 | 14 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 28208 | 28209 | 12 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 995 | 995 | 777 | 8 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 282 | 282 | 91 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 4 | 4 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 7842 | 7842 | 7690 | 17 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 6 | 6 | 0 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 2261 | 2261 | 1918 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 743 | 743 | 210 | 37 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 26068 | 26068 | 11848 | 395 | active-healthy (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 57 | 57 | 26 | 10 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3521 | 3521 | 2937 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 130 | 130 | 101 | 1 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 404 | 404 | 265 | 18 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 30 | 30 | 17 | 4 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 175 | 175 | 0 | 0 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=31849): breakout_not_found=18985, basic_filters_failed=9772, move_not_fresh=1749, breakout_stale=555, retest_proximity_failed=458, volume_spike_missing=312, move_exhausted=18
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=39246): cls_disabled_merged_into_lsr=39246
- **EVAL::DIVERGENCE_CONTINUATION** (total=34284): cvd_divergence_failed=16765, basic_filters_failed=9325, h1_trend_not_aligned=5241, ema_alignment_reject=1930, retest_proximity_failed=860, missing_fvg_or_orderblock=163
- **EVAL::FAILED_AUCTION_RECLAIM** (total=38954): auction_not_detected=24229, basic_filters_failed=9099, reclaim_hold_failed=2911, regime_blocked=1806, tail_too_small=895, rsi_reject=14
- **EVAL::FUNDING_EXTREME** (total=38748): funding_not_extreme=22462, missing_funding_rate=8775, basic_filters_failed=6046, ema_alignment_reject=860, rsi_reject=409, cvd_divergence_failed=102, momentum_reject=80, missing_fvg_or_orderblock=14
- **EVAL::LIQUIDATION_REVERSAL** (total=28204): cascade_threshold_not_met=18695, basic_filters_failed=9108, cvd_divergence_failed=213, rsi_reject=151, volume_spike_missing=19, missing_fvg_or_orderblock=18
- **EVAL::MA_CROSS_TREND_SHIFT** (total=39324): no_ma_cross=29457, basic_filters_failed=9349, ma_cross_htf_misaligned=460, ma_cross_cooldown=58
- **EVAL::MEAN_REVERT** (total=38498): no_extension=33402, basic_filters_failed=5096
- **EVAL::MOVER_AVWAP_SCALP** (total=42773): no_avwap_tag=22323, basic_filters_failed=9953, no_mover_leg=4912, avwap_slope_against=3413, avwap_reclaim_no_volume=1338, no_avwap_reclaim=834
- **EVAL::MOVER_TREND_PULLBACK** (total=26617): basic_filters_failed=9871, no_reclaim=8567, mover_run_too_small=7109, no_pullback_tag=1061, no_ma_stack=9
- **EVAL::OPENING_RANGE_BREAKOUT** (total=38717): feature_disabled=38717
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=39255): regime_blocked=22860, breakout_not_found=11579, basic_filters_failed=3696, adx_reject=1036, ema_alignment_reject=84
- **EVAL::QUIET_COMPRESSION_BREAK** (total=38845): regime_blocked=18008, compression_not_detected=13982, basic_filters_failed=5389, breakout_not_detected=1138, macd_reject=261, volume_confirmation_failed=66, rsi_reject=1
- **EVAL::RANGE_FADE** (total=38125): no_range_edge=33028, basic_filters_failed=5097
- **EVAL::SR_FLIP_RETEST** (total=38788): flip_close_not_confirmed=25582, basic_filters_failed=9070, regime_blocked=1789, long_break_volume_thin=959, retest_out_of_zone=647, h1_break_not_confirmed=489, reclaim_hold_failed=147, long_acceptance_not_held=53, ema_alignment_reject=27, wick_quality_failed=21, missing_fvg_or_orderblock=2, whipsaw_flip=2
- **EVAL::STANDARD** (total=26825): momentum_reject=8398, adx_reject=5070, sweeps_not_detected=4981, basic_filters_failed=3746, macd_reject=2679, ema_alignment_reject=1640, htf_poi_unanchored=211, invalid_sl_geometry=54, rsi_reject=45, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=28088): h1_pullback_not_confirmed=10287, h1_trend_not_aligned=6358, basic_filters_failed=3255, ema_alignment_reject=2941, ema_not_tested_prev=2417, no_ema_reclaim_close=1352, body_conviction_fail=585, rsi_reject=463, prev_already_above_emas=156, no_prev_high_break=131, prev_already_below_emas=48, no_prev_low_break=34, momentum_flat=27, momentum_reject=12, ema21_not_tagged=11, missing_fvg_or_orderblock=11
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=31823): breakout_not_found=15926, basic_filters_failed=9770, move_not_fresh=4106, breakout_stale=1293, volume_spike_missing=367, retest_proximity_failed=343, move_exhausted=11, missing_fvg_or_orderblock=7
- **EVAL::WHALE_MOMENTUM** (total=28209): momentum_reject=21647, recent_ticks_insufficient=4912, basic_filters_failed=1650

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=161): setup_compat:regime_VOLATILE_UNSUITABLE=161
- **FAILED_AUCTION_RECLAIM** (total=334): setup_compat:regime_STRONG_TREND=193, execution:overextended=141
- **FUNDING_EXTREME_SIGNAL** (total=245): execution:trigger_not_confirmed=245
- **LIQUIDATION_REVERSAL** (total=4): execution:trigger_not_confirmed=4
- **LIQUIDITY_SWEEP_REVERSAL** (total=1400): execution:trigger_not_confirmed=501, execution:overextended=463, setup_compat:regime_STRONG_TREND=436
- **MA_CROSS_TREND_SHIFT** (total=2): setup_compat:regime_CLEAN_RANGE=1, execution:trigger_not_confirmed=1
- **MEAN_REVERT** (total=1672): setup_compat:regime_STRONG_TREND=859, execution:overextended=425, setup_compat:regime_WEAK_TREND=369, entry_quality=19
- **MOVER_AVWAP_SCALP** (total=588): execution:overextended=311, execution:trigger_not_confirmed=148, entry_quality=129
- **MOVER_TREND_PULLBACK** (total=12838): execution:trigger_not_confirmed=5648, execution:overextended=4332, entry_quality=2858
- **RANGE_FADE** (total=1915): setup_compat:regime_STRONG_TREND=883, setup_compat:regime_WEAK_TREND=462, setup_compat:regime_VOLATILE_UNSUITABLE=360, execution:overextended=164, context_edge=32, setup_compat:regime_BREAKOUT_EXPANSION=14
- **TREND_PULLBACK_EMA** (total=309): setup_compat:regime_DIRTY_RANGE=124, setup_compat:regime_CLEAN_RANGE=120, entry_quality=43, setup_compat:regime_VOLATILE_UNSUITABLE=22
- **VOLUME_SURGE_BREAKOUT** (total=3): execution:overextended=3
- **WHALE_MOMENTUM** (total=111): execution:trigger_not_confirmed=108, execution:overextended=3

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 85975 | 39.5% |
| TRENDING_UP | 54728 | 25.1% |
| TRENDING_DOWN | 37862 | 17.4% |
| QUIET | 26788 | 12.3% |
| VOLATILE | 12397 | 5.7% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **138**
- Average confidence gap to threshold: **8.83** (samples=138) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ADAUSDT=31, TAOUSDT=26, ENAUSDT=20, FILUSDT=12, AVAXUSDT=9, UNIUSDT=8, LITUSDT=7, LTCUSDT=6, DOTUSDT=5, TAKEUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 3 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 2 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 76 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 75 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 67 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 41 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 57 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 3 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 3 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 26 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | filtered | min_confidence | 42 |
| MEAN_REVERT | kept | min_confidence_pass | 12 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 46 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 28 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 4 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 307 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 635 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 111 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 5826 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 18 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 11 |
| SR_FLIP_RETEST | filtered | min_confidence | 2 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 1 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 24 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 2 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 35 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 4 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 23 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 3 | 58.30 | 61.00 | 2.70 | 21.20 | 18.40 | 20.00 | 3.00 | 9.00 |
| BREAKDOWN_SHORT | kept | 2 | 71.05 | 65.00 | -6.05 | 20.65 | 19.15 | 20.00 | 3.75 | 1.50 |
| DIVERGENCE_CONTINUATION | filtered | 76 | 58.45 | 64.17 | 5.72 | 20.65 | 19.93 | 18.35 | 1.64 | 9.28 |
| DIVERGENCE_CONTINUATION | kept | 75 | 69.76 | 65.00 | -4.76 | 20.42 | 19.60 | 18.27 | 2.53 | 0.87 |
| FAILED_AUCTION_RECLAIM | filtered | 67 | 48.44 | 64.34 | 15.90 | 20.27 | 18.63 | 20.00 | 1.99 | 10.38 |
| FAILED_AUCTION_RECLAIM | kept | 41 | 72.88 | 65.00 | -7.88 | 20.58 | 19.17 | 20.00 | 3.40 | 0.73 |
| FUNDING_EXTREME_SIGNAL | filtered | 57 | 44.62 | 63.26 | 18.64 | 20.88 | 14.39 | 17.01 | 3.91 | 11.25 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 6 | 56.95 | 63.67 | 6.72 | 20.42 | 18.10 | 17.45 | 2.33 | 12.32 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 26 | 69.34 | 65.00 | -4.34 | 21.28 | 19.13 | 18.20 | 2.54 | -0.12 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 70.50 | 65.00 | -5.50 | 20.90 | 18.10 | 15.80 | 0.00 | -1.50 |
| MEAN_REVERT | filtered | 42 | 57.80 | 60.00 | 2.20 | 23.03 | 17.20 | 15.20 | 0.00 | 7.20 |
| MEAN_REVERT | kept | 12 | 69.63 | 65.00 | -4.63 | 19.44 | 16.38 | 14.19 | 0.00 | 0.60 |
| MOVER_AVWAP_SCALP | filtered | 78 | 62.23 | 32.46 | -29.77 | 20.89 | 11.73 | 15.80 | 5.07 | 7.90 |
| MOVER_AVWAP_SCALP | kept | 307 | 79.26 | 65.00 | -14.26 | 20.05 | 15.66 | 15.80 | 4.31 | 2.05 |
| MOVER_TREND_PULLBACK | filtered | 746 | 57.19 | 63.95 | 6.76 | 20.41 | 18.72 | 15.80 | 3.78 | 13.29 |
| MOVER_TREND_PULLBACK | kept | 5826 | 76.62 | 65.00 | -11.62 | 20.02 | 18.77 | 15.80 | 4.50 | 1.57 |
| QUIET_COMPRESSION_BREAK | filtered | 18 | 49.47 | 65.00 | 15.53 | 20.97 | 19.01 | 20.00 | 0.00 | 18.99 |
| QUIET_COMPRESSION_BREAK | kept | 11 | 72.19 | 65.00 | -7.19 | 21.03 | 19.09 | 20.00 | 0.00 | 2.04 |
| SR_FLIP_RETEST | filtered | 2 | 64.80 | 65.00 | 0.20 | 22.10 | 20.00 | 15.20 | 2.50 | 5.00 |
| SR_FLIP_RETEST | kept | 1 | 67.80 | 65.00 | -2.80 | 23.90 | 20.00 | 15.20 | 2.50 | 2.00 |
| TREND_PULLBACK_EMA | filtered | 26 | 49.25 | 63.46 | 14.21 | 20.84 | 19.59 | 18.82 | 5.50 | 21.78 |
| TREND_PULLBACK_EMA | kept | 35 | 76.69 | 65.00 | -11.69 | 20.36 | 19.70 | 17.90 | 4.99 | 2.26 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 61.10 | 65.00 | 3.90 | 20.77 | 16.60 | 20.00 | 4.38 | 5.95 |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 76.15 | 65.00 | -11.15 | 19.58 | 17.81 | 20.00 | 4.76 | 3.12 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 3 | 58.30 | 17.00 | 14.00 | 12.00 | 14.00 | 5.00 | 2.30 | 3.00 |
| BREAKDOWN_SHORT | kept | 2 | 71.05 | 17.00 | 16.00 | 12.00 | 12.50 | 5.00 | 6.30 | 3.75 |
| DIVERGENCE_CONTINUATION | filtered | 76 | 58.45 | 23.21 | 14.84 | 4.03 | 12.01 | 4.81 | 8.04 | 1.64 |
| DIVERGENCE_CONTINUATION | kept | 75 | 69.76 | 23.19 | 16.53 | 3.48 | 12.17 | 5.01 | 8.79 | 2.53 |
| FAILED_AUCTION_RECLAIM | filtered | 67 | 48.44 | 20.73 | 17.22 | 6.18 | 14.12 | 5.87 | 5.02 | 1.99 |
| FAILED_AUCTION_RECLAIM | kept | 41 | 72.88 | 22.02 | 16.83 | 5.41 | 12.90 | 6.07 | 6.96 | 3.40 |
| FUNDING_EXTREME_SIGNAL | filtered | 57 | 44.62 | 24.72 | 12.39 | 5.47 | 12.33 | 7.46 | 3.81 | 3.91 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 6 | 56.95 | 21.00 | 14.00 | 6.50 | 14.67 | 5.83 | 4.95 | 2.33 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 26 | 69.34 | 23.23 | 15.23 | 4.85 | 12.19 | 5.71 | 5.59 | 2.54 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 70.50 | 21.00 | 14.00 | 6.00 | 15.50 | 5.00 | 9.00 | 0.00 |
| MEAN_REVERT | filtered | 42 | 57.80 | 17.00 | 14.00 | 15.00 | 12.00 | 5.00 | 2.00 | 0.00 |
| MEAN_REVERT | kept | 12 | 69.63 | 21.00 | 17.33 | 6.75 | 12.92 | 5.00 | 7.23 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 78 | 62.23 | 17.62 | 18.05 | 8.90 | 14.14 | 5.82 | 3.64 | 5.07 |
| MOVER_AVWAP_SCALP | kept | 307 | 79.26 | 19.03 | 18.23 | 11.95 | 13.80 | 7.14 | 8.15 | 4.31 |
| MOVER_TREND_PULLBACK | filtered | 746 | 57.19 | 18.07 | 18.01 | 7.78 | 12.33 | 5.78 | 8.64 | 3.78 |
| MOVER_TREND_PULLBACK | kept | 5826 | 76.62 | 18.78 | 18.01 | 7.98 | 13.19 | 6.55 | 9.36 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 18 | 49.47 | 18.33 | 18.00 | 12.33 | 14.00 | 4.94 | 5.85 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 11 | 72.19 | 19.91 | 16.91 | 12.27 | 14.27 | 5.86 | 6.91 | 0.00 |
| SR_FLIP_RETEST | filtered | 2 | 64.80 | 23.00 | 18.00 | 3.00 | 14.00 | 5.00 | 4.30 | 2.50 |
| SR_FLIP_RETEST | kept | 1 | 67.80 | 23.00 | 18.00 | 3.00 | 14.00 | 5.00 | 4.30 | 2.50 |
| TREND_PULLBACK_EMA | filtered | 26 | 49.25 | 12.38 | 18.08 | 7.90 | 14.81 | 5.60 | 8.72 | 5.50 |
| TREND_PULLBACK_EMA | kept | 35 | 76.69 | 20.20 | 18.00 | 7.50 | 14.77 | 6.99 | 9.33 | 4.99 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 61.10 | 17.00 | 17.00 | 13.50 | 12.50 | 5.00 | 8.93 | 4.38 |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 76.15 | 19.09 | 16.96 | 12.26 | 12.83 | 5.26 | 9.43 | 4.76 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 3 | 58.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.00 | **6.00** |
| BREAKDOWN_SHORT | kept | 2 | 71.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 76 | 58.45 | 0.00 | 0.00 | 0.85 | 0.00 | 0.09 | 0.08 | 0.00 | 0.00 | **1.02** |
| DIVERGENCE_CONTINUATION | kept | 75 | 69.76 | 0.00 | 0.00 | 0.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.98** |
| FAILED_AUCTION_RECLAIM | filtered | 67 | 48.44 | 0.00 | 0.00 | 1.34 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.34** |
| FAILED_AUCTION_RECLAIM | kept | 41 | 72.88 | 0.00 | 0.00 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.20** |
| FUNDING_EXTREME_SIGNAL | filtered | 57 | 44.62 | 0.00 | 0.00 | 4.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.53** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 6 | 56.95 | 0.00 | 0.00 | 0.00 | 0.00 | 5.60 | 0.00 | 0.00 | 0.00 | **5.60** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 26 | 69.34 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 70.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 42 | 57.80 | 0.00 | 0.00 | 0.00 | 0.00 | 7.20 | 0.00 | 0.00 | 0.00 | **7.20** |
| MEAN_REVERT | kept | 12 | 69.63 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | 0.00 | 0.00 | 0.00 | **0.60** |
| MOVER_AVWAP_SCALP | filtered | 78 | 62.23 | 0.00 | 0.00 | 0.49 | 0.00 | 3.54 | 0.00 | 0.00 | 2.32 | **6.35** |
| MOVER_AVWAP_SCALP | kept | 307 | 79.26 | 0.54 | 0.00 | 0.00 | 0.00 | 0.91 | 0.06 | 0.00 | 0.11 | **1.62** |
| MOVER_TREND_PULLBACK | filtered | 746 | 57.19 | 2.81 | 0.00 | 2.12 | 0.00 | 0.92 | 0.09 | 0.00 | 0.18 | **6.12** |
| MOVER_TREND_PULLBACK | kept | 5826 | 76.62 | 0.09 | 0.00 | 0.29 | 0.00 | 0.07 | 0.02 | 0.00 | 0.00 | **0.47** |
| QUIET_COMPRESSION_BREAK | filtered | 18 | 49.47 | 7.50 | 0.00 | 4.00 | 0.00 | 0.96 | 0.00 | 0.00 | 4.20 | **16.66** |
| QUIET_COMPRESSION_BREAK | kept | 11 | 72.19 | 0.00 | 0.00 | 2.62 | 0.00 | 0.78 | 0.00 | 0.00 | 0.00 | **3.40** |
| SR_FLIP_RETEST | filtered | 2 | 64.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 1 | 67.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 26 | 49.25 | 0.00 | 0.00 | 4.65 | 0.00 | 3.23 | 0.38 | 0.00 | 0.00 | **8.26** |
| TREND_PULLBACK_EMA | kept | 35 | 76.69 | 0.00 | 0.00 | 1.23 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | **1.57** |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 61.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| VOLUME_SURGE_BREAKOUT | kept | 23 | 76.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **233491 held of 1296170 seen** across 21 strategies; 5283 cells past the sample floor; **2977 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51963 | 660/51303/0 | 46% | -0.12 | LONDON/MARKUP/NORMAL/BTC_FALLING/MAJOR (+1.14R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.24R) |
| MOVER_AVWAP_SCALP | 29426 | 257/29169/0 | 44% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19512 | 322/19190/0 | 47% | -0.10 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18547 | 452/18095/0 | 40% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 17149 | 116/17033/0 | 41% | -0.26 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 16238 | 270/15968/0 | 43% | -0.31 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10983 | 685/10298/0 | 48% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SR_FLIP_RETEST | 9220 | 49/9171/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_MEAN_REVERT | 9076 | 0/0/9076 | 41% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.64R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SHADOW_RANGE_FADE | 8783 | 0/0/8783 | 35% | -0.15 | ASIA/MARKUP/COMPRESSED/BTC_RISING (+0.44R) | LONDON/QUIET/EXPANDED/BTC_RISING (-1.13R) |
| SHADOW_FUNDING_FADE | 8666 | 0/0/8666 | 36% | -0.38 | OVERLAP/MARKDOWN/COMPRESSED/BTC_RISING (+0.14R) | OFF_HOURS/QUIET/COMPRESSED/BTC_FALLING (-0.93R) |
| MEAN_REVERT | 7086 | 105/6981/0 | 39% | -0.28 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.45R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6401 | 12/6389/0 | 32% | -0.43 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5787 | 8/5779/0 | 46% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5695 | 0/5695/0 | 34% | -0.24 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/CASCADE/BTC_NEUTRAL/MIDCAP (-1.19R) |
| RANGE_FADE | 4034 | 6/4028/0 | 47% | +0.09 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.68R) |
| SHADOW_CASCADE_REVERSAL | 2231 | 0/0/2231 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.16R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.83R) |
| BREAKDOWN_SHORT | 1460 | 164/1296/0 | 36% | -0.27 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+0.95R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 634 | 0/634/0 | 32% | -0.36 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 360 | 62/298/0 | 44% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.75R (n=21, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.68R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 740 | 31% / -0.47R | 740 | 53% / -0.09R | +0.38 | **ATR** |
| LIQUIDATION_REVERSAL | 47 | 23% / -0.68R | 47 | 43% / -0.41R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1937 | 40% / -0.33R | 1937 | 52% / -0.07R | +0.26 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2910 | 46% / -0.30R | 2910 | 58% / -0.10R | +0.20 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 358 | 36% / -0.18R | 358 | 47% / -0.03R | +0.15 | **ATR** |
| SR_FLIP_RETEST | 1153 | 48% / -0.26R | 1153 | 53% / -0.12R | +0.14 | **ATR** |
| WHALE_MOMENTUM | 718 | 48% / -0.27R | 718 | 51% / -0.16R | +0.11 | **ATR** |
| MA_CROSS_TREND_SHIFT | 113 | 49% / -0.10R | 113 | 54% / +0.01R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 135 | 43% / -0.12R | 135 | 47% / -0.02R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3666 | 48% / -0.13R | 3666 | 54% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10300 | 50% / -0.09R | 10300 | 56% / -0.01R | +0.08 | **ATR** |
| RANGE_FADE | 254 | 40% / -0.09R | 254 | 46% / -0.02R | +0.07 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2326 | 43% / -0.19R | 2326 | 44% / -0.13R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2871 | 48% / -0.11R | 2871 | 54% / -0.04R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 2057 | 49% / -0.08R | 2057 | 49% / -0.07R | +0.00 | **ATR** |
| MEAN_REVERT | 674 | 45% / -0.18R | 674 | 44% / -0.18R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13262 | 29% | -0.16R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3666 | 52% | -0.02R | 257 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 225 | 46% | -0.04R | 95 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2475 | 34% / -0.15R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3364 | 40% / -0.14R | +0.87 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4352 | 37% / -0.15R | +0.70 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12412 | 38% / -0.01R | +0.52 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3256 | 36% / -0.10R | +0.18 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 246 | 33% / -0.34R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1986 | 37% / -0.12R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1999 | 33% / -0.25R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 533 | 34% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 882 | 32% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 554 | 47% / -0.11R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 218 | 43% / +0.07R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 189 | 40% / -0.09R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 980 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 175 | 32% / +0.14R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 62 | 34% / -0.64R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 91/6) (sustained 91 cycles)
- **ALERT** `range_fade_emission` — 2205 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.09R over n=4028, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 89/6) (sustained 89 cycles)
- **ALERT** `tuned_variants` — 130 non-stamps — atr_arm_uncomputable=130 (seen=5294 stamped=436 skipped=4728) (streak 89/6) (sustained 89 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 47 fed / 0 quiet / 0 never delivered of 47 subscribed; 12463094 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 21 arms current, none stalled; covering 2045/2045 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 178h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 27 arms current, none stalled; covering 1049/1049 signals (100%) | 0 |
| auto_dispatch | ok | 10 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=10. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 63/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 44834.90 | 0 |
| candle_coverage | ok | 77/77 symbols with ≥20 15m candles, 77/77 updated within 45m [fresh=77; 75 Tier-1 futures + 2 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1160 dup bars, 0 undedupable; ws 1 out-of-order, 316 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +37 / upstream +25 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1160/1179 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | violating | 1 of 46 open dark rows are not being advanced (worst: LUMIAUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 57/120) | 57 |
| dark_sar_arms | ok | no open arms; covering 1154/1173 signals (98%) | 0 |
| depth_feed | ok | 47/47 books fresh (stale 0, never 0, thin 0); 3978054 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.79R (bound 0.3) (streak 91/6) | 91 |
| emission_controller | ok | last cycle 446s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=491, MOVER_AVWAP_SCALP=314, MOVER_TREND_PULLBACK=4276, RANGE_FADE=863, TREND_PULLBACK_EMA=56), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=130. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 1/6) | 1 |
| firestore_read_budget | ok | 1,260 reads/day of 50,000 [engine 1,260, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 5437 sealed bars over 47 symbols; 1734 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +3 / upstream +620 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 3988 frozen value(s) avoided; 22297 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.28R over n=6981 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +58 / upstream +620 | 0 |
| mover_admission_metadata | ok | 973 symbols known, 264 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 2 held, 2 with scan counts, 2 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 3 locked / 3 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2316 rows held, 4451275 evicted (sampled: execution:trigger_not_confirmed 299/1550917, execution:overextended 299/1350485, setup_compat:regime_STRONG_TREND 299/792744) | 0 |
| price_action_lane | ok | 147642 evaluated, 263 emitted; layer1 263 stamped / 0 blind; cooldown=19737, delta_opposed=12843, no_footprint=74355, no_opposing_target=11, no_sweep=28483, rr_below_floor=11950 | 0 |
| promoted_pair_integrity | ok | 2/2 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 2205 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.09R over n=4028, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 89/6) | 89 |
| range_fade_path | ok | output +135 / upstream +620 | 0 |
| sar_alignment_crosscheck | ok | 152/6293 disagreed (2.4%) | 0 |
| sar_exit_shadow | violating | upstream +620 but output +0 (streak 1/6) | 1 |
| sar_hold_arm | ok | 1757 held arms settled, 243 unscored, 27 still walking (24 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 6/22 unfetchable (27%); top cause: located bar does not contain the stamp; symbols: BANKUSDT, EDENUSDT, FFUSDT, FIGHTUSDT, MONUSDT | 0 |
| sar_live_arms | ok | 27 arms current, none stalled; covering 1048/1048 signals (100%) | 0 |
| sar_refresh_budget | ok | 25 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 422 records await one (16 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 61.44s, worst 408.42s over 3875 lifetime cycles; lifetime 120 over 60s, 52 over 120s (plus 1/0 during boot warm-up, not counted); recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 5.49s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 85819 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 7m ago | 0 |
| snapshot_writer | ok | last cycle 15s ago (52.4s to run, worst 235.24s), 606 overrun(s) of 1901 cycles, TTL 900s; slowest desk=27.9s, engine_state=4.91s, alerts=3.18s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=13683, gate reads=1, withheld=13683) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +78 / upstream +620 | 0 |
| structural_snap | ok | 6000/6000 measured, 41 blind, 0 levels moved (refusals: redetect_cooldown=2659) | 0 |
| structural_veto_lane | ok | 2962 stamped; 0 with no readable level book, 17 with clear air ahead, 2240 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +620 / upstream +25 | 0 |
| tuned_variants | violating | 130 non-stamps — atr_arm_uncomputable=130 (seen=5294 stamped=436 skipped=4728) (streak 89/6) | 89 |
| unlock_shorts | ok | 18 open, 43 scheduled, calendar 10.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1264272`
- `Path funnel` emissions: `48`
- `Regime distribution` emissions: `48`
- `QUIET_SCALP_BLOCK` events: `138`
- `confidence_gate` events: `7486`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **342**
- Total REST-fallback activations: **12**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 12 | 8529 | 60948 | 84754 | 0 |
| futures_aggtrade | 165 | 3794 | 30730 | 94315 | 0 |
| futures_depth | 164 | 3773 | 26082 | 66975 | 0 |
| futures_liq | 1 | 5082 | 5082 | 5082 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 12 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=148215] state[populated=148215] buckets[many=148179, some=36] sources[none] quality[none]
- funding_rate: presence[absent=27605, present=120610] state[empty=27605, populated=120610] buckets[few=120610, none=27605] sources[none] quality[none]
- liquidation_clusters: presence[absent=109396, present=38819] state[empty=109396, populated=38819] buckets[few=31883, none=109396, some=6936] sources[none] quality[none]
- oi_snapshot: presence[absent=26667, present=121548] state[empty=26667, populated=121548] buckets[few=639, many=118944, none=26667, some=1965] sources[none] quality[none]
- order_book: presence[absent=61631, present=86584] state[populated=86584, unavailable=61631] buckets[few=86584, none=61631] sources[book_ticker=86584, unavailable=61631] quality[none=61631, top_of_book_only=86584]
- orderblocks: presence[absent=148215] state[empty=148215] buckets[none=148215] sources[measured_dark=148215] quality[none]
- recent_ticks: presence[present=148215] state[populated=148215] buckets[many=148215] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `8.766833543777466` sec
- Median create→first breach: `8095.165554046631` sec
- Median create→terminal: `8095.371984958649` sec
- Median first breach→terminal: `8.952617645263672e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 5.3}, "under_180s": {"count": 2, "pct": 5.3}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 2.6}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 5 | 5 | 0.8000000000000035 | 1.296477495107634 | 0.8616520756689552 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 1.7253029832193831 | 1.6775120905842034 | 1.0284891494394752 | 1 | 0 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 3.0471052573397923 | 3.0 | 1.0157017524465974 | 1 | 0 |
| MOVER_AVWAP_SCALP | 5 | 5 | 2.1765915438701513 | 1.855464990340494 | 0.9053072719305614 | 1 | 4 |
| MOVER_TREND_PULLBACK | 20 | 20 | 2.3358180919516327 | 2.4067073259412215 | 1.135003775109602 | 13 | 7 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 1.1463204252892485 | 1.2786628872152255 | 0.916983892667379 | 0 | 5 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 5 | 1.600000000000007 | 1.600000000000007 | 1 | 0 | 0 | 1 | 0 | 3 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 7.636730888750781 | 8.059805779987576 | 1 | 1 | 0 | 0 | 0 | 0 |
| MA_CROSS_TREND_SHIFT | 1 | 20.525357307514984 | 4.045205163669883 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 5 | 2.176591345443799 | 2.5196489288997466 | 4 | 1 | 0 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 20 | 3.237398463591872 | 2.813861741454535 | 7 | 3 | 2 | 12 | 3 | 1 |
| QUIET_COMPRESSION_BREAK | 6 | 2.865798334446815 | 2.31984855741409 | 0 | 0 | 0 | 3 | 0 | 3 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 5 | 5 | 0.0 | 60.0 | 0.0 | 0.0 | -0.4314 | 11445.970360994339 | 11445.97043299675 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 10.1263 | 4512.637935876846 | 4514.140033006668 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -3.0471 | 14568.28260397911 | 14568.282694101334 |
| MOVER_AVWAP_SCALP | 5 | 5 | 40.0 | 40.0 | 40.0 | 0.0 | 0.4908 | 8397.217555046082 | 8397.217591047287 |
| MOVER_TREND_PULLBACK | 20 | 20 | 50.0 | 20.0 | 50.0 | 0.0 | 0.567 | 5901.402550458908 | 5901.854639530182 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 33.3 | 50.0 | 33.3 | 0.0 | 0.4415 | 13228.402345061302 | 13228.402387022972 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 130 | 1 | 101 | 0.0 | 0.0 | None | None | 29 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 404 | 18 | 265 | 0.0 | 0.0 | None | None | 139 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-40`
- Gating Δ: `7829`
- No-generation Δ: `-148012`
- Fast failures Δ: `-1`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -0.7605, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": 0.7605, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -2.6457, "current_avg_pnl": -0.4314, "current_win_rate": 0.0, "previous_avg_pnl": 2.2143, "previous_win_rate": 100.0, "win_rate_delta": -100.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 11.035, "current_avg_pnl": 10.1263, "current_win_rate": 0.0, "previous_avg_pnl": -0.9087, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -0.2957, "current_avg_pnl": 0.4908, "current_win_rate": 40.0, "previous_avg_pnl": 0.7865, "previous_win_rate": 33.3, "win_rate_delta": 6.7}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.0104, "current_avg_pnl": 0.567, "current_win_rate": 50.0, "previous_avg_pnl": 0.5774, "previous_win_rate": 35.1, "win_rate_delta": 14.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.3198, "current_avg_pnl": 0.4415, "current_win_rate": 33.3, "previous_avg_pnl": 0.7613, "previous_win_rate": 40.0, "win_rate_delta": -6.7}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -12, "geometry_changed_delta": 0, "geometry_preserved_delta": -73, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -8516.58, "median_terminal_delta_sec": -8518.64, "sl_rate_delta": 0.0, "win_rate_delta": -100.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -12, "geometry_changed_delta": 0, "geometry_preserved_delta": -71, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -9139.82, "median_terminal_delta_sec": -9139.82, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **FAILED_AUCTION_RECLAIM**
- Most promising healthy path: **MOVER_TREND_PULLBACK**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **FAILED_AUCTION_RECLAIM**
