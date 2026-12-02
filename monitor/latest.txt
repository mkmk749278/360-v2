# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `772` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 51 | 51 | 49 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 3677 | 3677 | 3195 | 12 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 54306 | 54315 | 18 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 55823 | 55823 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 55501 | 54622 | 1184 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::FAILED_AUCTION_RECLAIM | 55846 | 55168 | 768 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 55459 | 55236 | 260 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 48477 | 48493 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 55942 | 55978 | 12 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 55996 | 54455 | 2045 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 57015 | 60885 | 527 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 54335 | 52282 | 4662 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 55137 | 55137 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 55825 | 55827 | 17 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 55472 | 55425 | 69 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 56509 | 55428 | 1586 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 55108 | 55240 | 176 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 48152 | 46551 | 1821 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 48382 | 48149 | 294 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 54271 | 54279 | 23 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 48498 | 48509 | 28 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3210 | 3210 | 2128 | 22 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 913 | 913 | 195 | 5 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 1 | 1 | 1 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 10716 | 10716 | 10258 | 32 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 25 | 25 | 15 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4288 | 4288 | 3163 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1135 | 1135 | 384 | 38 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 14524 | 14524 | 6391 | 248 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 25 | 25 | 10 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 339 | 339 | 191 | 24 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4191 | 4191 | 3875 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 998 | 998 | 375 | 13 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1084 | 1084 | 971 | 14 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 147 | 147 | 48 | 2 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 1596 | 1596 | 139 | 2 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=54315): breakout_not_found=27005, basic_filters_failed=17183, move_not_fresh=7410, breakout_stale=2037, retest_proximity_failed=566, volume_spike_missing=114
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=55823): cls_disabled_merged_into_lsr=55823
- **EVAL::DIVERGENCE_CONTINUATION** (total=54622): h1_trend_not_aligned=19764, cvd_divergence_failed=16416, basic_filters_failed=15859, ema_alignment_reject=2126, retest_proximity_failed=317, missing_fvg_or_orderblock=140
- **EVAL::FAILED_AUCTION_RECLAIM** (total=55168): auction_not_detected=33536, basic_filters_failed=15798, reclaim_hold_failed=2936, tail_too_small=1808, regime_blocked=1028, rsi_reject=62
- **EVAL::FUNDING_EXTREME** (total=55236): funding_not_extreme=35341, basic_filters_failed=15841, ema_alignment_reject=2479, rsi_reject=910, cvd_divergence_failed=286, momentum_reject=217, missing_funding_rate=114, missing_fvg_or_orderblock=48
- **EVAL::LIQUIDATION_REVERSAL** (total=48493): cascade_threshold_not_met=32613, basic_filters_failed=15649, rsi_reject=124, cvd_divergence_failed=95, missing_fvg_or_orderblock=8, volume_spike_missing=4
- **EVAL::MA_CROSS_TREND_SHIFT** (total=55978): no_ma_cross=39353, basic_filters_failed=15873, ma_cross_cooldown=669, ma_cross_htf_misaligned=83
- **EVAL::MEAN_REVERT** (total=54455): no_extension=44534, basic_filters_failed=9921
- **EVAL::MOVER_AVWAP_SCALP** (total=60885): no_avwap_tag=20848, no_mover_leg=18020, basic_filters_failed=17376, avwap_slope_against=2712, avwap_reclaim_no_volume=1166, no_avwap_reclaim=750, anchor_too_recent=13
- **EVAL::MOVER_TREND_PULLBACK** (total=52282): mover_run_too_small=28387, basic_filters_failed=17290, no_reclaim=5819, no_pullback_tag=786
- **EVAL::OPENING_RANGE_BREAKOUT** (total=55137): feature_disabled=55137
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=55827): regime_blocked=33345, breakout_not_found=14838, basic_filters_failed=5139, adx_reject=2428, ema_alignment_reject=74, rsi_reject=3
- **EVAL::QUIET_COMPRESSION_BREAK** (total=55425): regime_blocked=23406, compression_not_detected=18322, basic_filters_failed=10650, breakout_not_detected=2774, volume_confirmation_failed=269, rsi_reject=4
- **EVAL::RANGE_FADE** (total=55428): no_range_edge=45501, basic_filters_failed=9927
- **EVAL::SR_FLIP_RETEST** (total=55240): flip_close_not_confirmed=34311, basic_filters_failed=15778, h1_break_not_confirmed=1530, retest_out_of_zone=1053, regime_blocked=1015, long_break_volume_thin=759, reclaim_hold_failed=480, long_acceptance_not_held=101, wick_quality_failed=70, ema_alignment_reject=66, whipsaw_flip=48, missing_fvg_or_orderblock=29
- **EVAL::STANDARD** (total=46551): momentum_reject=17220, adx_reject=9599, basic_filters_failed=8389, sweeps_not_detected=5031, macd_reject=3151, ema_alignment_reject=2480, htf_poi_unanchored=608, rsi_reject=44, invalid_sl_geometry=29
- **EVAL::TREND_PULLBACK** (total=48149): h1_trend_not_aligned=24724, basic_filters_failed=6405, ema_alignment_reject=6019, h1_pullback_not_confirmed=2703, no_ema_reclaim_close=2579, ema_not_tested_prev=2389, body_conviction_fail=1425, rsi_reject=985, prev_already_below_emas=307, no_prev_low_break=161, no_prev_high_break=159, prev_already_above_emas=153, momentum_flat=66, missing_fvg_or_orderblock=42, ema21_not_tagged=18, momentum_reject=14
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=54279): breakout_not_found=30666, basic_filters_failed=17180, move_not_fresh=4042, breakout_stale=1661, retest_proximity_failed=662, volume_spike_missing=63, missing_fvg_or_orderblock=4, move_exhausted=1
- **EVAL::WHALE_MOMENTUM** (total=48509): momentum_reject=35199, recent_ticks_insufficient=9126, basic_filters_failed=4184

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=3): execution:overextended=3
- **DIVERGENCE_CONTINUATION** (total=90): setup_compat:regime_VOLATILE_UNSUITABLE=82, setup_compat:regime_BREAKOUT_EXPANSION=8
- **FAILED_AUCTION_RECLAIM** (total=562): setup_compat:regime_STRONG_TREND=412, execution:overextended=149, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **FUNDING_EXTREME_SIGNAL** (total=760): execution:trigger_not_confirmed=760
- **LIQUIDATION_REVERSAL** (total=1): execution:trigger_not_confirmed=1
- **LIQUIDITY_SWEEP_REVERSAL** (total=1947): execution:trigger_not_confirmed=758, setup_compat:regime_STRONG_TREND=677, execution:overextended=512
- **MA_CROSS_TREND_SHIFT** (total=23): execution:trigger_not_confirmed=10, setup_compat:regime_CLEAN_RANGE=8, setup_compat:regime_DIRTY_RANGE=5
- **MEAN_REVERT** (total=3030): setup_compat:regime_STRONG_TREND=1636, setup_compat:regime_WEAK_TREND=1132, execution:overextended=262
- **MOVER_AVWAP_SCALP** (total=667): execution:overextended=471, execution:trigger_not_confirmed=127, entry_quality=69
- **MOVER_TREND_PULLBACK** (total=6540): execution:trigger_not_confirmed=3459, execution:overextended=1853, entry_quality=1228
- **POST_DISPLACEMENT_CONTINUATION** (total=15): context_floor=15
- **QUIET_COMPRESSION_BREAK** (total=8): execution:trigger_not_confirmed=8
- **RANGE_FADE** (total=2675): setup_compat:regime_WEAK_TREND=1101, setup_compat:regime_STRONG_TREND=1012, setup_compat:regime_VOLATILE_UNSUITABLE=368, execution:overextended=143, setup_compat:regime_BREAKOUT_EXPANSION=51
- **TREND_PULLBACK_EMA** (total=831): setup_compat:regime_CLEAN_RANGE=616, setup_compat:regime_DIRTY_RANGE=188, entry_quality=24, setup_compat:regime_VOLATILE_UNSUITABLE=3
- **VOLUME_SURGE_BREAKOUT** (total=38): execution:overextended=38
- **WHALE_MOMENTUM** (total=1197): execution:trigger_not_confirmed=1156, context_floor=39, execution:overextended=2

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 114582 | 36.6% |
| QUIET | 76545 | 24.4% |
| TRENDING_DOWN | 63011 | 20.1% |
| TRENDING_UP | 46071 | 14.7% |
| VOLATILE | 13186 | 4.2% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **282**
- Average confidence gap to threshold: **11.94** (samples=282) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ETHUSDT=43, AAVEUSDT=41, XLMUSDT=26, TAOUSDT=22, ADAUSDT=18, 1000PEPEUSDT=18, BTCUSDT=17, 1000SHIBUSDT=13, BNBUSDT=13, SOLUSDT=10

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 18 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 11 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 98 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 3 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 85 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 415 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 98 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 60 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 99 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 4 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 5 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 105 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 30 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 83 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 1 |
| MEAN_REVERT | kept | min_confidence_pass | 1 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 149 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 15 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 169 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1303 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 14 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2568 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 73 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 11 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 45 |
| SR_FLIP_RETEST | filtered | min_confidence | 62 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 19 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 86 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 32 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 6 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 33 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 37 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 13 |
| WHALE_MOMENTUM | filtered | min_confidence | 90 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 19 |
| WHALE_MOMENTUM | kept | min_confidence_pass | 8 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 18 | 44.65 | 62.56 | 17.91 | 21.48 | 18.88 | 20.00 | 3.50 | 24.15 |
| BREAKDOWN_SHORT | kept | 11 | 77.17 | 65.00 | -12.17 | 20.91 | 19.72 | 20.00 | 4.68 | 3.15 |
| DIVERGENCE_CONTINUATION | filtered | 101 | 56.57 | 63.73 | 7.16 | 21.40 | 19.87 | 17.94 | 0.89 | 13.71 |
| DIVERGENCE_CONTINUATION | kept | 85 | 68.93 | 65.00 | -3.93 | 20.91 | 19.41 | 18.38 | 0.48 | 2.47 |
| FAILED_AUCTION_RECLAIM | filtered | 513 | 50.81 | 63.94 | 13.13 | 21.36 | 19.23 | 20.00 | 2.47 | 9.70 |
| FAILED_AUCTION_RECLAIM | kept | 60 | 69.78 | 65.00 | -4.78 | 20.80 | 18.03 | 20.00 | 2.64 | 4.59 |
| FUNDING_EXTREME_SIGNAL | filtered | 103 | 44.53 | 64.53 | 20.00 | 19.33 | 13.83 | 16.91 | 3.35 | 10.94 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 68.94 | 65.00 | -3.94 | 18.40 | 13.82 | 17.00 | 3.00 | 1.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 135 | 54.26 | 64.19 | 9.93 | 21.54 | 19.06 | 17.90 | 0.72 | 14.72 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 83 | 70.96 | 65.00 | -5.96 | 20.15 | 18.64 | 17.41 | 1.35 | 0.47 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 73.25 | 65.00 | -8.25 | 22.35 | 20.00 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 1 | 40.30 | 65.00 | 24.70 | 21.20 | 18.00 | 13.80 | 0.00 | 29.10 |
| MEAN_REVERT | kept | 1 | 72.30 | 65.00 | -7.30 | 21.20 | 18.40 | 14.70 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 167 | 59.28 | 63.74 | 4.46 | 21.20 | 17.69 | 15.80 | 4.78 | 8.73 |
| MOVER_AVWAP_SCALP | kept | 169 | 77.72 | 65.00 | -12.72 | 19.90 | 17.07 | 15.80 | 4.54 | 4.01 |
| MOVER_TREND_PULLBACK | filtered | 1317 | 55.91 | 63.92 | 8.01 | 21.50 | 18.94 | 15.80 | 3.74 | 15.88 |
| MOVER_TREND_PULLBACK | kept | 2568 | 74.93 | 65.00 | -9.93 | 20.59 | 18.82 | 15.80 | 4.20 | 2.07 |
| QUIET_COMPRESSION_BREAK | filtered | 84 | 54.18 | 64.95 | 10.77 | 22.06 | 19.44 | 20.00 | 0.00 | 8.96 |
| QUIET_COMPRESSION_BREAK | kept | 45 | 74.04 | 65.00 | -9.04 | 21.34 | 19.26 | 20.00 | 0.00 | 0.18 |
| SR_FLIP_RETEST | filtered | 81 | 54.32 | 62.65 | 8.33 | 20.87 | 20.00 | 15.43 | 1.81 | 17.32 |
| SR_FLIP_RETEST | kept | 86 | 68.28 | 65.00 | -3.28 | 21.26 | 20.00 | 15.39 | 1.80 | 0.12 |
| TREND_PULLBACK_EMA | filtered | 38 | 53.38 | 65.00 | 11.62 | 20.41 | 19.31 | 17.08 | 4.64 | 10.99 |
| TREND_PULLBACK_EMA | kept | 33 | 79.75 | 65.00 | -14.75 | 20.70 | 19.42 | 18.24 | 5.11 | 1.19 |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 48.15 | 64.24 | 16.09 | 18.65 | 18.39 | 20.00 | 3.69 | 10.85 |
| VOLUME_SURGE_BREAKOUT | kept | 13 | 68.17 | 65.00 | -3.17 | 18.83 | 17.50 | 20.00 | 4.46 | 5.58 |
| WHALE_MOMENTUM | filtered | 109 | 56.59 | 64.57 | 7.98 | 23.18 | 14.54 | 17.00 | 0.00 | 10.95 |
| WHALE_MOMENTUM | kept | 8 | 68.76 | 65.00 | -3.76 | 23.76 | 14.00 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 18 | 44.65 | 17.00 | 18.00 | 12.00 | 11.00 | 5.00 | 2.30 | 3.50 |
| BREAKDOWN_SHORT | kept | 11 | 77.17 | 18.45 | 18.00 | 12.00 | 13.73 | 5.00 | 8.45 | 4.68 |
| DIVERGENCE_CONTINUATION | filtered | 101 | 56.57 | 22.39 | 16.51 | 5.38 | 12.49 | 4.71 | 8.47 | 0.89 |
| DIVERGENCE_CONTINUATION | kept | 85 | 68.93 | 19.35 | 17.76 | 6.74 | 12.81 | 6.23 | 8.86 | 0.48 |
| FAILED_AUCTION_RECLAIM | filtered | 513 | 50.81 | 21.39 | 15.59 | 6.36 | 13.28 | 5.84 | 5.39 | 2.47 |
| FAILED_AUCTION_RECLAIM | kept | 60 | 69.78 | 21.10 | 16.00 | 6.75 | 13.83 | 7.10 | 7.24 | 2.64 |
| FUNDING_EXTREME_SIGNAL | filtered | 103 | 44.53 | 22.28 | 11.40 | 5.13 | 11.56 | 8.57 | 5.27 | 3.35 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 68.94 | 23.40 | 14.80 | 6.00 | 10.80 | 7.20 | 4.74 | 3.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 135 | 54.26 | 23.89 | 15.45 | 5.16 | 12.40 | 5.56 | 5.80 | 0.72 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 83 | 70.96 | 23.75 | 15.83 | 6.25 | 12.08 | 5.98 | 6.40 | 1.35 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 73.25 | 21.00 | 14.00 | 3.00 | 17.00 | 9.25 | 9.00 | 0.00 |
| MEAN_REVERT | filtered | 1 | 40.30 | 25.00 | 18.00 | 6.00 | 13.00 | 5.00 | 2.30 | 0.00 |
| MEAN_REVERT | kept | 1 | 72.30 | 25.00 | 18.00 | 9.00 | 13.00 | 5.00 | 2.30 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 167 | 59.28 | 17.34 | 18.20 | 9.92 | 15.01 | 5.26 | 6.76 | 4.78 |
| MOVER_AVWAP_SCALP | kept | 169 | 77.72 | 19.12 | 18.09 | 11.95 | 13.86 | 7.00 | 8.68 | 4.54 |
| MOVER_TREND_PULLBACK | filtered | 1317 | 55.91 | 18.20 | 18.00 | 7.59 | 12.13 | 6.31 | 7.66 | 3.74 |
| MOVER_TREND_PULLBACK | kept | 2568 | 74.93 | 19.21 | 18.07 | 7.94 | 12.43 | 6.79 | 8.54 | 4.20 |
| QUIET_COMPRESSION_BREAK | filtered | 84 | 54.18 | 18.33 | 17.48 | 10.86 | 14.69 | 6.50 | 4.64 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 45 | 74.04 | 18.42 | 17.47 | 10.87 | 14.20 | 6.63 | 6.95 | 0.00 |
| SR_FLIP_RETEST | filtered | 81 | 54.32 | 21.22 | 15.65 | 4.22 | 14.59 | 6.38 | 7.76 | 1.81 |
| SR_FLIP_RETEST | kept | 86 | 68.28 | 21.09 | 14.74 | 4.60 | 13.64 | 5.17 | 7.73 | 1.80 |
| TREND_PULLBACK_EMA | filtered | 38 | 53.38 | 14.63 | 18.00 | 7.50 | 14.00 | 8.28 | 8.00 | 4.64 |
| TREND_PULLBACK_EMA | kept | 33 | 79.75 | 19.91 | 18.00 | 8.23 | 14.97 | 6.11 | 9.35 | 5.11 |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 48.15 | 18.19 | 14.43 | 13.38 | 13.03 | 5.11 | 4.58 | 3.69 |
| VOLUME_SURGE_BREAKOUT | kept | 13 | 68.17 | 15.85 | 17.69 | 12.00 | 13.77 | 5.38 | 9.22 | 4.46 |
| WHALE_MOMENTUM | filtered | 109 | 56.59 | 21.84 | 15.52 | 6.83 | 13.78 | 6.43 | 3.13 | 0.00 |
| WHALE_MOMENTUM | kept | 8 | 68.76 | 24.00 | 18.00 | 13.88 | 12.25 | 8.88 | 1.76 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 18 | 44.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.60 | **3.60** |
| BREAKDOWN_SHORT | kept | 11 | 77.17 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | **0.33** |
| DIVERGENCE_CONTINUATION | filtered | 101 | 56.57 | 0.00 | 0.00 | 0.59 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | **0.83** |
| DIVERGENCE_CONTINUATION | kept | 85 | 68.93 | 0.00 | 0.00 | 1.45 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.45** |
| FAILED_AUCTION_RECLAIM | filtered | 513 | 50.81 | 0.00 | 0.00 | 0.66 | 0.00 | 0.81 | 0.04 | 0.00 | 0.00 | **1.51** |
| FAILED_AUCTION_RECLAIM | kept | 60 | 69.78 | 0.00 | 0.00 | 0.08 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.08** |
| FUNDING_EXTREME_SIGNAL | filtered | 103 | 44.53 | 0.00 | 0.00 | 7.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **7.98** |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 68.94 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 135 | 54.26 | 0.00 | 0.00 | 0.11 | 0.00 | 2.31 | 0.00 | 0.00 | 0.00 | **2.42** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 83 | 70.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 73.25 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 1 | 40.30 | 0.00 | 0.00 | 0.00 | 0.00 | 21.60 | 0.00 | 0.00 | 0.00 | **21.60** |
| MEAN_REVERT | kept | 1 | 72.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 167 | 59.28 | 0.00 | 0.00 | 0.00 | 0.00 | 2.59 | 0.24 | 0.00 | 0.11 | **2.94** |
| MOVER_AVWAP_SCALP | kept | 169 | 77.72 | 0.00 | 0.00 | 0.50 | 0.00 | 0.17 | 0.04 | 0.00 | 0.14 | **0.85** |
| MOVER_TREND_PULLBACK | filtered | 1317 | 55.91 | 0.37 | 0.00 | 1.08 | 0.00 | 0.21 | 0.02 | 0.00 | 0.02 | **1.70** |
| MOVER_TREND_PULLBACK | kept | 2568 | 74.93 | 0.00 | 0.00 | 0.61 | 0.00 | 0.21 | 0.00 | 0.00 | 0.00 | **0.82** |
| QUIET_COMPRESSION_BREAK | filtered | 84 | 54.18 | 0.00 | 0.00 | 1.12 | 0.00 | 0.31 | 0.00 | 0.00 | 4.90 | **6.33** |
| QUIET_COMPRESSION_BREAK | kept | 45 | 74.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.44 | 0.00 | 0.00 | 0.00 | **0.44** |
| SR_FLIP_RETEST | filtered | 81 | 54.32 | 0.00 | 0.00 | 0.00 | 0.00 | 1.87 | 0.00 | 0.00 | 0.00 | **1.87** |
| SR_FLIP_RETEST | kept | 86 | 68.28 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 38 | 53.38 | 0.00 | 0.00 | 2.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.23** |
| TREND_PULLBACK_EMA | kept | 33 | 79.75 | 0.00 | 0.00 | 0.87 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.87** |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 48.15 | 0.00 | 0.00 | 0.52 | 0.00 | 0.00 | 0.00 | 0.00 | 3.08 | **3.60** |
| VOLUME_SURGE_BREAKOUT | kept | 13 | 68.17 | 0.00 | 0.00 | 2.58 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.58** |
| WHALE_MOMENTUM | filtered | 109 | 56.59 | 0.00 | 0.00 | 0.00 | 0.00 | 0.86 | 0.00 | 0.00 | 0.00 | **0.86** |
| WHALE_MOMENTUM | kept | 8 | 68.76 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **215621 held of 1114372 seen** across 21 strategies; 4879 cells past the sample floor; **2690 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 50303 | 573/49730/0 | 43% | -0.18 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/MAJOR (+1.17R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 27727 | 204/27523/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 17667 | 292/17375/0 | 47% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.60R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 16835 | 290/16545/0 | 40% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.69R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 15861 | 83/15778/0 | 40% | -0.29 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 13977 | 206/13771/0 | 39% | -0.41 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10386 | 556/9830/0 | 46% | -0.10 | ASIA/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN (+1.71R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8729 | 0/0/8729 | 42% | -0.11 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.53R) | OVERLAP/MARKDOWN/EXPANDED/BTC_FALLING (-0.94R) |
| SR_FLIP_RETEST | 8468 | 39/8429/0 | 47% | -0.28 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8307 | 0/0/8307 | 36% | -0.14 | ASIA/MARKDOWN/NORMAL/BTC_FALLING (+0.68R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8037 | 0/0/8037 | 35% | -0.39 | ASIA/MARKDOWN/CASCADE/BTC_FALLING (+0.04R) | NY/QUIET/COMPRESSED/BTC_NEUTRAL (-0.95R) |
| MEAN_REVERT | 6475 | 85/6390/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5441 | 6/5435/0 | 34% | -0.39 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5048 | 0/5048/0 | 36% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4708 | 4/4704/0 | 48% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3671 | 6/3665/0 | 49% | +0.19 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 1944 | 0/0/1944 | 51% | -0.10 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (+0.18R) | LONDON/MARKDOWN/CASCADE/BTC_FALLING (-0.79R) |
| BREAKDOWN_SHORT | 943 | 98/845/0 | 34% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 300 | 48/252/0 | 45% | -0.15 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 198 | 14/184/0 | 66% | +0.34 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 572 | 29% / -0.51R | 572 | 52% / -0.09R | +0.42 | **ATR** |
| TREND_PULLBACK_EMA | 1689 | 39% / -0.36R | 1689 | 50% / -0.09R | +0.28 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2283 | 44% / -0.36R | 2283 | 57% / -0.12R | +0.24 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| SR_FLIP_RETEST | 986 | 47% / -0.26R | 986 | 52% / -0.13R | +0.13 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 295 | 38% / -0.16R | 295 | 48% / -0.03R | +0.13 | **ATR** |
| MA_CROSS_TREND_SHIFT | 97 | 48% / -0.11R | 97 | 53% / +0.00R | +0.11 | **ATR** |
| WHALE_MOMENTUM | 520 | 47% / -0.29R | 520 | 49% / -0.18R | +0.11 | **ATR** |
| MOVER_TREND_PULLBACK | 9635 | 47% / -0.15R | 9635 | 53% / -0.04R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3242 | 47% / -0.13R | 3242 | 53% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 75 | 40% / -0.17R | 75 | 45% / -0.09R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 1969 | 42% / -0.21R | 1969 | 44% / -0.12R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2426 | 47% / -0.13R | 2426 | 52% / -0.06R | +0.07 | **ATR** |
| RANGE_FADE | 209 | 43% / +0.04R | 209 | 50% / +0.09R | +0.05 | **ATR** |
| MEAN_REVERT | 591 | 45% / -0.19R | 591 | 44% / -0.19R | -0.00 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 1885 | 49% / -0.08R | 1885 | 49% / -0.08R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12760 | 27% | -0.23R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3242 | 51% | -0.02R | 249 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 184 | 47% | -0.04R | 83 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2138 | 33% / -0.16R | +0.90 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2620 | 39% / -0.15R | +0.86 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3886 | 36% / -0.16R | +0.69 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11783 | 37% / -0.11R | +0.42 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2793 | 36% / -0.13R | +0.15 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 187 | 34% / -0.37R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1831 | 37% / -0.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1657 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 435 | 34% / -0.16R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 693 | 32% / -0.29R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 485 | 48% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 126 | 44% / +0.16R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 148 | 45% / +0.02R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 834 | 35% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 146 | 32% / +0.06R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 56 | 54% / +0.34R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 993/18949 disagreed (5.2%) (streak 47/6) (sustained 47 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.47R (bound 0.3) (streak 295/6) (sustained 295 cycles)
- **ALERT** `range_fade_emission` — 5984 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3665, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 294/6) (sustained 294 cycles)
- **ALERT** `tuned_variants` — 196 non-stamps — atr_arm_uncomputable=196 (seen=6285 stamped=868 skipped=5221) (streak 295/6) (sustained 295 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 44 fed / 0 quiet / 0 never delivered of 44 subscribed; 138323734 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 32 arms current, none stalled; covering 2118/2118 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 14m ago | 0 |
| atr_trail_live_arms | ok | 67 arms current, none stalled; covering 1122/1122 signals (100%) | 0 |
| auto_dispatch | ok | 90 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=90. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 145/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 59219.90 | 0 |
| candle_coverage | ok | 83/83 symbols with ≥20 15m candles, 83/83 updated within 45m [fresh=83; 76 Tier-1 futures + 7 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 778 dup bars, 0 undedupable; ws 0 out-of-order, 289 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 66 cohorts, 30 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +83 / upstream +21 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1404/1423 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 7 promoted today, nothing refused | 0 |
| dark_resolution | violating | 5 of 106 open dark rows are not being advanced (worst: REUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 95/120) | 95 |
| dark_sar_arms | ok | no open arms; covering 1400/1419 signals (99%) | 0 |
| depth_feed | ok | 44/44 books fresh (stale 0, never 0, thin 0); 25862781 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 76 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.47R (bound 0.3) (streak 295/6) | 295 |
| emission_controller | ok | last cycle 1404s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=452, MOVER_AVWAP_SCALP=243, MOVER_TREND_PULLBACK=4457, RANGE_FADE=544, TREND_PULLBACK_EMA=304), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 7526 evaluated, 2456 suppressed, 2483 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,306 reads/day of 50,000 [engine 1,306, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 5280 sealed bars over 44 symbols; 1574 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +37 / upstream +430 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 99336 frozen value(s) avoided; 449577 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6390 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +36 / upstream +430 | 0 |
| mover_admission_metadata | ok | 961 symbols known, 252 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 7 held, 7 with scan counts, 6 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 10 locked / 10 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2287 rows held, 4093984 evicted (sampled: execution:trigger_not_confirmed 288/1420624, execution:overextended 287/1237629, setup_compat:regime_STRONG_TREND 287/730387) | 0 |
| price_action_lane | ok | 542845 evaluated, 843 emitted; layer1 843 stamped / 0 blind; cooldown=68658, delta_opposed=48879, no_footprint=217893, no_opposing_target=522, no_sweep=159396, rr_below_floor=46654 | 0 |
| promoted_pair_integrity | ok | 7/7 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 5984 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3665, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 294/6) | 294 |
| range_fade_path | ok | output +42 / upstream +430 | 0 |
| sar_alignment_crosscheck | violating | 993/18949 disagreed (5.2%) (streak 47/6) | 47 |
| sar_exit_shadow | ok | output +16 / upstream +430 | 0 |
| sar_hold_arm | ok | 1839 held arms settled, 162 unscored, 64 still walking (54 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 7/86 unfetchable (8%); top cause: located bar does not contain the stamp; symbols: AAVEUSDT, AKEUSDT, AVAXUSDT, LITUSDT, PUMPUSDT +2 more | 0 |
| sar_live_arms | ok | 65 arms current, none stalled; covering 1119/1119 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 10 resolved, 69 still mid-window | 0 |
| scan_cycle | ok | last 109.12s, worst 375.63s over 6660 lifetime cycles; lifetime 350 over 60s, 98 over 120s (plus 2/0 during boot warm-up, not counted); recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 26.48s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 193172 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 4m ago | 0 |
| snapshot_writer | ok | last cycle 65s ago (66.72s to run, worst 196.35s), 1276 overrun(s) of 5941 cycles, TTL 900s; slowest signals=17.87s, positions_diag=5.69s, desk=4.99s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +84 / upstream +430 | 0 |
| structural_snap | ok | 6000/6000 measured, 43 blind, 0 levels moved (refusals: redetect_cooldown=1063) | 0 |
| structural_veto_lane | ok | 1826 stamped; 0 with no readable level book, 20 with clear air ahead, 1478 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +430 / upstream +21 | 0 |
| tuned_variants | violating | 196 non-stamps — atr_arm_uncomputable=196 (seen=6285 stamped=868 skipped=5221) (streak 295/6) | 295 |
| unlock_shorts | ok | 12 open, 49 scheduled, calendar 3.7h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1473859`
- `Path funnel` emissions: `39`
- `Regime distribution` emissions: `39`
- `QUIET_SCALP_BLOCK` events: `282`
- `confidence_gate` events: `5873`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **69**
- Total REST-fallback activations: **3**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 3 | 47612 | 47612 | 52845 | 0 |
| futures_aggtrade | 58 | 16431 | 53234 | 64903 | 0 |
| futures_depth | 6 | 11714 | 36174 | 37548 | 0 |
| futures_liq | 1 | 7548 | 7548 | 7548 | 0 |
| futures_mover | 1 | 56322 | 56322 | 56322 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 3 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=217901] state[populated=217901] buckets[many=217901] sources[none] quality[none]
- funding_rate: presence[absent=9417, present=208484] state[empty=9417, populated=208484] buckets[few=208484, none=9417] sources[none] quality[none]
- liquidation_clusters: presence[absent=132130, present=85771] state[empty=132130, populated=85771] buckets[few=68811, none=132130, some=16960] sources[none] quality[none]
- oi_snapshot: presence[absent=9417, present=208484] state[empty=9417, populated=208484] buckets[few=544, many=206112, none=9417, some=1828] sources[none] quality[none]
- order_book: presence[absent=79042, present=138859] state[populated=138859, unavailable=79042] buckets[few=138859, none=79042] sources[book_ticker=138859, unavailable=79042] quality[none=79042, top_of_book_only=138859]
- orderblocks: presence[absent=217901] state[empty=217901] buckets[none=217901] sources[measured_dark=217901] quality[none]
- recent_ticks: presence[present=217901] state[populated=217901] buckets[many=217901] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.526048064231873` sec
- Median create→first breach: `5887.409318089485` sec
- Median create→terminal: `5887.409371972084` sec
- Median first breach→terminal: `6.854534149169922e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.6}, "under_180s": {"count": 1, "pct": 1.6}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.6}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 1.6}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.1159400438321876 | 1.2824102592820723 | 0.8701895791577032 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 4 | 4 | 1.1575732216508428 | 2.1059476317131662 | 0.6154589558868897 | 0 | 4 |
| FAILED_AUCTION_RECLAIM | 14 | 14 | 1.042941335120405 | 1.229599050904734 | 0.8778371491556198 | 0 | 13 |
| LIQUIDITY_SWEEP_REVERSAL | 5 | 5 | 0.8492075139418721 | 1.040553822486219 | 0.8350207852194007 | 0 | 5 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 1.0980822038093057 | 1.065205402010051 | 1.0308642837683848 | 1 | 0 |
| MOVER_AVWAP_SCALP | 5 | 5 | 1.8682672611902946 | 2.193718931943988 | 0.8665501236974695 | 2 | 3 |
| MOVER_TREND_PULLBACK | 24 | 24 | 4.105517844999493 | 3.0 | 1.372908748728784 | 16 | 8 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.0515513110939785 | 1.1617803858096636 | 0.8956263993732787 | 0 | 9 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1.9841891045710591 | 1.67391984971822 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 4 | 2.8106630064181917 | 2.749890442355809 | 0 | 0 | 0 | 2 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 14 | 1.75820492194122 | 1.6103964370346433 | 2 | 0 | 0 | 7 | 2 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 5 | 1.386755159786959 | 1.3073687511198668 | 0 | 0 | 0 | 2 | 0 | 3 |
| MA_CROSS_TREND_SHIFT | 1 | 5.497236180904533 | 1.4383847810481067 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 5 | 1.868755874974572 | 2.811830130293148 | 5 | 2 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 24 | 5.761683010034401 | 3.964545000000003 | 6 | 2 | 1 | 17 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 10 | 3.0156336917943944 | 1.6307223225245022 | 0 | 0 | 0 | 8 | 0 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.1159 | 20295.029886960983 | 20295.02994298935 |
| DIVERGENCE_CONTINUATION | 4 | 4 | 25.0 | 50.0 | 25.0 | 0.0 | -0.1964 | 5601.343696117401 | 5601.63966012001 |
| FAILED_AUCTION_RECLAIM | 14 | 14 | 21.4 | 35.7 | 21.4 | 0.0 | -0.1678 | 9296.117863535881 | 9296.117901563644 |
| LIQUIDITY_SWEEP_REVERSAL | 5 | 5 | 40.0 | 60.0 | 40.0 | 0.0 | -0.3824 | 5883.408390045166 | 5883.40841293335 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0981 | 5250.670912027359 | 5250.670933008194 |
| MOVER_AVWAP_SCALP | 5 | 5 | 40.0 | 20.0 | 40.0 | 0.0 | 1.0202 | 3464.7469980716705 | 3464.7470409870148 |
| MOVER_TREND_PULLBACK | 24 | 24 | 8.3 | 66.7 | 8.3 | 0.0 | -1.4739 | 3126.4536085128784 | 3126.4536670446396 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 0.0 | 80.0 | 0.0 | 0.0 | -0.8537 | 11099.332492470741 | 11099.332522511482 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 998 | 13 | 375 | 0.0 | 0.0 | None | None | 623 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1084 | 14 | 971 | 0.0 | 0.0 | None | None | 113 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-98`
- Gating Δ: `-22875`
- No-generation Δ: `-474309`
- Fast failures Δ: `1`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -0.1964, "current_avg_pnl": -0.1964, "current_win_rate": 25.0, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 25.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.8048, "current_avg_pnl": -0.1678, "current_win_rate": 21.4, "previous_avg_pnl": -0.9726, "previous_win_rate": 0.0, "win_rate_delta": 21.4}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 0.4612, "current_avg_pnl": -0.3824, "current_win_rate": 40.0, "previous_avg_pnl": -0.8436, "previous_win_rate": 0.0, "win_rate_delta": 40.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.6981, "current_avg_pnl": 1.0202, "current_win_rate": 40.0, "previous_avg_pnl": 0.3221, "previous_win_rate": 42.9, "win_rate_delta": -2.9}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -2.8143, "current_avg_pnl": -1.4739, "current_win_rate": 8.3, "previous_avg_pnl": 1.3404, "previous_win_rate": 44.8, "win_rate_delta": -36.5}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.7969, "current_avg_pnl": -0.8537, "current_win_rate": 0.0, "previous_avg_pnl": -0.0568, "previous_win_rate": 27.3, "win_rate_delta": -27.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 13, "geometry_changed_delta": 0, "geometry_preserved_delta": 612, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -21, "geometry_changed_delta": 0, "geometry_preserved_delta": -301, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
