# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `21` sec (warning=False)
- Latest performance record age: `1792` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 49 | 49 | 27 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5245 | 5245 | 4609 | 18 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 35995 | 36007 | 16 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 39257 | 39257 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 38999 | 37140 | 2103 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 39298 | 38850 | 494 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 38956 | 38856 | 122 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 31245 | 31263 | 2 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 39347 | 39374 | 8 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 39384 | 38171 | 1725 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 39143 | 43591 | 574 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 36030 | 32551 | 6539 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 38690 | 38690 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 39261 | 39293 | 1 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 38983 | 38936 | 61 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 39904 | 38500 | 1818 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 38696 | 38822 | 123 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 30928 | 30051 | 1105 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 31166 | 31001 | 237 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 35950 | 35984 | 4 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 31271 | 31281 | 22 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1414 | 1414 | 1227 | 11 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 364 | 364 | 94 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 16 | 16 | 2 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 6225 | 6225 | 6106 | 12 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 21 | 21 | 7 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4110 | 4110 | 3505 | 0 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1422 | 1422 | 1049 | 42 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 16138 | 16138 | 6588 | 316 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 5 | 5 | 3 | 1 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 245 | 245 | 180 | 8 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3916 | 3916 | 3307 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 366 | 366 | 270 | 2 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 747 | 747 | 619 | 21 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 18 | 18 | 2 | 2 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 778 | 778 | 64 | 0 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=36007): breakout_not_found=17816, basic_filters_failed=10411, move_not_fresh=6009, breakout_stale=1327, retest_proximity_failed=380, volume_spike_missing=64
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=39257): cls_disabled_merged_into_lsr=39257
- **EVAL::DIVERGENCE_CONTINUATION** (total=37140): cvd_divergence_failed=14635, h1_trend_not_aligned=10089, basic_filters_failed=9728, ema_alignment_reject=2231, missing_fvg_or_orderblock=248, retest_proximity_failed=209
- **EVAL::FAILED_AUCTION_RECLAIM** (total=38850): auction_not_detected=25056, basic_filters_failed=9458, reclaim_hold_failed=2087, tail_too_small=1307, regime_blocked=908, rsi_reject=34
- **EVAL::FUNDING_EXTREME** (total=38856): funding_not_extreme=27266, basic_filters_failed=9689, ema_alignment_reject=1084, rsi_reject=330, missing_funding_rate=250, momentum_reject=124, cvd_divergence_failed=98, missing_fvg_or_orderblock=15
- **EVAL::LIQUIDATION_REVERSAL** (total=31263): cascade_threshold_not_met=21494, basic_filters_failed=9467, rsi_reject=159, cvd_divergence_failed=135, volume_spike_missing=6, missing_fvg_or_orderblock=2
- **EVAL::MA_CROSS_TREND_SHIFT** (total=39374): no_ma_cross=28676, basic_filters_failed=9742, ma_cross_cooldown=653, ma_cross_htf_misaligned=303
- **EVAL::MEAN_REVERT** (total=38171): no_extension=33086, basic_filters_failed=5085
- **EVAL::MOVER_AVWAP_SCALP** (total=43591): no_avwap_tag=20941, basic_filters_failed=10635, no_mover_leg=8058, avwap_slope_against=2635, avwap_reclaim_no_volume=768, no_avwap_reclaim=549, anchor_too_recent=5
- **EVAL::MOVER_TREND_PULLBACK** (total=32551): mover_run_too_small=13352, basic_filters_failed=10535, no_reclaim=7191, no_pullback_tag=1473
- **EVAL::OPENING_RANGE_BREAKOUT** (total=38690): feature_disabled=38690
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=39293): regime_blocked=16234, breakout_not_found=15615, basic_filters_failed=5078, adx_reject=2300, ema_alignment_reject=66
- **EVAL::QUIET_COMPRESSION_BREAK** (total=38936): regime_blocked=23802, compression_not_detected=9060, basic_filters_failed=4374, breakout_not_detected=1588, volume_confirmation_failed=112
- **EVAL::RANGE_FADE** (total=38500): no_range_edge=33409, basic_filters_failed=5091
- **EVAL::SR_FLIP_RETEST** (total=38822): flip_close_not_confirmed=25056, basic_filters_failed=9439, h1_break_not_confirmed=1306, retest_out_of_zone=919, regime_blocked=901, long_break_volume_thin=856, reclaim_hold_failed=194, long_acceptance_not_held=66, ema_alignment_reject=51, wick_quality_failed=21, whipsaw_flip=8, missing_fvg_or_orderblock=5
- **EVAL::STANDARD** (total=30051): momentum_reject=11856, adx_reject=6163, sweeps_not_detected=4041, basic_filters_failed=3951, ema_alignment_reject=2434, macd_reject=1323, htf_poi_unanchored=261, rsi_reject=17, invalid_sl_geometry=5
- **EVAL::TREND_PULLBACK** (total=31001): h1_trend_not_aligned=11166, h1_pullback_not_confirmed=6239, basic_filters_failed=4060, ema_alignment_reject=3330, ema_not_tested_prev=2206, no_ema_reclaim_close=1706, body_conviction_fail=885, rsi_reject=798, prev_already_below_emas=192, no_prev_low_break=183, prev_already_above_emas=81, no_prev_high_break=75, momentum_flat=44, missing_fvg_or_orderblock=16, ema21_not_tagged=15, momentum_reject=5
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=35984): breakout_not_found=20968, basic_filters_failed=10411, move_not_fresh=3057, breakout_stale=927, retest_proximity_failed=513, volume_spike_missing=91, move_exhausted=11, missing_fvg_or_orderblock=6
- **EVAL::WHALE_MOMENTUM** (total=31281): momentum_reject=24119, recent_ticks_insufficient=4781, basic_filters_failed=2381

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=9): execution:overextended=9
- **DIVERGENCE_CONTINUATION** (total=47): setup_compat:regime_VOLATILE_UNSUITABLE=47
- **FAILED_AUCTION_RECLAIM** (total=638): setup_compat:regime_STRONG_TREND=462, execution:overextended=176
- **FUNDING_EXTREME_SIGNAL** (total=319): execution:trigger_not_confirmed=319
- **LIQUIDATION_REVERSAL** (total=16): execution:trigger_not_confirmed=16
- **LIQUIDITY_SWEEP_REVERSAL** (total=2203): setup_compat:regime_STRONG_TREND=894, execution:trigger_not_confirmed=758, execution:overextended=551
- **MA_CROSS_TREND_SHIFT** (total=12): execution:trigger_not_confirmed=7, setup_compat:regime_DIRTY_RANGE=3, setup_compat:regime_CLEAN_RANGE=2
- **MEAN_REVERT** (total=3809): setup_compat:regime_STRONG_TREND=2560, setup_compat:regime_WEAK_TREND=1050, execution:overextended=197, entry_quality=2
- **MOVER_AVWAP_SCALP** (total=915): execution:overextended=762, execution:trigger_not_confirmed=89, entry_quality=64
- **MOVER_TREND_PULLBACK** (total=6671): execution:trigger_not_confirmed=2861, execution:overextended=2319, entry_quality=1491
- **RANGE_FADE** (total=3066): setup_compat:regime_STRONG_TREND=1512, setup_compat:regime_WEAK_TREND=1296, setup_compat:regime_VOLATILE_UNSUITABLE=161, execution:overextended=93, context_edge=4
- **TREND_PULLBACK_EMA** (total=549): setup_compat:regime_CLEAN_RANGE=360, setup_compat:regime_DIRTY_RANGE=168, entry_quality=15, setup_compat:regime_VOLATILE_UNSUITABLE=6
- **VOLUME_SURGE_BREAKOUT** (total=6): execution:overextended=6
- **WHALE_MOMENTUM** (total=702): execution:trigger_not_confirmed=702

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| TRENDING_DOWN | 63789 | 32.4% |
| RANGING | 54938 | 27.9% |
| TRENDING_UP | 37744 | 19.2% |
| QUIET | 33005 | 16.8% |
| VOLATILE | 7493 | 3.8% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **292**
- Average confidence gap to threshold: **11.83** (samples=292) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: 1000PEPEUSDT=47, SUIUSDT=40, BTCUSDT=36, DOTUSDT=24, AAVEUSDT=22, WLDUSDT=19, ZROUSDT=10, XMRUSDT=8, HBARUSDT=8, LINKUSDT=8

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 11 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 191 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 6 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 92 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 81 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 4 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 43 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 49 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 8 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 9 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 8 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 39 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 3 |
| MEAN_REVERT | filtered | min_confidence | 75 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 80 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 150 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1014 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 226 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2889 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 1 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 36 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 1 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 10 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 2 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 18 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 27 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 8 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 61 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 4 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 10 |
| WHALE_MOMENTUM | filtered | min_confidence | 10 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 11 | 75.42 | 65.00 | -10.42 | 19.47 | 19.23 | 20.00 | 4.82 | 5.11 |
| DIVERGENCE_CONTINUATION | filtered | 197 | 58.18 | 64.72 | 6.54 | 20.10 | 19.94 | 18.13 | 1.89 | 11.56 |
| DIVERGENCE_CONTINUATION | kept | 92 | 69.05 | 65.00 | -4.05 | 19.85 | 19.64 | 18.07 | 0.54 | 4.67 |
| FAILED_AUCTION_RECLAIM | filtered | 85 | 50.53 | 64.95 | 14.42 | 20.64 | 18.73 | 20.00 | 1.85 | 9.68 |
| FAILED_AUCTION_RECLAIM | kept | 43 | 73.28 | 65.00 | -8.28 | 20.37 | 19.72 | 20.00 | 2.77 | 1.09 |
| FUNDING_EXTREME_SIGNAL | filtered | 49 | 45.83 | 63.94 | 18.11 | 20.55 | 13.67 | 16.87 | 4.18 | 8.73 |
| LIQUIDATION_REVERSAL | filtered | 8 | 54.82 | 10.00 | -44.82 | 20.36 | 8.00 | 13.61 | 6.00 | 4.20 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 54.14 | 64.29 | 10.15 | 21.46 | 19.29 | 17.90 | 1.71 | 13.04 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 39 | 70.36 | 65.00 | -5.36 | 20.97 | 17.10 | 18.70 | 1.67 | -0.04 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 45.70 | 61.00 | 15.30 | 23.90 | 14.00 | 15.80 | 0.00 | 20.00 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 70.73 | 65.00 | -5.73 | 20.47 | 19.40 | 15.80 | 0.00 | 2.77 |
| MEAN_REVERT | filtered | 75 | 52.08 | 64.31 | 12.23 | 19.50 | 15.80 | 16.69 | 0.00 | 14.14 |
| MOVER_AVWAP_SCALP | filtered | 85 | 59.30 | 61.76 | 2.46 | 19.70 | 16.31 | 15.80 | 4.85 | 9.55 |
| MOVER_AVWAP_SCALP | kept | 150 | 79.85 | 65.00 | -14.85 | 20.47 | 15.24 | 15.80 | 4.59 | 3.71 |
| MOVER_TREND_PULLBACK | filtered | 1240 | 57.34 | 64.36 | 7.02 | 20.11 | 18.89 | 15.80 | 4.13 | 14.54 |
| MOVER_TREND_PULLBACK | kept | 2889 | 74.98 | 65.00 | -9.98 | 20.34 | 18.59 | 15.80 | 4.21 | 1.67 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 71.50 | 65.00 | -6.50 | 20.90 | 20.00 | 20.00 | 4.50 | 10.00 |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 54.92 | 64.89 | 9.97 | 21.58 | 19.92 | 20.00 | 0.00 | 10.80 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.60 | 65.00 | -7.60 | 21.42 | 19.60 | 20.00 | 0.00 | 3.34 |
| SR_FLIP_RETEST | filtered | 2 | 60.70 | 65.00 | 4.30 | 23.30 | 20.00 | 15.20 | 2.50 | 11.30 |
| SR_FLIP_RETEST | kept | 18 | 66.49 | 65.00 | -1.49 | 20.14 | 20.00 | 15.43 | 2.17 | 8.59 |
| TREND_PULLBACK_EMA | filtered | 35 | 59.47 | 65.00 | 5.53 | 20.52 | 19.84 | 19.00 | 5.66 | 16.77 |
| TREND_PULLBACK_EMA | kept | 61 | 77.01 | 65.00 | -12.01 | 19.81 | 19.83 | 18.08 | 5.35 | 2.00 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 56.10 | 63.00 | 6.90 | 18.98 | 15.30 | 20.00 | 4.75 | 13.00 |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 76.06 | 65.00 | -11.06 | 20.13 | 17.60 | 20.00 | 4.55 | 3.00 |
| WHALE_MOMENTUM | filtered | 11 | 28.72 | 61.36 | 32.64 | 23.95 | 14.00 | 17.00 | 0.00 | 23.26 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 11 | 75.42 | 18.55 | 17.64 | 12.27 | 13.73 | 5.00 | 8.53 | 4.82 |
| DIVERGENCE_CONTINUATION | filtered | 197 | 58.18 | 22.73 | 16.98 | 4.05 | 11.08 | 4.97 | 8.26 | 1.89 |
| DIVERGENCE_CONTINUATION | kept | 92 | 69.05 | 23.52 | 17.78 | 4.83 | 12.70 | 5.78 | 8.77 | 0.54 |
| FAILED_AUCTION_RECLAIM | filtered | 85 | 50.53 | 18.48 | 16.26 | 7.48 | 13.19 | 6.19 | 7.35 | 1.85 |
| FAILED_AUCTION_RECLAIM | kept | 43 | 73.28 | 23.33 | 15.40 | 7.26 | 12.56 | 5.33 | 7.74 | 2.77 |
| FUNDING_EXTREME_SIGNAL | filtered | 49 | 45.83 | 23.69 | 10.04 | 4.78 | 11.43 | 7.09 | 6.20 | 4.18 |
| LIQUIDATION_REVERSAL | filtered | 8 | 54.82 | 25.00 | 8.00 | 14.62 | 8.00 | 5.38 | 7.03 | 6.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 54.14 | 21.12 | 15.65 | 3.53 | 12.18 | 4.82 | 8.14 | 1.71 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 39 | 70.36 | 24.13 | 14.31 | 4.77 | 13.05 | 5.21 | 7.43 | 1.67 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 45.70 | 25.00 | 14.00 | 3.00 | 11.00 | 5.00 | 7.70 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 70.73 | 21.67 | 14.00 | 8.00 | 14.00 | 7.83 | 8.00 | 0.00 |
| MEAN_REVERT | filtered | 75 | 52.08 | 19.77 | 14.00 | 13.08 | 13.00 | 6.04 | 5.73 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 85 | 59.30 | 17.24 | 18.05 | 11.42 | 13.48 | 5.43 | 7.22 | 4.85 |
| MOVER_AVWAP_SCALP | kept | 150 | 79.85 | 20.85 | 18.07 | 11.92 | 13.19 | 7.50 | 7.86 | 4.59 |
| MOVER_TREND_PULLBACK | filtered | 1240 | 57.34 | 18.46 | 18.00 | 8.06 | 11.70 | 6.17 | 9.11 | 4.13 |
| MOVER_TREND_PULLBACK | kept | 2889 | 74.98 | 19.03 | 18.00 | 7.88 | 12.14 | 6.72 | 8.96 | 4.21 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 71.50 | 15.00 | 18.00 | 15.00 | 14.00 | 5.00 | 10.00 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 54.92 | 18.30 | 17.89 | 9.41 | 14.89 | 7.08 | 4.72 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.60 | 17.10 | 17.60 | 13.20 | 14.00 | 7.20 | 8.94 | 0.00 |
| SR_FLIP_RETEST | filtered | 2 | 60.70 | 25.00 | 8.00 | 6.00 | 14.00 | 8.50 | 8.00 | 2.50 |
| SR_FLIP_RETEST | kept | 18 | 66.49 | 22.22 | 18.00 | 4.83 | 14.00 | 5.28 | 8.58 | 2.17 |
| TREND_PULLBACK_EMA | filtered | 35 | 59.47 | 14.86 | 18.00 | 7.50 | 14.34 | 8.54 | 9.06 | 5.66 |
| TREND_PULLBACK_EMA | kept | 61 | 77.01 | 16.77 | 18.00 | 7.82 | 14.08 | 7.80 | 9.55 | 5.35 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 56.10 | 21.00 | 14.00 | 12.00 | 11.00 | 5.00 | 8.85 | 4.75 |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 76.06 | 18.60 | 17.60 | 14.40 | 13.70 | 4.75 | 8.46 | 4.55 |
| WHALE_MOMENTUM | filtered | 11 | 28.72 | 21.36 | 17.09 | 6.27 | 14.00 | 5.95 | 2.30 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 11 | 75.42 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | **0.33** |
| DIVERGENCE_CONTINUATION | filtered | 197 | 58.18 | 0.00 | 0.00 | 1.13 | 0.00 | 0.18 | 0.00 | 0.00 | 0.00 | **1.31** |
| DIVERGENCE_CONTINUATION | kept | 92 | 69.05 | 0.00 | 0.00 | 0.47 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.47** |
| FAILED_AUCTION_RECLAIM | filtered | 85 | 50.53 | 0.00 | 0.00 | 4.22 | 0.00 | 1.16 | 0.00 | 0.00 | 0.00 | **5.38** |
| FAILED_AUCTION_RECLAIM | kept | 43 | 73.28 | 0.00 | 0.00 | 0.19 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.19** |
| FUNDING_EXTREME_SIGNAL | filtered | 49 | 45.83 | 0.00 | 0.00 | 5.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **5.06** |
| LIQUIDATION_REVERSAL | filtered | 8 | 54.82 | 0.00 | 0.00 | 4.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.20** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 54.14 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.35 | 0.00 | 0.00 | **1.95** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 39 | 70.36 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.26 | 0.00 | 0.00 | **0.26** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 45.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 3 | 70.73 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 75 | 52.08 | 0.00 | 0.00 | 0.06 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | **0.16** |
| MOVER_AVWAP_SCALP | filtered | 85 | 59.30 | 0.00 | 0.00 | 2.26 | 0.00 | 3.95 | 0.12 | 0.00 | 0.72 | **7.05** |
| MOVER_AVWAP_SCALP | kept | 150 | 79.85 | 0.00 | 0.00 | 0.23 | 0.00 | 0.96 | 0.00 | 0.00 | 0.86 | **2.05** |
| MOVER_TREND_PULLBACK | filtered | 1240 | 57.34 | 0.58 | 0.00 | 1.32 | 0.00 | 2.80 | 0.29 | 0.00 | 0.00 | **4.99** |
| MOVER_TREND_PULLBACK | kept | 2889 | 74.98 | 0.02 | 0.00 | 0.48 | 0.00 | 0.29 | 0.06 | 0.00 | 0.02 | **0.87** |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 71.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 54.92 | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 | 0.00 | 0.00 | 4.96 | **5.08** |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.43 | 0.00 | 0.00 | 1.08 | **1.51** |
| SR_FLIP_RETEST | filtered | 2 | 60.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 18 | 66.49 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 35 | 59.47 | 0.00 | 0.00 | 1.60 | 0.00 | 2.47 | 0.00 | 0.00 | 0.00 | **4.07** |
| TREND_PULLBACK_EMA | kept | 61 | 77.01 | 0.00 | 0.00 | 0.63 | 0.00 | 0.00 | 0.16 | 0.00 | 0.00 | **0.79** |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 56.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 76.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | **0.60** |
| WHALE_MOMENTUM | filtered | 11 | 28.72 | 0.00 | 0.00 | 0.00 | 0.00 | 1.96 | 0.00 | 0.00 | 0.00 | **1.96** |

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
- Outcomes recorded: **64816 held of 129892 seen** across 21 strategies; 1479 cells past the sample floor; **552 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 28597 | 354/28243/0 | 42% | -0.21 | NY/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL (+1.21R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/MIDCAP (-1.16R) |
| MOVER_AVWAP_SCALP | 7084 | 95/6989/0 | 42% | -0.18 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| DIVERGENCE_CONTINUATION | 3707 | 50/3657/0 | 48% | -0.14 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | NY/MARKUP/EXPANDED/BTC_FALLING (-1.23R) |
| QUIET_COMPRESSION_BREAK | 3634 | 149/3485/0 | 47% | -0.11 | NY/QUIET/NORMAL/BTC_FALLING/MAJOR (+0.94R) | LONDON/DISTRIBUTION/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.07R) |
| FAILED_AUCTION_RECLAIM | 3446 | 107/3339/0 | 43% | -0.16 | LONDON/QUIET/NORMAL/BTC_RISING (+0.93R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| TREND_PULLBACK_EMA | 3164 | 22/3142/0 | 42% | -0.26 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/ALTCOIN (+1.33R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN (-1.35R) |
| SHADOW_FUNDING_FADE | 2774 | 0/0/2774 | 29% | -0.51 | ASIA/RANGE/NORMAL/BTC_RISING (-0.09R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_MEAN_REVERT | 2769 | 0/0/2769 | 37% | -0.24 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.20R) | NY/MARKDOWN/CASCADE/BTC_FALLING (-1.05R) |
| SHADOW_RANGE_FADE | 2480 | 0/0/2480 | 35% | -0.18 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.31R) | OVERLAP/QUIET/COMPRESSED/BTC_FALLING (-1.19R) |
| LIQUIDITY_SWEEP_REVERSAL | 2302 | 53/2249/0 | 48% | -0.32 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING/MIDCAP (+1.11R) | OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL (-1.62R) |
| FUNDING_EXTREME_SIGNAL | 1266 | 0/1266/0 | 36% | -0.40 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL (+1.18R) | LONDON/RANGE/NORMAL/BTC_FALLING (-1.34R) |
| MEAN_REVERT | 984 | 12/972/0 | 52% | -0.07 | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (+1.06R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| SR_FLIP_RETEST | 977 | 2/975/0 | 49% | -0.24 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| VOLUME_SURGE_BREAKOUT | 944 | 0/944/0 | 31% | -0.30 | ASIA/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.42R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| RANGE_FADE | 244 | 0/244/0 | 22% | -0.38 | LONDON/DISTRIBUTION/NORMAL/BTC_FALLING (+1.61R) | ASIA/RANGE/EXPANDED/BTC_NEUTRAL (-1.25R) |
| SHADOW_CASCADE_REVERSAL | 222 | 0/0/222 | 59% | -0.00 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.03R) | ASIA/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (-0.06R) |
| BREAKDOWN_SHORT | 98 | 24/74/0 | 51% | +0.42 | — | — |
| MA_CROSS_TREND_SHIFT | 50 | 6/44/0 | 52% | -0.21 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 34 | 4/30/0 | 76% | +0.15 | — | — |
| WHALE_MOMENTUM | 22 | 0/22/0 | 64% | -0.50 | — | — |
| LIQUIDATION_REVERSAL | 18 | 0/18/0 | 78% | +0.36 | — | — |

- **Strongest cells**: `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING` +1.61R (n=19, STRONG); `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN` +1.61R (n=19, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL/ALTCOIN` -1.62R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OVERLAP/ACCUMULATION/NORMAL/BTC_NEUTRAL` -1.62R (n=15, NEGATIVE); `TREND_PULLBACK_EMA @ LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN` -1.35R (n=19, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 231 | 45% / -0.32R | 231 | 58% / -0.06R | +0.26 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 50 | 28% / -0.38R | 50 | 32% / -0.16R | +0.22 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 149 | 40% / -0.37R | 149 | 51% / -0.21R | +0.16 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 325 | 49% / -0.27R | 325 | 58% / -0.11R | +0.16 | **ATR** |
| SR_FLIP_RETEST | 104 | 48% / -0.25R | 104 | 59% / -0.09R | +0.15 | **ATR** |
| MOVER_TREND_PULLBACK | 3126 | 47% / -0.15R | 3126 | 52% / -0.05R | +0.11 | **ATR** |
| DIVERGENCE_CONTINUATION | 320 | 47% / -0.10R | 320 | 53% / -0.02R | +0.07 | **ATR** |
| MOVER_AVWAP_SCALP | 436 | 52% / -0.06R | 436 | 57% / +0.01R | +0.07 | **ATR** |
| FAILED_AUCTION_RECLAIM | 271 | 42% / -0.14R | 271 | 44% / -0.08R | +0.06 | **ATR** |
| MA_CROSS_TREND_SHIFT | 17 | 59% / -0.07R | 17 | 59% / -0.10R | -0.03 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 597 | 46% / -0.11R | 597 | 46% / -0.12R | -0.01 | **FIXED** |
| MEAN_REVERT | 80 | 51% / -0.02R | 80 | 51% / -0.01R | +0.01 | **ATR** |
| RANGE_FADE | 13 | 23% / -0.10R | 13 | 23% / -0.22R | — | **MEASURING** |
| BREAKDOWN_SHORT | 11 | 55% / -0.01R | 11 | 55% / -0.20R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 2 | 50% / -0.18R | 2 | 50% / -0.15R | — | **MEASURING** |
| WHALE_MOMENTUM | 2 | 0% / -1.13R | 2 | 0% / -0.25R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 5219 | 28% | -0.18R | 281 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 436 | 55% | -0.00R | 131 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 31 | 32% | -0.15R | 26 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 3934 | 36% / -0.08R | +0.73 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 364 | 37% / -0.21R | +0.44 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 548 | 38% / -0.10R | +0.37 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 311 | 37% / -0.02R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 320 | 45% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 156 | 34% / -0.56R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 222 | 33% / -0.10R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 64 | 23% / -0.72R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 25 | 36% / -0.14R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 25 | 44% / -0.06R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 537 | 38% / -0.05R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 74 | 35% / -0.16R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 67 | 51% / +0.06R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 8 | 62% / +3.09R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 9 | 33% / +0.38R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 3 | 67% / +0.30R | — | **MEASURING** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 1 | 0% / -1.59R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **5** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 553/4861 disagreed (11.4%) (streak 42/6) (sustained 42 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=-0.48R (bound 0.3) (streak 42/6) (sustained 42 cycles)
- **ALERT** `mean_revert_emission` — 639 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure -0.06R over n=972, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 42/6) (sustained 42 cycles)
- **ALERT** `tuned_variants` — 27 non-stamps — atr_arm_uncomputable=27 (seen=2094 stamped=358 skipped=1709) (streak 42/6) (sustained 42 cycles)
- **ALERT** `market_brain_cadence` — last review 44.9h ago, one expected every hour (streak 42/2) (sustained 42 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 4404108 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 22 arms current, none stalled; covering 2029/2029 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 46 arms current, none stalled; covering 1034/1034 signals (100%) | 0 |
| auto_dispatch | ok | 12 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=12. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 274/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 46974.50 | 0 |
| candle_coverage | ok | 87/87 symbols with ≥20 15m candles, 87/87 updated within 45m [fresh=87; 75 Tier-1 futures + 12 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 807 dup bars, 0 undedupable; ws 0 out-of-order, 113 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 41 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +41 / upstream +5 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1335/1355 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | violating | 9 of 275 open dark rows are not being advanced (worst: MORPHOUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 42/120) | 42 |
| dark_sar_arms | ok | no open arms; covering 1331/1351 signals (99%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 1354816 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=-0.48R (bound 0.3) (streak 42/6) | 42 |
| emission_controller | ok | last cycle 2s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=378, MOVER_AVWAP_SCALP=255, MOVER_TREND_PULLBACK=5019, RANGE_FADE=289, TREND_PULLBACK_EMA=59), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=130. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 3/6) | 3 |
| firestore_read_budget | ok | 1,303 reads/day of 50,000 [engine 1,303, signing 0]; top site runtime_tunables.doc at 288/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +19 / upstream +213 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 1868 frozen value(s) avoided; 0 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | violating | last review 44.9h ago, one expected every hour (streak 42/2) | 42 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | violating | 639 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure -0.06R over n=972, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 42/6) | 42 |
| mean_revert_path | ok | output +1 / upstream +213 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 12 held, 12 with scan counts, 12 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 5 locked / 5 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2928 rows held, 4744424 evicted (sampled: execution:trigger_not_confirmed 389/1636706, execution:overextended 390/1427450, setup_compat:regime_STRONG_TREND 390/863487) | 0 |
| price_action_lane | ok | 66482 evaluated, 128 emitted; layer1 128 stamped / 0 blind; cooldown=9050, delta_opposed=5843, no_footprint=22675, no_opposing_target=11, no_sweep=22973, rr_below_floor=5802 | 0 |
| promoted_pair_integrity | ok | 12/12 promoted pairs present in universe | 0 |
| range_fade_emission | ok | fully gated, and correctly: RANGE_FADE POST-SCORING counterfactuals measure -0.38R over n=244 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| range_fade_path | ok | output +27 / upstream +213 | 0 |
| sar_alignment_crosscheck | violating | 553/4861 disagreed (11.4%) (streak 42/6) | 42 |
| sar_exit_shadow | ok | output +4 / upstream +213 | 0 |
| sar_hold_arm | ok | 1777 held arms settled, 223 unscored, 43 still walking (33 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 13/160 unfetchable (8%); top cause: gap or duplicate bar in the 15m window; symbols: ADAUSDT, FLUIDUSDT, LINKUSDT, PUMPUSDT | 0 |
| sar_live_arms | ok | 43 arms current, none stalled; covering 1030/1030 signals (100%) | 0 |
| sar_refresh_budget | ok | 12 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 4 resolved, 143 still mid-window | 0 |
| scan_cycle | ok | last 31.34s, worst 214.59s over 802 lifetime cycles; lifetime 31 over 60s, 10 over 120s (plus 1/0 during boot warm-up, not counted); recent 3/2 warn/kill breaches in 20/20 cycles; heartbeat age 0.51s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 52200 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 0s ago (62.88s to run, worst 151.62s), 190 overrun(s) of 895 cycles, TTL 900s; slowest engine_state=24.89s, user_positions=5.63s, signals=4.75s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +110 / upstream +213 | 0 |
| structural_snap | ok | 6000/6000 measured, 30 blind, 0 levels moved (refusals: redetect_cooldown=168) | 0 |
| structural_veto_lane | ok | 424 stamped; 0 with no readable level book, 6 with clear air ahead, 301 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +213 / upstream +5 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 27 non-stamps — atr_arm_uncomputable=27 (seen=2094 stamped=358 skipped=1709) (streak 42/6) | 42 |
| unlock_shorts | ok | 14 open, 44 scheduled, calendar 9.0h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `81181`
- `Path funnel` emissions: `24`
- `Regime distribution` emissions: `24`
- `QUIET_SCALP_BLOCK` events: `292`
- `confidence_gate` events: `5173`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **53**
- Total REST-fallback activations: **11**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 13 | 17340 | 37099 | 49180 | 0 |
| futures_aggtrade | 23 | 7626 | 18824 | 31825 | 0 |
| futures_depth | 10 | 6252 | 24908 | 33707 | 0 |
| futures_liq | 5 | 3657 | 6244 | 7166 | 0 |
| futures_mover | 2 | 19894 | 19894 | 21386 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 11 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=149099] state[populated=149099] buckets[many=149099] sources[none] quality[none]
- funding_rate: presence[absent=9006, present=140093] state[empty=9006, populated=140093] buckets[few=140093, none=9006] sources[none] quality[none]
- liquidation_clusters: presence[absent=82951, present=66148] state[empty=82951, populated=66148] buckets[few=52875, none=82951, some=13273] sources[none] quality[none]
- oi_snapshot: presence[absent=8459, present=140640] state[empty=8459, populated=140640] buckets[few=102, many=139518, none=8459, some=1020] sources[none] quality[none]
- order_book: presence[absent=54791, present=94308] state[populated=94308, unavailable=54791] buckets[few=94308, none=54791] sources[book_ticker=94308, unavailable=54791] quality[none=54791, top_of_book_only=94308]
- orderblocks: presence[absent=149099] state[empty=149099] buckets[none=149099] sources[measured_dark=149099] quality[none]
- recent_ticks: presence[present=149099] state[populated=149099] buckets[many=149099] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.4562379121780396` sec
- Median create→first breach: `4418.111757040024` sec
- Median create→terminal: `4418.111782073975` sec
- Median first breach→terminal: `6.914138793945312e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.5}, "under_180s": {"count": 2, "pct": 3.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 2, "pct": 3.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.6033322130212226 | 3.0 | 0.5344440710070743 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.8321924359729329 | 1.2401573669264478 | 0.71473418151588 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 0.803641627076909 | 1.0998055897481696 | 0.8937367364496711 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 1.4882143986763996 | 1.7239761284918367 | 0.863245362903206 | 0 | 1 |
| MOVER_AVWAP_SCALP | 11 | 11 | 2.2225422032364825 | 2.5275829772661043 | 0.90294774160354 | 5 | 6 |
| MOVER_TREND_PULLBACK | 35 | 35 | 4.196850219714683 | 3.0 | 1.539952589695764 | 32 | 3 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 0.8826691626576466 | 0.882669162636378 | 1.000000000000003 | 0 | 1 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.7483875177852339 | 2.0159609934989144 | 0.371231149907483 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 6.0653188180404305 | 6.0653188180404305 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 3 | 1.657191242288605 | 1.657191242288605 | 0 | 0 | 0 | 0 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 8 | 1.6073524449402128 | 1.6073524449402128 | 0 | 0 | 0 | 0 | 0 | 8 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 2.829614851220172 | 2.871776112503355 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 11 | 2.222540132200191 | 3.3188252414747903 | 10 | 1 | 1 | 1 | 1 | 0 |
| MOVER_TREND_PULLBACK | 35 | 5.208021806853578 | 3.967079999999991 | 8 | 0 | 0 | 23 | 5 | 4 |
| QUIET_COMPRESSION_BREAK | 6 | 2.2066729067471416 | 2.2066729067471416 | 0 | 0 | 0 | 0 | 0 | 6 |
| TREND_PULLBACK_EMA | 1 | 2.698366394399053 | 2.698366394399053 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -3.0 | 178.1374249458313 | 178.1374478340149 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.2865 | 1489.1791760921478 | 1491.389002084732 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 25.0 | 62.5 | 25.0 | 0.0 | -0.5085 | 5863.745575070381 | 5863.746528029442 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.724 | 1907.0653851032257 | 1907.0654079914093 |
| MOVER_AVWAP_SCALP | 11 | 11 | 9.1 | 72.7 | 9.1 | 0.0 | -0.8141 | 5237.207195997238 | 5237.207217931747 |
| MOVER_TREND_PULLBACK | 35 | 35 | 25.7 | 62.9 | 25.7 | 0.0 | -0.9821 | 2012.1609530448914 | 2012.1609830856323 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 16.7 | 66.7 | 16.7 | 0.0 | -0.1361 | 25450.545187473297 | 25450.545238137245 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 14619.911497116089 | 14619.911518096924 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 366 | 2 | 270 | 0.0 | 0.0 | None | None | 96 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 747 | 21 | 619 | 0.0 | 0.0 | 14619.911497116089 | 14619.911518096924 | 128 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `437`
- Gating Δ: `27659`
- No-generation Δ: `697618`
- Fast failures Δ: `2`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.039, "current_avg_pnl": -0.2865, "current_win_rate": 33.3, "previous_avg_pnl": -0.3255, "previous_win_rate": 33.3, "win_rate_delta": 0.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -0.5085, "current_avg_pnl": -0.5085, "current_win_rate": 25.0, "previous_avg_pnl": 0.0, "previous_win_rate": 0.0, "win_rate_delta": 25.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.6909, "current_avg_pnl": -1.724, "current_win_rate": 0.0, "previous_avg_pnl": -1.0331, "previous_win_rate": 25.0, "win_rate_delta": -25.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.2364, "current_avg_pnl": -0.8141, "current_win_rate": 9.1, "previous_avg_pnl": -1.0505, "previous_win_rate": 0.0, "win_rate_delta": 9.1}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 1.1605, "current_avg_pnl": -0.9821, "current_win_rate": 25.7, "previous_avg_pnl": -2.1426, "previous_win_rate": 9.5, "win_rate_delta": 16.2}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.9679, "current_avg_pnl": -0.1361, "current_win_rate": 16.7, "previous_avg_pnl": 0.8318, "previous_win_rate": 42.9, "win_rate_delta": -26.2}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 2, "geometry_changed_delta": 0, "geometry_preserved_delta": 96, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 21, "geometry_changed_delta": 0, "geometry_preserved_delta": 128, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -9637.14, "median_terminal_delta_sec": -9637.14, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **MEAN_REVERT**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
