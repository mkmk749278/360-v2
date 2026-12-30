# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `3` sec (warning=False)
- Latest performance record age: `889` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 17 | 17 | 13 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 11882 | 11882 | 10669 | 13 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 67241 | 67272 | 4 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 70975 | 70975 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 70446 | 67153 | 3805 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 71012 | 70288 | 813 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 70589 | 70389 | 234 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 60823 | 60848 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 71106 | 71148 | 7 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 71163 | 68280 | 3967 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 71260 | 76892 | 645 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 67279 | 62033 | 9162 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 70203 | 70203 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 70979 | 71005 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 70392 | 70112 | 332 | 0 | 0 | 0 | low-sample (compression_not_detected) |
| EVAL::RANGE_FADE | 72265 | 70763 | 2046 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 69966 | 70167 | 177 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 60178 | 57160 | 3359 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 60530 | 60154 | 490 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 67188 | 67225 | 7 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 60851 | 60880 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2448 | 2448 | 2158 | 7 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 873 | 873 | 271 | 7 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 2 | 2 | 1 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 14343 | 14343 | 13797 | 22 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 12 | 12 | 5 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 9388 | 9388 | 6746 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1440 | 1440 | 497 | 39 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 23451 | 23451 | 11477 | 289 | active-low-quality (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 1220 | 1220 | 570 | 42 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4892 | 4892 | 3922 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 554 | 554 | 179 | 5 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 2084 | 2084 | 1807 | 26 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 13 | 13 | 3 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=67272): breakout_not_found=33987, basic_filters_failed=20082, move_not_fresh=8909, breakout_stale=3420, retest_proximity_failed=691, volume_spike_missing=177, move_exhausted=6
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=70975): cls_disabled_merged_into_lsr=70975
- **EVAL::DIVERGENCE_CONTINUATION** (total=67153): cvd_divergence_failed=28673, basic_filters_failed=18946, h1_trend_not_aligned=13109, ema_alignment_reject=5481, retest_proximity_failed=661, missing_fvg_or_orderblock=283
- **EVAL::FAILED_AUCTION_RECLAIM** (total=70288): auction_not_detected=43318, basic_filters_failed=18721, reclaim_hold_failed=3686, tail_too_small=2551, regime_blocked=1997, rsi_reject=15
- **EVAL::FUNDING_EXTREME** (total=70389): funding_not_extreme=46341, basic_filters_failed=18557, ema_alignment_reject=2089, missing_funding_rate=1541, rsi_reject=1262, cvd_divergence_failed=286, momentum_reject=259, missing_fvg_or_orderblock=54
- **EVAL::LIQUIDATION_REVERSAL** (total=60848): cascade_threshold_not_met=41521, basic_filters_failed=18588, cvd_divergence_failed=359, rsi_reject=339, missing_fvg_or_orderblock=34, volume_spike_missing=7
- **EVAL::MA_CROSS_TREND_SHIFT** (total=71148): no_ma_cross=51350, basic_filters_failed=18972, ma_cross_cooldown=522, ma_cross_htf_misaligned=304
- **EVAL::MEAN_REVERT** (total=68280): no_extension=57607, basic_filters_failed=10673
- **EVAL::MOVER_AVWAP_SCALP** (total=76892): no_avwap_tag=26082, no_mover_leg=21558, basic_filters_failed=20432, avwap_slope_against=6462, avwap_reclaim_no_volume=1447, no_avwap_reclaim=880, anchor_too_recent=31
- **EVAL::MOVER_TREND_PULLBACK** (total=62033): mover_run_too_small=29094, basic_filters_failed=20255, no_reclaim=11246, no_pullback_tag=1438
- **EVAL::OPENING_RANGE_BREAKOUT** (total=70203): feature_disabled=70203
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=71005): regime_blocked=53042, breakout_not_found=10800, basic_filters_failed=5322, adx_reject=1804, ema_alignment_reject=37
- **EVAL::QUIET_COMPRESSION_BREAK** (total=70112): compression_not_detected=26583, regime_blocked=19858, basic_filters_failed=13384, breakout_not_detected=9412, volume_confirmation_failed=806, rsi_reject=61, missing_fvg_or_orderblock=8
- **EVAL::RANGE_FADE** (total=70763): no_range_edge=60085, basic_filters_failed=10678
- **EVAL::SR_FLIP_RETEST** (total=70167): flip_close_not_confirmed=43035, basic_filters_failed=18691, retest_out_of_zone=2070, regime_blocked=1964, h1_break_not_confirmed=1631, long_break_volume_thin=1497, reclaim_hold_failed=873, long_acceptance_not_held=164, ema_alignment_reject=137, wick_quality_failed=66, whipsaw_flip=28, missing_fvg_or_orderblock=11
- **EVAL::STANDARD** (total=57160): momentum_reject=17498, adx_reject=15817, basic_filters_failed=7857, sweeps_not_detected=6509, macd_reject=5855, ema_alignment_reject=2588, htf_poi_unanchored=843, rsi_reject=101, invalid_sl_geometry=87, mtf_reject=5
- **EVAL::TREND_PULLBACK** (total=60154): h1_trend_not_aligned=17090, basic_filters_failed=10827, ema_alignment_reject=10354, h1_pullback_not_confirmed=7216, ema_not_tested_prev=4152, no_ema_reclaim_close=4076, body_conviction_fail=2758, rsi_reject=1974, prev_already_below_emas=681, prev_already_above_emas=369, no_prev_high_break=237, no_prev_low_break=235, momentum_flat=99, momentum_reject=37, missing_fvg_or_orderblock=37, ema21_not_tagged=12
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=67225): breakout_not_found=38837, basic_filters_failed=20080, move_not_fresh=5363, breakout_stale=2189, retest_proximity_failed=647, volume_spike_missing=75, missing_fvg_or_orderblock=33, move_exhausted=1
- **EVAL::WHALE_MOMENTUM** (total=60880): momentum_reject=42428, recent_ticks_insufficient=13619, basic_filters_failed=4833

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=598): setup_compat:regime_VOLATILE_UNSUITABLE=585, setup_compat:regime_BREAKOUT_EXPANSION=13
- **FAILED_AUCTION_RECLAIM** (total=427): setup_compat:regime_STRONG_TREND=223, execution:overextended=160, setup_compat:regime_VOLATILE_UNSUITABLE=44
- **FUNDING_EXTREME_SIGNAL** (total=654): execution:trigger_not_confirmed=654
- **LIQUIDATION_REVERSAL** (total=2): execution:trigger_not_confirmed=2
- **LIQUIDITY_SWEEP_REVERSAL** (total=3031): execution:overextended=1295, execution:trigger_not_confirmed=991, setup_compat:regime_STRONG_TREND=745
- **MA_CROSS_TREND_SHIFT** (total=11): setup_compat:regime_DIRTY_RANGE=5, execution:trigger_not_confirmed=3, setup_compat:regime_CLEAN_RANGE=1, execution:overextended=1, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=3532): setup_compat:regime_STRONG_TREND=1446, setup_compat:regime_WEAK_TREND=1353, execution:overextended=719, entry_quality=14
- **MOVER_AVWAP_SCALP** (total=900): execution:overextended=696, entry_quality=137, execution:trigger_not_confirmed=67
- **MOVER_TREND_PULLBACK** (total=11627): execution:trigger_not_confirmed=5446, execution:overextended=4579, entry_quality=1602
- **RANGE_FADE** (total=1439): setup_compat:regime_STRONG_TREND=615, setup_compat:regime_WEAK_TREND=416, setup_compat:regime_VOLATILE_UNSUITABLE=268, execution:overextended=69, context_edge=56, setup_compat:regime_BREAKOUT_EXPANSION=15
- **TREND_PULLBACK_EMA** (total=1938): setup_compat:regime_CLEAN_RANGE=1155, setup_compat:regime_DIRTY_RANGE=616, setup_compat:regime_VOLATILE_UNSUITABLE=105, entry_quality=62
- **VOLUME_SURGE_BREAKOUT** (total=9): execution:overextended=9

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 177809 | 47.1% |
| QUIET | 81632 | 21.6% |
| TRENDING_DOWN | 52973 | 14.0% |
| TRENDING_UP | 41927 | 11.1% |
| VOLATILE | 23244 | 6.2% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **265**
- Average confidence gap to threshold: **12.89** (samples=265) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: 1000PEPEUSDT=50, TRXUSDT=41, XRPUSDT=25, BTCUSDT=24, ENAUSDT=20, AEVOUSDT=13, BCHUSDT=10, AAVEUSDT=9, ONDOUSDT=8, IDUSDT=8

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 2 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 224 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 5 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 82 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 137 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 26 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 15 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 49 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 1 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 12 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 117 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 19 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 96 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 1 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 157 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 8 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 396 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1952 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 40 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 3293 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 223 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 121 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 197 |
| SR_FLIP_RETEST | filtered | min_confidence | 28 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 24 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 52 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 32 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 21 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 108 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 8 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 2 | 63.40 | 65.00 | 1.60 | 20.95 | 19.10 | 20.00 | 4.50 | 12.10 |
| DIVERGENCE_CONTINUATION | filtered | 229 | 57.21 | 64.65 | 7.44 | 20.87 | 19.93 | 17.71 | 2.23 | 11.43 |
| DIVERGENCE_CONTINUATION | kept | 82 | 69.08 | 65.00 | -4.08 | 21.15 | 19.64 | 17.50 | 1.87 | 2.80 |
| FAILED_AUCTION_RECLAIM | filtered | 163 | 49.16 | 64.46 | 15.30 | 21.01 | 19.81 | 20.00 | 2.16 | 10.83 |
| FAILED_AUCTION_RECLAIM | kept | 15 | 74.89 | 65.00 | -9.89 | 20.68 | 19.48 | 20.00 | 3.03 | 2.93 |
| FUNDING_EXTREME_SIGNAL | filtered | 50 | 46.15 | 63.32 | 17.17 | 20.19 | 14.11 | 17.43 | 3.46 | 9.14 |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 69.33 | 65.00 | -4.33 | 18.93 | 15.30 | 17.04 | 3.17 | 1.25 |
| LIQUIDATION_REVERSAL | filtered | 1 | 61.90 | 10.00 | -51.90 | 19.80 | 8.00 | 16.20 | 6.00 | 10.40 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 136 | 55.96 | 64.56 | 8.60 | 20.10 | 18.83 | 17.70 | 1.69 | 12.58 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 96 | 71.15 | 65.00 | -6.15 | 19.93 | 19.32 | 17.24 | 2.34 | 0.92 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 61.00 | 4.50 | 20.80 | 14.00 | 15.80 | 0.00 | 20.00 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 68.50 | 65.00 | -3.50 | 20.80 | 19.45 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | kept | 1 | 71.00 | 65.00 | -6.00 | 17.20 | 18.20 | 13.80 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 170 | 46.31 | 62.39 | 16.08 | 19.98 | 16.27 | 15.80 | 3.81 | 21.82 |
| MOVER_AVWAP_SCALP | kept | 396 | 78.92 | 65.00 | -13.92 | 20.67 | 16.57 | 15.80 | 4.27 | 4.09 |
| MOVER_TREND_PULLBACK | filtered | 1992 | 55.02 | 64.30 | 9.28 | 19.55 | 18.38 | 15.80 | 3.88 | 18.08 |
| MOVER_TREND_PULLBACK | kept | 3293 | 76.46 | 65.00 | -11.46 | 20.06 | 18.54 | 15.80 | 4.16 | 2.31 |
| QUIET_COMPRESSION_BREAK | filtered | 344 | 50.74 | 64.65 | 13.91 | 22.20 | 18.85 | 20.00 | 0.00 | 12.26 |
| QUIET_COMPRESSION_BREAK | kept | 197 | 74.86 | 65.00 | -9.86 | 20.75 | 19.40 | 20.00 | 0.00 | 1.55 |
| SR_FLIP_RETEST | filtered | 52 | 51.90 | 63.15 | 11.25 | 21.81 | 20.00 | 15.73 | 1.74 | 17.88 |
| SR_FLIP_RETEST | kept | 52 | 70.91 | 65.00 | -5.91 | 21.14 | 20.00 | 15.24 | 2.07 | 4.87 |
| TREND_PULLBACK_EMA | filtered | 53 | 56.63 | 64.92 | 8.29 | 19.20 | 19.82 | 18.26 | 4.39 | 19.82 |
| TREND_PULLBACK_EMA | kept | 108 | 79.65 | 65.00 | -14.65 | 20.55 | 19.92 | 17.56 | 4.78 | 0.38 |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 79.75 | 65.00 | -14.75 | 18.48 | 15.09 | 20.00 | 5.38 | 0.38 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 2 | 63.40 | 21.00 | 16.00 | 12.00 | 11.00 | 5.00 | 6.00 | 4.50 |
| DIVERGENCE_CONTINUATION | filtered | 229 | 57.21 | 22.83 | 12.76 | 4.91 | 12.30 | 5.55 | 8.06 | 2.23 |
| DIVERGENCE_CONTINUATION | kept | 82 | 69.08 | 23.44 | 16.29 | 4.61 | 13.38 | 5.16 | 8.25 | 1.87 |
| FAILED_AUCTION_RECLAIM | filtered | 163 | 49.16 | 19.81 | 16.92 | 6.18 | 14.31 | 6.87 | 5.98 | 2.16 |
| FAILED_AUCTION_RECLAIM | kept | 15 | 74.89 | 23.40 | 17.47 | 8.40 | 13.60 | 5.67 | 6.25 | 3.03 |
| FUNDING_EXTREME_SIGNAL | filtered | 50 | 46.15 | 25.00 | 9.40 | 4.80 | 12.08 | 8.80 | 4.05 | 3.46 |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 69.33 | 23.00 | 14.83 | 6.00 | 11.50 | 7.00 | 5.08 | 3.17 |
| LIQUIDATION_REVERSAL | filtered | 1 | 61.90 | 25.00 | 8.00 | 12.00 | 8.00 | 8.00 | 5.30 | 6.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 136 | 55.96 | 20.78 | 14.03 | 6.24 | 12.84 | 5.45 | 7.52 | 1.69 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 96 | 71.15 | 22.90 | 14.42 | 6.16 | 12.88 | 5.85 | 7.53 | 2.34 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 17.00 | 14.00 | 15.00 | 14.00 | 8.50 | 8.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 68.50 | 17.00 | 14.00 | 4.50 | 15.50 | 7.50 | 10.00 | 0.00 |
| MEAN_REVERT | kept | 1 | 71.00 | 25.00 | 18.00 | 9.00 | 12.00 | 5.00 | 2.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 170 | 46.31 | 19.38 | 18.09 | 12.00 | 14.31 | 6.70 | 6.00 | 3.81 |
| MOVER_AVWAP_SCALP | kept | 396 | 78.92 | 20.14 | 18.07 | 11.64 | 14.16 | 6.22 | 8.71 | 4.27 |
| MOVER_TREND_PULLBACK | filtered | 1992 | 55.02 | 17.88 | 18.01 | 7.85 | 12.36 | 5.81 | 9.19 | 3.88 |
| MOVER_TREND_PULLBACK | kept | 3293 | 76.46 | 19.81 | 18.03 | 7.91 | 12.77 | 6.84 | 9.36 | 4.16 |
| QUIET_COMPRESSION_BREAK | filtered | 344 | 50.74 | 17.95 | 15.41 | 12.39 | 14.06 | 6.74 | 4.81 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 197 | 74.86 | 20.53 | 16.48 | 12.02 | 14.29 | 6.12 | 8.28 | 0.00 |
| SR_FLIP_RETEST | filtered | 52 | 51.90 | 20.23 | 13.38 | 6.00 | 13.94 | 5.74 | 8.75 | 1.74 |
| SR_FLIP_RETEST | kept | 52 | 70.91 | 21.15 | 17.04 | 5.54 | 14.17 | 6.16 | 9.66 | 2.07 |
| TREND_PULLBACK_EMA | filtered | 53 | 56.63 | 15.32 | 18.00 | 8.58 | 14.40 | 6.62 | 9.15 | 4.39 |
| TREND_PULLBACK_EMA | kept | 108 | 79.65 | 19.52 | 18.00 | 7.58 | 14.53 | 6.77 | 9.60 | 4.78 |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 79.75 | 24.00 | 14.50 | 12.00 | 11.00 | 5.00 | 8.25 | 5.38 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 2 | 63.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 229 | 57.21 | 0.00 | 0.00 | 1.41 | 0.00 | 0.85 | 0.00 | 0.00 | 0.00 | **2.26** |
| DIVERGENCE_CONTINUATION | kept | 82 | 69.08 | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.06** |
| FAILED_AUCTION_RECLAIM | filtered | 163 | 49.16 | 0.00 | 0.00 | 2.06 | 0.00 | 0.88 | 0.00 | 0.00 | 0.00 | **2.94** |
| FAILED_AUCTION_RECLAIM | kept | 15 | 74.89 | 0.00 | 0.00 | 2.13 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.13** |
| FUNDING_EXTREME_SIGNAL | filtered | 50 | 46.15 | 0.00 | 0.00 | 6.46 | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 | **7.13** |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 69.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDATION_REVERSAL | filtered | 1 | 61.90 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 136 | 55.96 | 0.00 | 0.00 | 2.21 | 0.00 | 0.32 | 0.00 | 0.00 | 0.00 | **2.53** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 96 | 71.15 | 0.00 | 0.00 | 0.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.23** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 56.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 68.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | kept | 1 | 71.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 170 | 46.31 | 1.59 | 0.00 | 0.28 | 0.00 | 6.04 | 0.00 | 0.00 | 2.19 | **10.10** |
| MOVER_AVWAP_SCALP | kept | 396 | 78.92 | 0.08 | 0.00 | 0.48 | 0.00 | 1.71 | 0.00 | 0.00 | 0.28 | **2.55** |
| MOVER_TREND_PULLBACK | filtered | 1992 | 55.02 | 1.13 | 0.00 | 2.09 | 0.00 | 0.59 | 0.00 | 0.00 | 0.00 | **3.81** |
| MOVER_TREND_PULLBACK | kept | 3293 | 76.46 | 0.18 | 0.00 | 0.96 | 0.00 | 0.21 | 0.00 | 0.00 | 0.00 | **1.35** |
| QUIET_COMPRESSION_BREAK | filtered | 344 | 50.74 | 0.00 | 0.00 | 0.44 | 0.00 | 0.74 | 0.00 | 0.00 | 2.23 | **3.41** |
| QUIET_COMPRESSION_BREAK | kept | 197 | 74.86 | 0.00 | 0.00 | 0.16 | 0.00 | 0.84 | 0.00 | 0.00 | 0.11 | **1.11** |
| SR_FLIP_RETEST | filtered | 52 | 51.90 | 0.00 | 0.00 | 2.95 | 0.00 | 7.29 | 0.00 | 0.00 | 0.12 | **10.36** |
| SR_FLIP_RETEST | kept | 52 | 70.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.23 | 0.00 | 0.00 | 0.00 | **0.23** |
| TREND_PULLBACK_EMA | filtered | 53 | 56.63 | 0.00 | 0.00 | 6.69 | 0.00 | 6.27 | 0.00 | 0.00 | 0.00 | **12.96** |
| TREND_PULLBACK_EMA | kept | 108 | 79.65 | 0.00 | 0.00 | 0.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.15** |
| VOLUME_SURGE_BREAKOUT | kept | 8 | 79.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **53274 held of 95866 seen** across 20 strategies; 1204 cells past the sample floor; **437 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 24593 | 328/24265/0 | 39% | -0.26 | OVERLAP/VOLATILE_EXPANSION/NORMAL/BTC_FALLING (+1.19R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/MIDCAP (-1.16R) |
| MOVER_AVWAP_SCALP | 6257 | 69/6188/0 | 41% | -0.20 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 3178 | 129/3049/0 | 47% | -0.13 | ASIA/RANGE/NORMAL/BTC_NEUTRAL/MAJOR (+0.42R) | LONDON/DISTRIBUTION/NORMAL/BTC_NEUTRAL (-1.11R) |
| DIVERGENCE_CONTINUATION | 2806 | 38/2768/0 | 52% | -0.02 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| FAILED_AUCTION_RECLAIM | 2375 | 90/2285/0 | 39% | -0.27 | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL/MIDCAP (+0.94R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| TREND_PULLBACK_EMA | 2355 | 18/2337/0 | 42% | -0.32 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MAJOR (+1.18R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN (-1.35R) |
| SHADOW_FUNDING_FADE | 2182 | 0/0/2182 | 27% | -0.54 | OVERLAP/MARKDOWN/NORMAL/BTC_FALLING (-0.16R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_MEAN_REVERT | 2136 | 0/0/2136 | 39% | -0.21 | OVERLAP/MARKDOWN/CASCADE/BTC_NEUTRAL (+0.35R) | ASIA/MARKUP/NORMAL/BTC_RISING (-1.12R) |
| LIQUIDITY_SWEEP_REVERSAL | 1868 | 40/1828/0 | 42% | -0.38 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING/MIDCAP (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.41R) |
| SHADOW_RANGE_FADE | 1753 | 0/0/1753 | 34% | -0.22 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.30R) | OVERLAP/QUIET/COMPRESSED/BTC_FALLING (-1.19R) |
| FUNDING_EXTREME_SIGNAL | 946 | 0/946/0 | 34% | -0.50 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.03R) | LONDON/RANGE/NORMAL/BTC_FALLING (-1.34R) |
| SR_FLIP_RETEST | 933 | 2/931/0 | 47% | -0.27 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| MEAN_REVERT | 734 | 12/722/0 | 41% | -0.29 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| VOLUME_SURGE_BREAKOUT | 704 | 0/704/0 | 28% | -0.58 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| SHADOW_CASCADE_REVERSAL | 172 | 0/0/172 | 59% | -0.00 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.00R) | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.00R) |
| RANGE_FADE | 144 | 0/144/0 | 32% | -0.02 | LONDON/DISTRIBUTION/NORMAL/BTC_FALLING (+1.61R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) |
| BREAKDOWN_SHORT | 62 | 16/46/0 | 39% | -0.44 | — | — |
| MA_CROSS_TREND_SHIFT | 42 | 6/36/0 | 48% | -0.25 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 32 | 4/28/0 | 81% | +0.20 | — | — |
| LIQUIDATION_REVERSAL | 2 | 0/2/0 | 0% | -1.12 | — | — |

- **Strongest cells**: `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING` +1.61R (n=19, STRONG); `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN` +1.61R (n=19, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.41R (n=16, NEGATIVE); `TREND_PULLBACK_EMA @ LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN` -1.35R (n=19, NEGATIVE); `FUNDING_EXTREME_SIGNAL @ LONDON/RANGE/NORMAL/BTC_FALLING/MIDCAP` -1.34R (n=15, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 35 | 23% / -0.60R | 35 | 26% / -0.26R | +0.34 | **ATR** |
| TREND_PULLBACK_EMA | 187 | 42% / -0.39R | 187 | 57% / -0.08R | +0.31 | **ATR** |
| SR_FLIP_RETEST | 93 | 43% / -0.31R | 93 | 55% / -0.12R | +0.19 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 266 | 47% / -0.29R | 266 | 55% / -0.13R | +0.16 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 119 | 41% / -0.36R | 119 | 51% / -0.21R | +0.15 | **ATR** |
| MOVER_TREND_PULLBACK | 2437 | 46% / -0.18R | 2437 | 51% / -0.06R | +0.12 | **ATR** |
| FAILED_AUCTION_RECLAIM | 208 | 41% / -0.21R | 208 | 44% / -0.11R | +0.10 | **ATR** |
| MOVER_AVWAP_SCALP | 353 | 52% / -0.05R | 353 | 57% / +0.02R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 255 | 49% / -0.06R | 255 | 55% / +0.00R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 505 | 46% / -0.11R | 505 | 46% / -0.12R | -0.01 | **FIXED** |
| MEAN_REVERT | 59 | 51% / -0.07R | 59 | 51% / -0.07R | +0.00 | **ATR** |
| MA_CROSS_TREND_SHIFT | 14 | 50% / -0.17R | 14 | 50% / -0.16R | — | **MEASURING** |
| RANGE_FADE | 8 | 25% / +0.06R | 8 | 25% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 7 | 43% / -0.42R | 7 | 43% / -0.36R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 4010 | 28% | -0.18R | 263 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 353 | 56% | +0.01R | 113 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 24 | 21% | -0.27R | 21 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 2896 | 36% / -0.05R | +0.75 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 271 | 36% / -0.19R | +0.46 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 427 | 37% / -0.14R | +0.33 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 238 | 34% / -0.15R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 255 | 42% / -0.23R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 120 | 31% / -0.67R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 167 | 32% / -0.16R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 46 | 22% / -0.74R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 21 | 38% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 15 | 33% / -0.42R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 440 | 36% / -0.13R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 66 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 51 | 47% / -0.05R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 7 | 71% / +3.59R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 6 | 33% / -0.45R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 1 | 100% / +1.24R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **0** · boot grace active: True

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 595749 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | boot grace (1 AI governor paired arms could not be advanced this cycle (0 no candles, 1 bars behind; 35 current): HUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | boot grace (3 live ATR-trail arms could not be advanced this cycle (0 no candles, 3 bars behind; 74 current): . Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| auto_dispatch | ok | placed=0 rejected=0 skipped=2 over 2 fan-out(s) to a keyed roster; top reasons: venue:coindcx=2 (gaps: skip 1, empty-roster 0; threshold 5) | 0 |
| binance_ip_weight | ok | peak 177/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48638.00 | 0 |
| candle_coverage | ok | 81/81 symbols with ≥20 15m candles, 81/81 updated within 45m [fresh=81; 75 Tier-1 futures + 6 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1040 dup bars, 0 undedupable; ws 0 out-of-order, 193 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 41 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +76 / upstream +53 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1145/1165 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | ok | boot grace (11 of 97 open dark rows are not being advanced (worst: CATIUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 1/120)) | 0 |
| dark_sar_arms | ok | no open arms; covering 1140/1160 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 103738 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | ok | boot grace (LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+0.56R (bound 0.3) (streak 1/6)) | 0 |
| emission_controller | ok | last cycle 1015s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=1701, MOVER_AVWAP_SCALP=486, MOVER_TREND_PULLBACK=3000, RANGE_FADE=700, TREND_PULLBACK_EMA=113), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | boot grace (entry-quality gate is over its blast-radius cap (70/154 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=81, cvd_aligned=1, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 1/6)) | 0 |
| firestore_read_budget | ok | 1,431 reads/day of 50,000 [engine 1,431, signing 0]; top site keystore.roster_doc at 343/day (engine) | 0 |
| footprint_bars | ok | 960 sealed bars over 40 symbols; 40 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +5 / upstream +793 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 87 frozen value(s) avoided; 0 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.9h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.28R over n=722 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +43 / upstream +793 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 5 held, 5 with scan counts, 5 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 9 locked / 9 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2958 rows held, 4673187 evicted (sampled: execution:trigger_not_confirmed 396/1614079, execution:overextended 397/1408610, setup_compat:regime_STRONG_TREND 396/846028) | 0 |
| price_action_lane | ok | 10985 evaluated, 10 emitted; layer1 10 stamped / 0 blind; cooldown=920, delta_opposed=1613, no_footprint=3453, no_opposing_target=67, no_sweep=3592, rr_below_floor=1330 | 0 |
| promoted_pair_integrity | ok | 6/6 promoted pairs present in universe | 0 |
| range_fade_emission | ok | boot grace (150 detections since last emission (emitted_total=0) — and only 144 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 1/6)) | 0 |
| range_fade_path | ok | output +74 / upstream +793 | 0 |
| sar_alignment_crosscheck | ok | 1/267 disagreed (0.4%) | 0 |
| sar_exit_shadow | ok | output +2 / upstream +793 | 0 |
| sar_hold_arm | ok | 1773 held arms settled, 227 unscored, 76 still walking (62 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 22/85 unfetchable (26%); top cause: gap or duplicate bar in the 15m window; symbols: ALGOUSDT, CCUSDT, CETUSUSDT, DIAUSDT, FHEUSDT +3 more | 0 |
| sar_live_arms | ok | boot grace (3 live SAR arms could not be advanced this cycle (0 no candles, 3 bars behind; 73 current): . Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| sar_refresh_budget | ok | 5 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 4 resolved, 59 still mid-window | 0 |
| scan_cycle | ok | last 20.94s, worst 89.34s over 143 lifetime cycles; lifetime 1 over 60s, 0 over 120s (plus 1/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 0.13s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 3822 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 8s ago (0.15s to run, worst 53.54s), 9 overrun(s) of 79 cycles, TTL 900s; slowest activity=0.23s, alerts=0.12s, signals=0.06s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +83 / upstream +793 | 0 |
| structural_snap | ok | 6000/6000 measured, 35 blind, 0 levels moved (refusals: redetect_cooldown=57) | 0 |
| structural_veto_lane | ok | 69 stamped; 0 with no readable level book, 0 with clear air ahead, 62 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +793 / upstream +53 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | ok | seen=198 stamped=14 skipped=184, residue 0 (none recorded) | 0 |
| unlock_shorts | ok | 14 open, 43 scheduled, calendar 17.2h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1900597`
- `Path funnel` emissions: `48`
- `Regime distribution` emissions: `48`
- `QUIET_SCALP_BLOCK` events: `265`
- `confidence_gate` events: `7455`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **113**
- Total REST-fallback activations: **2**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 2295 | 2295 | 2295 | 0 |
| futures_aggtrade | 106 | 10735 | 41381 | 86129 | 0 |
| futures_depth | 4 | 4099 | 5811 | 10853 | 0 |
| futures_liq | 2 | 2652 | 2652 | 3199 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 2 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=272318] state[populated=272318] buckets[many=272318] sources[none] quality[none]
- funding_rate: presence[absent=15477, present=256841] state[empty=15477, populated=256841] buckets[few=256841, none=15477] sources[none] quality[none]
- liquidation_clusters: presence[absent=149176, present=123142] state[empty=149176, populated=123142] buckets[few=97859, none=149176, some=25283] sources[none] quality[none]
- oi_snapshot: presence[absent=14548, present=257770] state[empty=14548, populated=257770] buckets[many=257770, none=14548] sources[none] quality[none]
- order_book: presence[absent=85201, present=187117] state[populated=187117, unavailable=85201] buckets[few=187117, none=85201] sources[book_ticker=187117, unavailable=85201] quality[none=85201, top_of_book_only=187117]
- orderblocks: presence[absent=272318] state[empty=272318] buckets[none=272318] sources[measured_dark=272318] quality[none]
- recent_ticks: presence[present=272318] state[populated=272318] buckets[many=272318] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.074386835098267` sec
- Median create→first breach: `1823.600371837616` sec
- Median create→terminal: `1823.600392818451` sec
- Median first breach→terminal: `9.107589721679688e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 1, "pct": 1.5}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 2, "pct": 3.1}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 4 | 4 | 1.931455790924653 | 3.0 | 0.675931644525966 | 0 | 4 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 1.10100226830425 | 2.1156074470777932 | 0.440817426321764 | 0 | 3 |
| MOVER_AVWAP_SCALP | 3 | 3 | 1.9423591227897905 | 2.0053640812557765 | 1.1169314674170179 | 2 | 1 |
| MOVER_TREND_PULLBACK | 49 | 49 | 5.285433317007058 | 3.0 | 1.8103769712645705 | 47 | 2 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 1.3850504802799617 | 1.3850504799211611 | 0.9999999983576342 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 4 | 3.862912679726014 | 3.862912679726014 | 0 | 0 | 0 | 0 | 0 | 4 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 3.343976209585168 | 3.445943590817266 | 4 | 1 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 1.9423591230349333 | 2.63257525392427 | 1 | 1 | 0 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 49 | 6.39106289712861 | 4.10475 | 12 | 8 | 2 | 37 | 5 | 0 |
| QUIET_COMPRESSION_BREAK | 5 | 3.4626262004111887 | 3.4626262004111887 | 0 | 0 | 0 | 0 | 0 | 5 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FAILED_AUCTION_RECLAIM | 4 | 4 | 25.0 | 75.0 | 25.0 | 0.0 | -0.828 | 1859.6471300125122 | 1860.3937925100327 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 25.0 | 75.0 | 25.0 | 0.0 | -1.3187 | 936.1401929855347 | 936.1402388811111 |
| MOVER_AVWAP_SCALP | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.6691 | 687.2023820877075 | 687.2024710178375 |
| MOVER_TREND_PULLBACK | 49 | 49 | 32.7 | 32.7 | 32.7 | 0.0 | 0.3763 | 1715.36314702034 | 1715.363165140152 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 20.0 | 20.0 | 20.0 | 0.0 | 1.1037 | 39503.4000120163 | 39503.4000890255 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 554 | 5 | 179 | 0.0 | 0.0 | None | None | 375 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 2084 | 26 | 1807 | 0.0 | 0.0 | None | None | 277 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-126`
- Gating Δ: `-4468`
- No-generation Δ: `-260171`
- Fast failures Δ: `1`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.622, "current_avg_pnl": -0.828, "current_win_rate": 25.0, "previous_avg_pnl": -1.45, "previous_win_rate": 0.0, "win_rate_delta": 25.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 0.3024, "current_avg_pnl": -1.3187, "current_win_rate": 25.0, "previous_avg_pnl": -1.6211, "previous_win_rate": 0.0, "win_rate_delta": 25.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.1787, "current_avg_pnl": -0.6691, "current_win_rate": 33.3, "previous_avg_pnl": 0.5096, "previous_win_rate": 33.3, "win_rate_delta": 0.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.8184, "current_avg_pnl": 0.3763, "current_win_rate": 32.7, "previous_avg_pnl": 1.1947, "previous_win_rate": 40.0, "win_rate_delta": -7.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 1.1474, "current_avg_pnl": 1.1037, "current_win_rate": 20.0, "previous_avg_pnl": -0.0437, "previous_win_rate": 16.7, "win_rate_delta": 3.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 0, "geometry_changed_delta": 0, "geometry_preserved_delta": 108, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -3, "geometry_changed_delta": 0, "geometry_preserved_delta": -111, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
