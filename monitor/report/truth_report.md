# Runtime Truth Report

## Executive summary
- Overall health/freshness: **stale**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, QUIET_COMPRESSION_BREAK, MOVER_AVWAP_SCALP
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `2` sec (warning=False)
- Latest performance record age: `11304` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 185 | 185 | 181 | 4 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 8040 | 8040 | 7329 | 8 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 68075 | 68067 | 47 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 71207 | 71208 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 70849 | 68599 | 2595 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 71239 | 70586 | 724 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 71234 | 71191 | 71 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 59527 | 59548 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 71317 | 71347 | 5 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 71362 | 69377 | 2675 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 73504 | 80094 | 470 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 68120 | 60932 | 12499 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 70804 | 70805 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 71215 | 71231 | 5 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 70808 | 70698 | 148 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 72068 | 69441 | 3387 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 70352 | 70658 | 109 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 58653 | 55642 | 3444 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 59101 | 58823 | 373 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 68021 | 68060 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 59552 | 59570 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2387 | 2387 | 1717 | 4 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 311 | 311 | 133 | 3 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 7 | 7 | 7 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 15110 | 15110 | 14982 | 13 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 15 | 15 | 11 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 5597 | 5597 | 4974 | 4 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1045 | 1045 | 279 | 40 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 30361 | 30361 | 16562 | 344 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 19 | 19 | 19 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 578 | 578 | 382 | 24 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 7166 | 7166 | 6782 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 370 | 370 | 257 | 4 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1307 | 1307 | 1032 | 18 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 68 | 68 | 6 | 5 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=68067): breakout_not_found=38821, basic_filters_failed=19535, move_not_fresh=6462, breakout_stale=2111, retest_proximity_failed=962, volume_spike_missing=160, move_exhausted=15, missing_fvg_or_orderblock=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=71208): cls_disabled_merged_into_lsr=71208
- **EVAL::DIVERGENCE_CONTINUATION** (total=68599): cvd_divergence_failed=27353, h1_trend_not_aligned=18614, basic_filters_failed=18349, ema_alignment_reject=3348, retest_proximity_failed=704, missing_fvg_or_orderblock=231
- **EVAL::FAILED_AUCTION_RECLAIM** (total=70586): auction_not_detected=44230, basic_filters_failed=17489, reclaim_hold_failed=3474, regime_blocked=2932, tail_too_small=2452, rsi_reject=9
- **EVAL::FUNDING_EXTREME** (total=71191): funding_not_extreme=50119, basic_filters_failed=16929, missing_funding_rate=3345, ema_alignment_reject=564, rsi_reject=127, cvd_divergence_failed=55, momentum_reject=45, missing_fvg_or_orderblock=7
- **EVAL::LIQUIDATION_REVERSAL** (total=59548): cascade_threshold_not_met=40603, basic_filters_failed=18091, cvd_divergence_failed=412, rsi_reject=412, missing_fvg_or_orderblock=18, volume_spike_missing=12
- **EVAL::MA_CROSS_TREND_SHIFT** (total=71347): no_ma_cross=50775, basic_filters_failed=18378, ma_cross_htf_misaligned=1301, ma_cross_cooldown=893
- **EVAL::MEAN_REVERT** (total=69377): no_extension=57787, basic_filters_failed=11590
- **EVAL::MOVER_AVWAP_SCALP** (total=80094): no_avwap_tag=35460, basic_filters_failed=19854, no_mover_leg=17421, avwap_slope_against=4588, avwap_reclaim_no_volume=1687, no_avwap_reclaim=1024, anchor_too_recent=60
- **EVAL::MOVER_TREND_PULLBACK** (total=60932): mover_run_too_small=24512, basic_filters_failed=19718, no_reclaim=14258, no_pullback_tag=2444
- **EVAL::OPENING_RANGE_BREAKOUT** (total=70805): feature_disabled=70805
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=71231): regime_blocked=43554, breakout_not_found=18343, basic_filters_failed=7058, adx_reject=2186, ema_alignment_reject=90
- **EVAL::QUIET_COMPRESSION_BREAK** (total=70698): regime_blocked=30462, compression_not_detected=25913, basic_filters_failed=10411, breakout_not_detected=3608, volume_confirmation_failed=276, missing_fvg_or_orderblock=25, rsi_reject=3
- **EVAL::RANGE_FADE** (total=69441): no_range_edge=57846, basic_filters_failed=11595
- **EVAL::SR_FLIP_RETEST** (total=70658): flip_close_not_confirmed=43861, basic_filters_failed=17445, regime_blocked=2915, retest_out_of_zone=2232, h1_break_not_confirmed=1685, long_break_volume_thin=1536, reclaim_hold_failed=640, ema_alignment_reject=157, long_acceptance_not_held=83, wick_quality_failed=74, whipsaw_flip=28, missing_fvg_or_orderblock=2
- **EVAL::STANDARD** (total=55642): momentum_reject=19569, adx_reject=10062, basic_filters_failed=9476, sweeps_not_detected=6885, macd_reject=4727, ema_alignment_reject=3877, htf_poi_unanchored=882, invalid_sl_geometry=91, rsi_reject=64, mtf_reject=9
- **EVAL::TREND_PULLBACK** (total=58823): h1_trend_not_aligned=20980, h1_pullback_not_confirmed=9210, basic_filters_failed=8466, ema_alignment_reject=7642, ema_not_tested_prev=4825, no_ema_reclaim_close=3285, body_conviction_fail=1579, rsi_reject=1544, prev_already_above_emas=380, no_prev_high_break=316, prev_already_below_emas=303, no_prev_low_break=103, momentum_flat=75, momentum_reject=67, ema21_not_tagged=29, missing_fvg_or_orderblock=19
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=68060): breakout_not_found=35875, basic_filters_failed=19530, move_not_fresh=8508, breakout_stale=2799, retest_proximity_failed=1120, volume_spike_missing=154, move_exhausted=57, missing_fvg_or_orderblock=14, rsi_reject=3
- **EVAL::WHALE_MOMENTUM** (total=59570): momentum_reject=49944, basic_filters_failed=5018, recent_ticks_insufficient=4608

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=21): execution:overextended=21
- **DIVERGENCE_CONTINUATION** (total=303): setup_compat:regime_VOLATILE_UNSUITABLE=246, setup_compat:regime_BREAKOUT_EXPANSION=39, execution:overextended=18
- **FAILED_AUCTION_RECLAIM** (total=770): execution:overextended=405, setup_compat:regime_STRONG_TREND=348, setup_compat:regime_VOLATILE_UNSUITABLE=17
- **FUNDING_EXTREME_SIGNAL** (total=273): execution:trigger_not_confirmed=273
- **LIQUIDATION_REVERSAL** (total=7): execution:trigger_not_confirmed=7
- **LIQUIDITY_SWEEP_REVERSAL** (total=4023): setup_compat:regime_STRONG_TREND=1412, execution:trigger_not_confirmed=1406, execution:overextended=1205
- **MA_CROSS_TREND_SHIFT** (total=12): setup_compat:regime_DIRTY_RANGE=5, setup_compat:regime_CLEAN_RANGE=4, execution:overextended=3
- **MEAN_REVERT** (total=2742): setup_compat:regime_STRONG_TREND=1239, setup_compat:regime_WEAK_TREND=1015, execution:overextended=476, entry_quality=12
- **MOVER_AVWAP_SCALP** (total=714): execution:overextended=519, execution:trigger_not_confirmed=112, entry_quality=83
- **MOVER_TREND_PULLBACK** (total=13754): execution:trigger_not_confirmed=6464, execution:overextended=5204, entry_quality=2086
- **POST_DISPLACEMENT_CONTINUATION** (total=9): execution:overextended=9
- **QUIET_COMPRESSION_BREAK** (total=15): execution:trigger_not_confirmed=15
- **RANGE_FADE** (total=4293): setup_compat:regime_STRONG_TREND=2073, setup_compat:regime_WEAK_TREND=1196, setup_compat:regime_VOLATILE_UNSUITABLE=557, execution:overextended=434, setup_compat:regime_BREAKOUT_EXPANSION=24, context_edge=9
- **TREND_PULLBACK_EMA** (total=1110): setup_compat:regime_DIRTY_RANGE=533, setup_compat:regime_CLEAN_RANGE=423, entry_quality=89, setup_compat:regime_VOLATILE_UNSUITABLE=65
- **VOLUME_SURGE_BREAKOUT** (total=15): execution:overextended=15

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 146714 | 39.9% |
| TRENDING_UP | 79476 | 21.6% |
| TRENDING_DOWN | 63435 | 17.3% |
| QUIET | 56002 | 15.2% |
| VOLATILE | 21692 | 5.9% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **119**
- Average confidence gap to threshold: **9.77** (samples=119) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: WLDUSDT=20, 1000PEPEUSDT=17, TRXUSDT=16, AAVEUSDT=14, BTCUSDT=11, XLMUSDT=6, OPUSDT=6, TRUMPUSDT=5, HYPEUSDT=5, ZECUSDT=5

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 4 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 187 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 53 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 204 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 20 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 4 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 10 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 3 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 28 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 18 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 3 |
| MEAN_REVERT | filtered | min_confidence | 21 |
| MEAN_REVERT | kept | min_confidence_pass | 12 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 123 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 7 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 355 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1689 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 44 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 4239 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 95 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 45 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 25 |
| SR_FLIP_RETEST | filtered | min_confidence | 1 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 61 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 45 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 5 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 125 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 48 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 10 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 72.35 | 65.00 | -7.35 | 20.85 | 18.50 | 20.00 | 4.12 | 3.00 |
| DIVERGENCE_CONTINUATION | filtered | 187 | 51.96 | 64.57 | 12.61 | 21.33 | 19.78 | 18.26 | 1.69 | 17.29 |
| DIVERGENCE_CONTINUATION | kept | 53 | 69.23 | 65.00 | -4.23 | 20.99 | 19.18 | 19.34 | 0.60 | -0.61 |
| FAILED_AUCTION_RECLAIM | filtered | 224 | 50.03 | 64.52 | 14.49 | 21.73 | 19.19 | 20.00 | 2.36 | 10.11 |
| FAILED_AUCTION_RECLAIM | kept | 4 | 75.55 | 65.00 | -10.55 | 21.22 | 19.57 | 20.00 | 2.00 | 3.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 10 | 50.88 | 61.00 | 10.12 | 19.63 | 13.50 | 17.90 | 3.90 | 5.40 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.00 | 65.00 | -3.00 | 18.57 | 14.00 | 17.77 | 3.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 46.84 | 64.29 | 17.45 | 19.30 | 19.70 | 19.00 | 3.11 | 21.86 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 68.73 | 65.00 | -3.73 | 20.09 | 18.65 | 18.08 | 2.33 | 1.45 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 67.03 | 65.00 | -2.03 | 21.20 | 18.63 | 15.80 | 0.00 | 0.50 |
| MEAN_REVERT | filtered | 21 | 52.60 | 64.62 | 12.02 | 20.14 | 18.30 | 14.80 | 0.00 | 15.10 |
| MEAN_REVERT | kept | 12 | 68.95 | 65.00 | -3.95 | 19.98 | 16.47 | 14.77 | 0.00 | 3.91 |
| MOVER_AVWAP_SCALP | filtered | 135 | 58.29 | 60.84 | 2.55 | 19.61 | 15.72 | 15.80 | 4.56 | 11.39 |
| MOVER_AVWAP_SCALP | kept | 355 | 80.60 | 65.00 | -15.60 | 20.18 | 15.96 | 15.80 | 4.51 | 1.30 |
| MOVER_TREND_PULLBACK | filtered | 1733 | 56.79 | 64.61 | 7.82 | 19.72 | 18.56 | 15.80 | 3.94 | 15.92 |
| MOVER_TREND_PULLBACK | kept | 4239 | 76.24 | 65.00 | -11.24 | 20.25 | 18.41 | 15.80 | 4.24 | 2.23 |
| QUIET_COMPRESSION_BREAK | filtered | 140 | 52.69 | 64.69 | 12.00 | 21.96 | 19.05 | 20.00 | 0.00 | 13.06 |
| QUIET_COMPRESSION_BREAK | kept | 25 | 71.22 | 65.00 | -6.22 | 20.98 | 19.18 | 20.00 | 0.00 | 1.50 |
| SR_FLIP_RETEST | filtered | 1 | 63.90 | 65.00 | 1.10 | 24.00 | 20.00 | 15.20 | 1.00 | 1.80 |
| SR_FLIP_RETEST | kept | 61 | 71.16 | 65.00 | -6.16 | 21.02 | 20.00 | 15.96 | 2.43 | 0.06 |
| TREND_PULLBACK_EMA | filtered | 50 | 60.10 | 64.92 | 4.82 | 21.35 | 19.83 | 18.16 | 4.72 | 14.73 |
| TREND_PULLBACK_EMA | kept | 125 | 78.66 | 65.00 | -13.66 | 21.31 | 19.80 | 18.10 | 4.68 | 0.38 |
| VOLUME_SURGE_BREAKOUT | filtered | 48 | 58.49 | 64.08 | 5.59 | 20.55 | 17.43 | 20.00 | 4.06 | 8.03 |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 75.02 | 65.00 | -10.02 | 17.71 | 18.99 | 20.00 | 4.75 | 3.69 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 72.35 | 19.00 | 16.00 | 12.75 | 13.00 | 5.00 | 5.48 | 4.12 |
| DIVERGENCE_CONTINUATION | filtered | 187 | 51.96 | 23.46 | 15.81 | 3.40 | 11.74 | 5.14 | 8.80 | 1.69 |
| DIVERGENCE_CONTINUATION | kept | 53 | 69.23 | 22.89 | 12.91 | 6.79 | 13.06 | 5.00 | 9.15 | 0.60 |
| FAILED_AUCTION_RECLAIM | filtered | 224 | 50.03 | 21.03 | 16.68 | 6.54 | 13.11 | 6.39 | 5.15 | 2.36 |
| FAILED_AUCTION_RECLAIM | kept | 4 | 75.55 | 21.00 | 16.00 | 10.50 | 13.75 | 7.12 | 8.18 | 2.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 10 | 50.88 | 25.00 | 14.00 | 4.20 | 12.00 | 6.05 | 6.13 | 3.90 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.00 | 25.00 | 18.00 | 4.00 | 10.00 | 5.00 | 3.00 | 3.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 46.84 | 24.71 | 14.14 | 4.07 | 12.11 | 5.50 | 5.00 | 3.11 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 68.73 | 23.78 | 14.89 | 5.00 | 12.39 | 5.31 | 6.49 | 2.33 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 67.03 | 17.00 | 14.00 | 6.00 | 13.33 | 9.00 | 8.23 | 0.00 |
| MEAN_REVERT | filtered | 21 | 52.60 | 25.00 | 14.00 | 3.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 12 | 68.95 | 23.67 | 16.33 | 8.50 | 13.00 | 5.00 | 6.42 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 135 | 58.29 | 18.02 | 18.00 | 11.62 | 14.21 | 8.21 | 6.94 | 4.56 |
| MOVER_AVWAP_SCALP | kept | 355 | 80.60 | 19.37 | 18.05 | 11.60 | 13.86 | 6.75 | 8.90 | 4.51 |
| MOVER_TREND_PULLBACK | filtered | 1733 | 56.79 | 18.05 | 18.00 | 7.74 | 12.46 | 5.68 | 8.81 | 3.94 |
| MOVER_TREND_PULLBACK | kept | 4239 | 76.24 | 19.41 | 18.01 | 8.06 | 12.90 | 6.63 | 9.35 | 4.24 |
| QUIET_COMPRESSION_BREAK | filtered | 140 | 52.69 | 17.36 | 15.29 | 12.54 | 14.00 | 7.35 | 5.65 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 25 | 71.22 | 18.92 | 17.36 | 11.52 | 14.16 | 6.20 | 6.71 | 0.00 |
| SR_FLIP_RETEST | filtered | 1 | 63.90 | 17.00 | 18.00 | 3.00 | 14.00 | 5.00 | 7.70 | 1.00 |
| SR_FLIP_RETEST | kept | 61 | 71.16 | 23.82 | 16.52 | 4.18 | 13.25 | 5.54 | 6.68 | 2.43 |
| TREND_PULLBACK_EMA | filtered | 50 | 60.10 | 14.60 | 18.00 | 7.50 | 13.56 | 7.31 | 9.44 | 4.72 |
| TREND_PULLBACK_EMA | kept | 125 | 78.66 | 19.44 | 18.00 | 7.50 | 14.29 | 7.02 | 9.37 | 4.68 |
| VOLUME_SURGE_BREAKOUT | filtered | 48 | 58.49 | 18.33 | 18.00 | 12.00 | 13.94 | 5.00 | 5.50 | 4.06 |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 75.02 | 20.20 | 16.40 | 12.90 | 14.00 | 5.00 | 8.46 | 4.75 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 72.35 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.50 | **1.50** |
| DIVERGENCE_CONTINUATION | filtered | 187 | 51.96 | 0.00 | 0.00 | 1.18 | 0.00 | 0.13 | 0.00 | 0.00 | 0.00 | **1.31** |
| DIVERGENCE_CONTINUATION | kept | 53 | 69.23 | 0.00 | 0.00 | 0.18 | 0.00 | 0.72 | 0.00 | 0.00 | 0.00 | **0.90** |
| FAILED_AUCTION_RECLAIM | filtered | 224 | 50.03 | 0.00 | 0.00 | 1.85 | 0.00 | 1.09 | 0.00 | 0.00 | 0.00 | **2.94** |
| FAILED_AUCTION_RECLAIM | kept | 4 | 75.55 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 10 | 50.88 | 0.00 | 0.00 | 4.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.40** |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 46.84 | 0.00 | 0.00 | 4.29 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.29** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 68.73 | 0.00 | 0.00 | 0.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.27** |
| MA_CROSS_TREND_SHIFT | kept | 3 | 67.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 21 | 52.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | kept | 12 | 68.95 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 135 | 58.29 | 0.78 | 0.00 | 0.00 | 0.00 | 2.47 | 0.00 | 0.00 | 1.60 | **4.85** |
| MOVER_AVWAP_SCALP | kept | 355 | 80.60 | 0.04 | 0.00 | 0.17 | 0.00 | 0.16 | 0.02 | 0.00 | 0.09 | **0.48** |
| MOVER_TREND_PULLBACK | filtered | 1733 | 56.79 | 1.24 | 0.00 | 1.51 | 0.00 | 0.77 | 0.02 | 0.00 | 0.00 | **3.54** |
| MOVER_TREND_PULLBACK | kept | 4239 | 76.24 | 0.12 | 0.00 | 0.43 | 0.00 | 0.18 | 0.00 | 0.00 | 0.00 | **0.73** |
| QUIET_COMPRESSION_BREAK | filtered | 140 | 52.69 | 0.00 | 0.00 | 0.11 | 0.00 | 0.46 | 0.39 | 0.00 | 3.25 | **4.21** |
| QUIET_COMPRESSION_BREAK | kept | 25 | 71.22 | 0.00 | 0.00 | 0.32 | 0.00 | 0.17 | 0.00 | 0.00 | 0.24 | **0.73** |
| SR_FLIP_RETEST | filtered | 1 | 63.90 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 61 | 71.16 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 50 | 60.10 | 0.00 | 0.00 | 1.31 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.31** |
| TREND_PULLBACK_EMA | kept | 125 | 78.66 | 0.00 | 0.00 | 0.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.27** |
| VOLUME_SURGE_BREAKOUT | filtered | 48 | 58.49 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.87 | **1.87** |
| VOLUME_SURGE_BREAKOUT | kept | 10 | 75.02 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **57952 held of 110620 seen** across 20 strategies; 1322 cells past the sample floor; **484 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 26536 | 300/26236/0 | 42% | -0.22 | ASIA/RANGE/EXPANDED/BTC_RISING (+1.20R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/MIDCAP (-1.16R) |
| MOVER_AVWAP_SCALP | 6593 | 75/6518/0 | 41% | -0.21 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 3384 | 142/3242/0 | 47% | -0.13 | ASIA/RANGE/NORMAL/BTC_NEUTRAL/MAJOR (+0.40R) | LONDON/DISTRIBUTION/NORMAL/BTC_NEUTRAL (-1.11R) |
| DIVERGENCE_CONTINUATION | 3209 | 40/3169/0 | 50% | -0.09 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| FAILED_AUCTION_RECLAIM | 2789 | 92/2697/0 | 47% | -0.12 | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL/MIDCAP (+0.94R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| TREND_PULLBACK_EMA | 2714 | 18/2696/0 | 42% | -0.31 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MAJOR (+1.18R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN (-1.35R) |
| SHADOW_MEAN_REVERT | 2349 | 0/0/2349 | 38% | -0.23 | OVERLAP/MARKDOWN/CASCADE/BTC_NEUTRAL (+0.26R) | ASIA/MARKUP/NORMAL/BTC_RISING (-1.06R) |
| SHADOW_FUNDING_FADE | 2340 | 0/0/2340 | 28% | -0.53 | OVERLAP/MARKDOWN/NORMAL/BTC_FALLING (-0.16R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_RANGE_FADE | 2028 | 0/0/2028 | 35% | -0.21 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.28R) | OVERLAP/QUIET/COMPRESSED/BTC_FALLING (-1.19R) |
| LIQUIDITY_SWEEP_REVERSAL | 1958 | 44/1914/0 | 43% | -0.35 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING/MIDCAP (+1.11R) | ASIA/ACCUMULATION/NORMAL/BTC_FALLING/ALTCOIN (-1.34R) |
| FUNDING_EXTREME_SIGNAL | 966 | 0/966/0 | 34% | -0.50 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.03R) | LONDON/RANGE/NORMAL/BTC_FALLING (-1.34R) |
| SR_FLIP_RETEST | 965 | 2/963/0 | 49% | -0.25 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| VOLUME_SURGE_BREAKOUT | 810 | 0/810/0 | 26% | -0.57 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| MEAN_REVERT | 742 | 12/730/0 | 41% | -0.30 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| RANGE_FADE | 236 | 0/236/0 | 23% | -0.35 | LONDON/DISTRIBUTION/NORMAL/BTC_FALLING (+1.61R) | ASIA/RANGE/EXPANDED/BTC_NEUTRAL (-1.25R) |
| SHADOW_CASCADE_REVERSAL | 187 | 0/0/187 | 59% | +0.00 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.00R) | ASIA/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (-0.06R) |
| BREAKDOWN_SHORT | 70 | 18/52/0 | 40% | -0.31 | — | — |
| MA_CROSS_TREND_SHIFT | 42 | 6/36/0 | 48% | -0.25 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 32 | 4/28/0 | 81% | +0.20 | — | — |
| LIQUIDATION_REVERSAL | 2 | 0/2/0 | 0% | -1.12 | — | — |

- **Strongest cells**: `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING` +1.61R (n=19, STRONG); `RANGE_FADE @ LONDON/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN` +1.61R (n=19, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG)
- **Weakest cells**: `TREND_PULLBACK_EMA @ LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN` -1.35R (n=19, NEGATIVE); `FUNDING_EXTREME_SIGNAL @ LONDON/RANGE/NORMAL/BTC_FALLING/MIDCAP` -1.34R (n=15, NEGATIVE); `FUNDING_EXTREME_SIGNAL @ LONDON/RANGE/NORMAL/BTC_FALLING` -1.34R (n=15, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 42 | 26% / -0.56R | 42 | 29% / -0.24R | +0.32 | **ATR** |
| TREND_PULLBACK_EMA | 204 | 43% / -0.36R | 204 | 57% / -0.07R | +0.29 | **ATR** |
| SR_FLIP_RETEST | 100 | 47% / -0.27R | 100 | 58% / -0.10R | +0.17 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 122 | 41% / -0.35R | 122 | 52% / -0.20R | +0.15 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 281 | 48% / -0.28R | 281 | 56% / -0.13R | +0.15 | **ATR** |
| MOVER_TREND_PULLBACK | 2713 | 47% / -0.16R | 2713 | 52% / -0.04R | +0.11 | **ATR** |
| DIVERGENCE_CONTINUATION | 267 | 48% / -0.08R | 267 | 55% / -0.00R | +0.07 | **ATR** |
| MOVER_AVWAP_SCALP | 385 | 52% / -0.05R | 385 | 58% / +0.02R | +0.07 | **ATR** |
| FAILED_AUCTION_RECLAIM | 233 | 44% / -0.12R | 233 | 47% / -0.07R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 542 | 46% / -0.11R | 542 | 46% / -0.12R | -0.01 | **FIXED** |
| MEAN_REVERT | 62 | 48% / -0.12R | 62 | 48% / -0.12R | +0.00 | **ATR** |
| MA_CROSS_TREND_SHIFT | 14 | 50% / -0.17R | 14 | 50% / -0.16R | — | **MEASURING** |
| RANGE_FADE | 12 | 25% / +0.01R | 12 | 25% / -0.13R | — | **MEASURING** |
| BREAKDOWN_SHORT | 10 | 50% / -0.30R | 10 | 50% / -0.27R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 4543 | 28% | -0.17R | 268 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 385 | 56% | +0.01R | 116 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 27 | 26% | -0.24R | 23 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 3366 | 37% / -0.04R | +0.77 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 299 | 36% / -0.18R | +0.46 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 476 | 38% / -0.11R | +0.36 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 271 | 36% / +0.02R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 275 | 44% / -0.17R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 124 | 32% / -0.63R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 183 | 35% / -0.07R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 55 | 22% / -0.71R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 21 | 38% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 19 | 37% / -0.20R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 487 | 37% / -0.11R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 67 | 33% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 53 | 47% / -0.05R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 7 | 71% / +3.59R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 8 | 38% / +0.59R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 1 | 100% / +1.24R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **2** · boot grace active: False
- **ALERT** `edge_reconciliation` — LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+0.48R (bound 0.3) (streak 232/6) (sustained 232 cycles)
- **ALERT** `tuned_variants` — 109 non-stamps — atr_arm_uncomputable=109 (seen=6087 stamped=787 skipped=5191) (streak 212/6) (sustained 212 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 44 fed / 0 quiet / 0 never delivered of 44 subscribed; 58079027 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 32 arms current, none stalled; covering 2102/2102 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 63 arms current, none stalled; covering 1109/1109 signals (100%) | 0 |
| auto_dispatch | ok | 62 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=63. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 133/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 50964.80 | 0 |
| candle_coverage | ok | 88/88 symbols with ≥20 15m candles, 88/88 updated within 45m [fresh=88; 76 Tier-1 futures + 12 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1040 dup bars, 0 undedupable; ws 0 out-of-order, 330 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 42 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +18 / upstream +8 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1309/1329 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 2 promoted today, nothing refused | 0 |
| dark_resolution | violating | 1 of 121 open dark rows are not being advanced (worst: WLFIUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 3/120) | 3 |
| dark_sar_arms | ok | no open arms; covering 1304/1324 signals (98%) | 0 |
| depth_feed | ok | 44/44 books fresh (stale 0, never 0, thin 0); 10046990 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+0.48R (bound 0.3) (streak 232/6) | 232 |
| emission_controller | ok | last cycle 468s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=452, MOVER_AVWAP_SCALP=319, MOVER_TREND_PULLBACK=4626, RANGE_FADE=424, TREND_PULLBACK_EMA=179), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 7168 evaluated, 2358 suppressed, 2511 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,309 reads/day of 50,000 [engine 1,309, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 4892 sealed bars over 44 symbols; 1883 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +14 / upstream +275 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 61171 frozen value(s) avoided; 102773 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.9h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=730 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +26 / upstream +275 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 12 held, 12 with scan counts, 10 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 11 locked / 11 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2967 rows held, 4698905 evicted (sampled: execution:trigger_not_confirmed 392/1622393, execution:overextended 392/1416891, setup_compat:regime_STRONG_TREND 392/851097) | 0 |
| price_action_lane | ok | 376003 evaluated, 661 emitted; layer1 661 stamped / 0 blind; cooldown=55820, delta_opposed=37358, no_footprint=146209, no_opposing_target=1139, no_sweep=102621, rr_below_floor=32195 | 0 |
| promoted_pair_integrity | ok | 12/12 promoted pairs present in universe | 0 |
| range_fade_emission | ok | fully gated, and correctly: RANGE_FADE POST-SCORING counterfactuals measure -0.35R over n=236 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| range_fade_path | ok | output +19 / upstream +275 | 0 |
| sar_alignment_crosscheck | ok | 264/16591 disagreed (1.6%) | 0 |
| sar_exit_shadow | ok | output +6 / upstream +275 | 0 |
| sar_hold_arm | ok | 1771 held arms settled, 229 unscored, 63 still walking (55 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 2/89 unfetchable (2%); top cause: located bar does not contain the stamp; symbols: BTCUSDT, LINKUSDT | 0 |
| sar_live_arms | ok | 63 arms current, none stalled; covering 1107/1107 signals (100%) | 0 |
| sar_refresh_budget | ok | 0 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 14 resolved, 73 still mid-window | 0 |
| scan_cycle | ok | last 19.93s, worst 250.87s over 4682 lifetime cycles; lifetime 170 over 60s, 37 over 120s (plus 1/0 during boot warm-up, not counted); recent 4/2 warn/kill breaches in 20/20 cycles; heartbeat age 17.93s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 150111 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 171s ago (9.02s to run, worst 187.66s), 856 overrun(s) of 4558 cycles, TTL 900s; slowest user_positions=39.8s, data_intake=21.44s, dark_promotion=13.36s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +2 / upstream +1 | 0 |
| strategy_edge | ok | output +48 / upstream +275 | 0 |
| structural_snap | ok | 5999/5999 measured, 34 blind, 0 levels moved (refusals: redetect_cooldown=1462) | 0 |
| structural_veto_lane | ok | 2032 stamped; 0 with no readable level book, 107 with clear air ahead, 1507 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +275 / upstream +8 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 109 non-stamps — atr_arm_uncomputable=109 (seen=6087 stamped=787 skipped=5191) (streak 212/6) | 212 |
| unlock_shorts | ok | 15 open, 46 scheduled, calendar 1.1h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1767847`
- `Path funnel` emissions: `45`
- `Regime distribution` emissions: `45`
- `QUIET_SCALP_BLOCK` events: `119`
- `confidence_gate` events: `7489`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **21**
- Total REST-fallback activations: **3**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 3 | 16810 | 16810 | 33041 | 0 |
| futures_aggtrade | 15 | 7766 | 24643 | 32437 | 0 |
| futures_depth | 3 | 14315 | 14315 | 14422 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 3 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=255771] state[populated=255771] buckets[many=255771] sources[none] quality[none]
- funding_rate: presence[absent=25107, present=230664] state[empty=25107, populated=230664] buckets[few=230664, none=25107] sources[none] quality[none]
- liquidation_clusters: presence[absent=138582, present=117189] state[empty=138582, populated=117189] buckets[few=90023, none=138582, some=27166] sources[none] quality[none]
- oi_snapshot: presence[absent=25107, present=230664] state[empty=25107, populated=230664] buckets[few=152, many=229115, none=25107, some=1397] sources[none] quality[none]
- order_book: presence[absent=89144, present=166627] state[populated=166627, unavailable=89144] buckets[few=166627, none=89144] sources[book_ticker=166627, unavailable=89144] quality[none=89144, top_of_book_only=166627]
- orderblocks: presence[absent=255771] state[empty=255771] buckets[none=255771] sources[measured_dark=255771] quality[none]
- recent_ticks: presence[present=255771] state[populated=255771] buckets[many=255771] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.785787105560303` sec
- Median create→first breach: `4812.782114982605` sec
- Median create→terminal: `4812.782154083252` sec
- Median first breach→terminal: `0.00014090538024902344` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.1224819252101548 | 3.0 | 0.37416064173671826 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.8000000000000054 | 1.3864661654135348 | 0.5770065075921943 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 0.8000000000000035 | 0.837769303147375 | 0.9549168843428266 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.6638491547464109 | 0.8989786182891845 | 0.8460973630491592 | 1 | 1 |
| MOVER_AVWAP_SCALP | 5 | 5 | 2.021291981583481 | 2.331956893327679 | 0.9459871957194947 | 2 | 3 |
| MOVER_TREND_PULLBACK | 38 | 38 | 4.035003323375852 | 3.0 | 1.5406932931227613 | 35 | 3 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.5549177000549674 | 1.5549176999080085 | 1.0000000000000053 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 3.855085926614029 | 3.855085926614029 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 2.0421052631579033 | 2.0421052631579033 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 2 | 1.5999999999999996 | 1.5999999999999996 | 0 | 0 | 0 | 0 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 1.3622740650239054 | 1.5124100777601126 | 1 | 1 | 1 | 0 | 0 | 1 |
| MOVER_AVWAP_SCALP | 5 | 2.021291982391921 | 3.091967325966847 | 5 | 2 | 1 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 38 | 5.023829532114709 | 3.9820950000000055 | 6 | 3 | 2 | 30 | 1 | 2 |
| QUIET_COMPRESSION_BREAK | 10 | 3.887294250088163 | 3.887294250088163 | 0 | 0 | 0 | 0 | 0 | 10 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 3.8551 | 13998.750753879547 | 13999.982282876968 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3799.883630990982 | 3799.8841638565063 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.3812 | 14029.498795986176 | 14029.843209505081 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.1569 | 20571.06790447235 | 20571.64349091053 |
| MOVER_AVWAP_SCALP | 5 | 5 | 40.0 | 60.0 | 40.0 | 0.0 | -0.1072 | 3931.5603289604187 | 3931.5607619285583 |
| MOVER_TREND_PULLBACK | 38 | 38 | 18.4 | 44.7 | 18.4 | 0.0 | -0.076 | 3539.0001279115677 | 3539.670854449272 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 20.0 | 10.0 | 20.0 | 0.0 | 0.5462 | 26027.031292915344 | 26027.031312942505 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 370 | 4 | 257 | 0.0 | 0.0 | None | None | 113 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1307 | 18 | 1032 | 0.0 | 0.0 | None | None | 275 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `17`
- Gating Δ: `2538`
- No-generation Δ: `2930`
- Fast failures Δ: `-1`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 1.2092, "current_avg_pnl": 0.3812, "current_win_rate": 50.0, "previous_avg_pnl": -0.828, "previous_win_rate": 25.0, "win_rate_delta": 25.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 1.4756, "current_avg_pnl": 0.1569, "current_win_rate": 50.0, "previous_avg_pnl": -1.3187, "previous_win_rate": 25.0, "win_rate_delta": 25.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.5619, "current_avg_pnl": -0.1072, "current_win_rate": 40.0, "previous_avg_pnl": -0.6691, "previous_win_rate": 33.3, "win_rate_delta": 6.7}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.4523, "current_avg_pnl": -0.076, "current_win_rate": 18.4, "previous_avg_pnl": 0.3763, "previous_win_rate": 32.7, "win_rate_delta": -14.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.5575, "current_avg_pnl": 0.5462, "current_win_rate": 20.0, "previous_avg_pnl": 1.1037, "previous_win_rate": 20.0, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -1, "geometry_changed_delta": 0, "geometry_preserved_delta": -262, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -8, "geometry_changed_delta": 0, "geometry_preserved_delta": -2, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
