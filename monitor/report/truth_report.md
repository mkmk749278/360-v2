# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `3` sec (warning=False)
- Latest performance record age: `952` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 63 | 63 | 46 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 12145 | 12145 | 11122 | 11 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 84803 | 84812 | 21 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 84105 | 84105 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 83560 | 79927 | 4155 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 84144 | 83306 | 915 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 83453 | 83285 | 209 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 71897 | 71919 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 84234 | 84295 | 9 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 84315 | 81592 | 4017 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 89976 | 96276 | 715 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 84836 | 77546 | 12330 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 83116 | 83116 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 84113 | 84131 | 7 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 83501 | 83368 | 181 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 85616 | 83566 | 2661 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 83123 | 83297 | 144 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 71399 | 68417 | 3372 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 71794 | 71334 | 555 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 84754 | 84757 | 37 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 71923 | 71959 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2571 | 2571 | 1861 | 8 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 661 | 661 | 69 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 16989 | 16989 | 16143 | 36 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 16 | 16 | 7 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 9980 | 9980 | 6376 | 0 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1558 | 1558 | 331 | 43 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 30534 | 30534 | 11825 | 388 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 9 | 9 | 0 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 875 | 875 | 464 | 26 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 6025 | 6025 | 4679 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 524 | 524 | 179 | 5 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1788 | 1788 | 1415 | 29 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 174 | 174 | 0 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=84812): breakout_not_found=48222, basic_filters_failed=24382, move_not_fresh=8019, breakout_stale=3243, retest_proximity_failed=713, volume_spike_missing=196, missing_fvg_or_orderblock=23, move_exhausted=14
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=84105): cls_disabled_merged_into_lsr=84105
- **EVAL::DIVERGENCE_CONTINUATION** (total=79927): cvd_divergence_failed=31929, basic_filters_failed=22055, h1_trend_not_aligned=17573, ema_alignment_reject=7290, retest_proximity_failed=656, missing_fvg_or_orderblock=422, cvd_insufficient=2
- **EVAL::FAILED_AUCTION_RECLAIM** (total=83306): auction_not_detected=52719, basic_filters_failed=21707, reclaim_hold_failed=3986, tail_too_small=2796, regime_blocked=2038, rsi_reject=60
- **EVAL::FUNDING_EXTREME** (total=83285): funding_not_extreme=56232, basic_filters_failed=19830, missing_funding_rate=4825, ema_alignment_reject=1263, rsi_reject=738, momentum_reject=188, cvd_divergence_failed=171, missing_fvg_or_orderblock=38
- **EVAL::LIQUIDATION_REVERSAL** (total=71919): cascade_threshold_not_met=49935, basic_filters_failed=21431, rsi_reject=271, cvd_divergence_failed=253, missing_fvg_or_orderblock=15, volume_spike_missing=14
- **EVAL::MA_CROSS_TREND_SHIFT** (total=84295): no_ma_cross=60318, basic_filters_failed=22089, ma_cross_cooldown=1330, ma_cross_htf_misaligned=558
- **EVAL::MEAN_REVERT** (total=81592): no_extension=69042, basic_filters_failed=12550
- **EVAL::MOVER_AVWAP_SCALP** (total=96276): no_avwap_tag=38036, basic_filters_failed=24913, no_mover_leg=24465, avwap_slope_against=5046, avwap_reclaim_no_volume=2242, no_avwap_reclaim=1530, anchor_too_recent=44
- **EVAL::MOVER_TREND_PULLBACK** (total=77546): mover_run_too_small=34307, basic_filters_failed=24648, no_reclaim=16675, no_pullback_tag=1916
- **EVAL::OPENING_RANGE_BREAKOUT** (total=83116): feature_disabled=83116
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=84131): regime_blocked=56693, breakout_not_found=18666, basic_filters_failed=5123, adx_reject=3594, ema_alignment_reject=55
- **EVAL::QUIET_COMPRESSION_BREAK** (total=83368): regime_blocked=29347, compression_not_detected=29223, basic_filters_failed=16555, breakout_not_detected=7671, volume_confirmation_failed=534, rsi_reject=23, missing_fvg_or_orderblock=15
- **EVAL::RANGE_FADE** (total=83566): no_range_edge=71009, basic_filters_failed=12557
- **EVAL::SR_FLIP_RETEST** (total=83297): flip_close_not_confirmed=52763, basic_filters_failed=21650, long_break_volume_thin=2059, regime_blocked=2017, h1_break_not_confirmed=1764, retest_out_of_zone=1756, reclaim_hold_failed=747, whipsaw_flip=198, ema_alignment_reject=145, long_acceptance_not_held=90, wick_quality_failed=74, missing_fvg_or_orderblock=34
- **EVAL::STANDARD** (total=68417): momentum_reject=23386, adx_reject=19833, basic_filters_failed=8788, sweeps_not_detected=6699, macd_reject=5467, ema_alignment_reject=2938, htf_poi_unanchored=1099, rsi_reject=104, invalid_sl_geometry=101, mtf_reject=2
- **EVAL::TREND_PULLBACK** (total=71334): h1_trend_not_aligned=20885, h1_pullback_not_confirmed=14726, ema_alignment_reject=11253, basic_filters_failed=10945, no_ema_reclaim_close=4050, ema_not_tested_prev=3795, body_conviction_fail=2444, rsi_reject=1395, prev_already_below_emas=944, no_prev_low_break=404, momentum_flat=167, prev_already_above_emas=158, no_prev_high_break=57, momentum_reject=47, missing_fvg_or_orderblock=35, ema21_not_tagged=29
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=84757): breakout_not_found=45504, basic_filters_failed=24380, move_not_fresh=9689, breakout_stale=3712, retest_proximity_failed=1159, volume_spike_missing=239, move_exhausted=56, missing_fvg_or_orderblock=18
- **EVAL::WHALE_MOMENTUM** (total=71959): momentum_reject=51843, recent_ticks_insufficient=15377, basic_filters_failed=4739

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=25): execution:overextended=25
- **DIVERGENCE_CONTINUATION** (total=344): setup_compat:regime_VOLATILE_UNSUITABLE=276, execution:overextended=43, setup_compat:regime_BREAKOUT_EXPANSION=25
- **FAILED_AUCTION_RECLAIM** (total=875): execution:overextended=500, setup_compat:regime_STRONG_TREND=374, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **FUNDING_EXTREME_SIGNAL** (total=547): execution:trigger_not_confirmed=547
- **LIQUIDATION_REVERSAL** (total=2): execution:trigger_not_confirmed=2
- **LIQUIDITY_SWEEP_REVERSAL** (total=3991): execution:trigger_not_confirmed=1444, execution:overextended=1340, setup_compat:regime_STRONG_TREND=1207
- **MA_CROSS_TREND_SHIFT** (total=12): setup_compat:regime_DIRTY_RANGE=5, execution:trigger_not_confirmed=4, setup_compat:regime_CLEAN_RANGE=2, execution:overextended=1
- **MEAN_REVERT** (total=4340): setup_compat:regime_STRONG_TREND=2223, setup_compat:regime_WEAK_TREND=1644, execution:overextended=420, entry_quality=53
- **MOVER_AVWAP_SCALP** (total=1034): execution:overextended=664, execution:trigger_not_confirmed=186, entry_quality=184
- **MOVER_TREND_PULLBACK** (total=13349): execution:trigger_not_confirmed=6928, execution:overextended=3787, entry_quality=2634
- **RANGE_FADE** (total=3680): setup_compat:regime_WEAK_TREND=1455, setup_compat:regime_STRONG_TREND=1429, setup_compat:regime_VOLATILE_UNSUITABLE=431, execution:overextended=298, setup_compat:regime_BREAKOUT_EXPANSION=67
- **TREND_PULLBACK_EMA** (total=1605): setup_compat:regime_CLEAN_RANGE=1020, setup_compat:regime_DIRTY_RANGE=390, setup_compat:regime_VOLATILE_UNSUITABLE=114, entry_quality=81
- **VOLUME_SURGE_BREAKOUT** (total=25): execution:overextended=25

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 216784 | 46.8% |
| QUIET | 101073 | 21.8% |
| TRENDING_UP | 64071 | 13.8% |
| TRENDING_DOWN | 59746 | 12.9% |
| VOLATILE | 21378 | 4.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **235**
- Average confidence gap to threshold: **12.30** (samples=235) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ADAUSDT=25, LINKUSDT=23, ETHUSDT=23, INJUSDT=13, LTCUSDT=13, CAPUSDT=12, TAOUSDT=11, HYPEUSDT=11, XLMUSDT=11, BTCUSDT=10

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 17 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 151 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 20 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 76 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 299 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 20 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 26 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 55 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 13 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 130 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 28 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 157 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 4 |
| MEAN_REVERT | filtered | min_confidence | 32 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 22 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 242 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 16 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 381 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 2528 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 19 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 6659 |
| POST_DISPLACEMENT_CONTINUATION | filtered | min_confidence | 9 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 88 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 82 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 73 |
| SR_FLIP_RETEST | filtered | min_confidence | 28 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 13 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 39 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 63 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 15 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 93 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 81 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 25 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 17 | 78.62 | 65.00 | -13.62 | 19.46 | 17.76 | 20.00 | 4.56 | 2.17 |
| DIVERGENCE_CONTINUATION | filtered | 171 | 56.76 | 63.61 | 6.85 | 19.89 | 19.93 | 16.93 | 1.06 | 11.74 |
| DIVERGENCE_CONTINUATION | kept | 76 | 70.77 | 65.00 | -5.77 | 20.89 | 19.13 | 19.12 | 3.76 | 3.17 |
| FAILED_AUCTION_RECLAIM | filtered | 319 | 53.62 | 64.90 | 11.28 | 20.66 | 18.58 | 20.00 | 2.35 | 7.99 |
| FAILED_AUCTION_RECLAIM | kept | 26 | 71.28 | 65.00 | -6.28 | 20.63 | 18.03 | 20.00 | 3.44 | 2.23 |
| FUNDING_EXTREME_SIGNAL | filtered | 55 | 49.53 | 64.27 | 14.74 | 19.83 | 14.67 | 17.15 | 2.85 | 13.93 |
| FUNDING_EXTREME_SIGNAL | kept | 13 | 67.85 | 65.00 | -2.85 | 18.64 | 15.38 | 17.00 | 4.08 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 158 | 59.59 | 65.00 | 5.41 | 21.13 | 18.55 | 18.05 | 2.94 | 8.84 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 157 | 70.76 | 65.00 | -5.76 | 20.19 | 18.97 | 17.86 | 2.03 | 0.28 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 57.70 | 61.00 | 3.30 | 20.40 | 19.50 | 15.80 | 0.00 | 4.80 |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.70 | 65.00 | -2.70 | 20.83 | 18.90 | 15.80 | 0.00 | 3.00 |
| MEAN_REVERT | filtered | 54 | 57.02 | 65.00 | 7.98 | 19.42 | 16.00 | 16.45 | 0.00 | 20.87 |
| MOVER_AVWAP_SCALP | filtered | 261 | 54.70 | 63.77 | 9.07 | 20.35 | 15.44 | 15.80 | 4.45 | 14.80 |
| MOVER_AVWAP_SCALP | kept | 381 | 78.22 | 65.00 | -13.22 | 19.95 | 15.94 | 15.80 | 4.07 | 4.15 |
| MOVER_TREND_PULLBACK | filtered | 2547 | 56.26 | 64.18 | 7.92 | 19.35 | 18.75 | 15.80 | 3.85 | 17.61 |
| MOVER_TREND_PULLBACK | kept | 6659 | 75.82 | 65.00 | -10.82 | 20.05 | 18.74 | 15.80 | 4.31 | 2.02 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 57.94 | 61.00 | 3.06 | 20.08 | 20.00 | 20.00 | 5.83 | 20.00 |
| QUIET_COMPRESSION_BREAK | filtered | 170 | 47.58 | 65.00 | 17.42 | 21.00 | 19.54 | 20.00 | 0.00 | 9.12 |
| QUIET_COMPRESSION_BREAK | kept | 73 | 72.68 | 65.00 | -7.68 | 21.36 | 18.89 | 20.00 | 0.00 | 3.72 |
| SR_FLIP_RETEST | filtered | 41 | 54.69 | 65.00 | 10.31 | 20.29 | 20.00 | 17.14 | 2.17 | 17.97 |
| SR_FLIP_RETEST | kept | 39 | 71.96 | 65.00 | -6.96 | 22.99 | 20.00 | 15.20 | 2.31 | -0.12 |
| TREND_PULLBACK_EMA | filtered | 78 | 59.30 | 64.69 | 5.39 | 20.58 | 19.88 | 17.84 | 4.71 | 16.50 |
| TREND_PULLBACK_EMA | kept | 93 | 73.12 | 65.00 | -8.12 | 22.37 | 19.95 | 18.19 | 4.71 | 2.36 |
| VOLUME_SURGE_BREAKOUT | filtered | 81 | 47.91 | 64.41 | 16.50 | 18.98 | 17.26 | 20.00 | 3.60 | 12.07 |
| VOLUME_SURGE_BREAKOUT | kept | 25 | 74.61 | 65.00 | -9.61 | 20.30 | 16.66 | 20.00 | 4.56 | 2.92 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 17 | 78.62 | 17.47 | 17.76 | 14.82 | 11.18 | 5.00 | 10.00 | 4.56 |
| DIVERGENCE_CONTINUATION | filtered | 171 | 56.76 | 20.56 | 15.19 | 4.19 | 13.66 | 5.40 | 8.43 | 1.06 |
| DIVERGENCE_CONTINUATION | kept | 76 | 70.77 | 22.89 | 14.84 | 8.09 | 12.49 | 4.91 | 7.85 | 3.76 |
| FAILED_AUCTION_RECLAIM | filtered | 319 | 53.62 | 21.95 | 17.21 | 4.43 | 14.21 | 6.76 | 4.95 | 2.35 |
| FAILED_AUCTION_RECLAIM | kept | 26 | 71.28 | 22.54 | 17.54 | 4.15 | 11.38 | 7.63 | 6.82 | 3.44 |
| FUNDING_EXTREME_SIGNAL | filtered | 55 | 49.53 | 22.09 | 12.76 | 4.04 | 12.40 | 8.81 | 6.23 | 2.85 |
| FUNDING_EXTREME_SIGNAL | kept | 13 | 67.85 | 25.00 | 8.00 | 6.00 | 10.85 | 5.00 | 8.93 | 4.08 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 158 | 59.59 | 24.24 | 14.00 | 4.84 | 11.84 | 6.21 | 4.37 | 2.94 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 157 | 70.76 | 23.68 | 14.71 | 5.27 | 12.34 | 5.69 | 7.32 | 2.03 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 57.70 | 25.00 | 14.00 | 12.00 | 14.00 | 2.50 | 10.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.70 | 22.50 | 14.00 | 6.00 | 13.25 | 7.12 | 7.83 | 0.00 |
| MEAN_REVERT | filtered | 54 | 57.02 | 22.33 | 18.00 | 14.50 | 11.22 | 5.00 | 6.84 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 261 | 54.70 | 18.07 | 18.01 | 11.75 | 14.46 | 7.54 | 7.31 | 4.45 |
| MOVER_AVWAP_SCALP | kept | 381 | 78.22 | 20.21 | 18.47 | 11.99 | 13.28 | 6.63 | 8.51 | 4.07 |
| MOVER_TREND_PULLBACK | filtered | 2547 | 56.26 | 17.75 | 18.08 | 8.01 | 12.88 | 6.08 | 9.28 | 3.85 |
| MOVER_TREND_PULLBACK | kept | 6659 | 75.82 | 19.49 | 18.04 | 7.94 | 12.56 | 6.66 | 9.04 | 4.31 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 57.94 | 24.11 | 18.00 | 15.00 | 17.00 | 5.00 | 8.00 | 5.83 |
| QUIET_COMPRESSION_BREAK | filtered | 170 | 47.58 | 20.53 | 15.93 | 11.88 | 14.16 | 5.36 | 3.65 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 73 | 72.68 | 20.29 | 16.19 | 10.85 | 14.16 | 6.91 | 8.04 | 0.00 |
| SR_FLIP_RETEST | filtered | 41 | 54.69 | 22.61 | 14.83 | 5.05 | 13.56 | 5.51 | 8.95 | 2.17 |
| SR_FLIP_RETEST | kept | 39 | 71.96 | 23.97 | 11.59 | 3.23 | 13.85 | 7.82 | 9.38 | 2.31 |
| TREND_PULLBACK_EMA | filtered | 78 | 59.30 | 16.44 | 18.00 | 7.71 | 15.35 | 6.58 | 9.32 | 4.71 |
| TREND_PULLBACK_EMA | kept | 93 | 73.12 | 15.13 | 18.00 | 7.56 | 14.23 | 6.81 | 9.27 | 4.71 |
| VOLUME_SURGE_BREAKOUT | filtered | 81 | 47.91 | 17.64 | 15.68 | 13.37 | 14.21 | 4.72 | 4.05 | 3.60 |
| VOLUME_SURGE_BREAKOUT | kept | 25 | 74.61 | 17.64 | 17.84 | 12.24 | 11.84 | 5.00 | 9.61 | 4.56 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 17 | 78.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 171 | 56.76 | 0.00 | 0.00 | 1.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.06** |
| DIVERGENCE_CONTINUATION | kept | 76 | 70.77 | 0.00 | 0.00 | 1.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.03** |
| FAILED_AUCTION_RECLAIM | filtered | 319 | 53.62 | 0.00 | 0.00 | 0.30 | 0.00 | 1.20 | 0.00 | 0.00 | 0.00 | **1.50** |
| FAILED_AUCTION_RECLAIM | kept | 26 | 71.28 | 0.00 | 0.00 | 1.54 | 0.00 | 0.46 | 0.00 | 0.00 | 0.00 | **2.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 55 | 49.53 | 0.00 | 0.00 | 8.36 | 0.00 | 0.65 | 0.00 | 0.00 | 0.00 | **9.01** |
| FUNDING_EXTREME_SIGNAL | kept | 13 | 67.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 158 | 59.59 | 0.00 | 0.00 | 2.48 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.48** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 157 | 70.76 | 0.00 | 0.00 | 0.05 | 0.00 | 0.08 | 0.00 | 0.00 | 0.00 | **0.13** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 57.70 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| MA_CROSS_TREND_SHIFT | kept | 4 | 67.70 | 0.00 | 0.00 | 0.00 | 0.00 | 3.00 | 0.00 | 0.00 | 0.00 | **3.00** |
| MEAN_REVERT | filtered | 54 | 57.02 | 0.00 | 0.00 | 0.00 | 0.00 | 8.80 | 0.00 | 0.00 | 0.00 | **8.80** |
| MOVER_AVWAP_SCALP | filtered | 261 | 54.70 | 0.52 | 0.00 | 1.13 | 0.00 | 3.55 | 0.00 | 0.00 | 0.62 | **5.82** |
| MOVER_AVWAP_SCALP | kept | 381 | 78.22 | 0.56 | 0.00 | 0.80 | 0.00 | 2.05 | 0.00 | 0.00 | 0.17 | **3.58** |
| MOVER_TREND_PULLBACK | filtered | 2547 | 56.26 | 2.14 | 0.00 | 2.36 | 0.00 | 1.15 | 0.09 | 0.00 | 0.00 | **5.74** |
| MOVER_TREND_PULLBACK | kept | 6659 | 75.82 | 0.08 | 0.00 | 0.23 | 0.00 | 0.05 | 0.04 | 0.00 | 0.00 | **0.40** |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 57.94 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 170 | 47.58 | 0.00 | 0.00 | 0.13 | 0.00 | 0.10 | 0.00 | 0.00 | 2.68 | **2.91** |
| QUIET_COMPRESSION_BREAK | kept | 73 | 72.68 | 0.00 | 0.00 | 0.22 | 0.00 | 0.24 | 0.00 | 0.00 | 0.08 | **0.54** |
| SR_FLIP_RETEST | filtered | 41 | 54.69 | 0.00 | 0.00 | 1.17 | 0.00 | 3.16 | 0.00 | 0.00 | 0.00 | **4.33** |
| SR_FLIP_RETEST | kept | 39 | 71.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 78 | 59.30 | 0.00 | 0.00 | 2.63 | 0.00 | 4.31 | 0.38 | 0.00 | 0.00 | **7.32** |
| TREND_PULLBACK_EMA | kept | 93 | 73.12 | 0.00 | 0.00 | 0.41 | 0.00 | 0.26 | 0.00 | 0.00 | 0.00 | **0.67** |
| VOLUME_SURGE_BREAKOUT | filtered | 81 | 47.91 | 0.00 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | 0.00 | 2.81 | **3.05** |
| VOLUME_SURGE_BREAKOUT | kept | 25 | 74.61 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **47351 held of 82789 seen** across 19 strategies; 1075 cells past the sample floor; **373 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 22478 | 272/22206/0 | 38% | -0.29 | OFF_HOURS/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL (+1.20R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/MIDCAP (-1.22R) |
| MOVER_AVWAP_SCALP | 5669 | 64/5605/0 | 41% | -0.22 | OFF_HOURS/MARKDOWN/NORMAL/BTC_NEUTRAL/MAJOR (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 2460 | 129/2331/0 | 52% | -0.06 | ASIA/RANGE/NORMAL/BTC_NEUTRAL/MAJOR (+0.34R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-0.67R) |
| DIVERGENCE_CONTINUATION | 2326 | 38/2288/0 | 50% | -0.02 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| FAILED_AUCTION_RECLAIM | 2116 | 82/2034/0 | 37% | -0.28 | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.03R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| TREND_PULLBACK_EMA | 2058 | 18/2040/0 | 42% | -0.31 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN (-1.35R) |
| SHADOW_MEAN_REVERT | 1944 | 0/0/1944 | 39% | -0.21 | OVERLAP/MARKDOWN/CASCADE/BTC_NEUTRAL (+0.35R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.15R) |
| SHADOW_FUNDING_FADE | 1856 | 0/0/1856 | 26% | -0.56 | ASIA/RANGE/NORMAL/BTC_RISING (-0.16R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_RANGE_FADE | 1583 | 0/0/1583 | 33% | -0.25 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.30R) | NY/MARKUP/CASCADE/BTC_RISING (-0.98R) |
| LIQUIDITY_SWEEP_REVERSAL | 1498 | 36/1462/0 | 44% | -0.27 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.41R) |
| FUNDING_EXTREME_SIGNAL | 826 | 0/826/0 | 32% | -0.54 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.03R) | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING (-1.10R) |
| SR_FLIP_RETEST | 745 | 2/743/0 | 48% | -0.24 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| MEAN_REVERT | 702 | 12/690/0 | 39% | -0.33 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| VOLUME_SURGE_BREAKOUT | 702 | 0/702/0 | 28% | -0.59 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| SHADOW_CASCADE_REVERSAL | 152 | 0/0/152 | 59% | +0.01 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.06R) | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.06R) |
| RANGE_FADE | 106 | 0/106/0 | 8% | -0.72 | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) |
| BREAKDOWN_SHORT | 58 | 16/42/0 | 38% | -0.47 | — | — |
| MA_CROSS_TREND_SHIFT | 40 | 6/34/0 | 45% | -0.33 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 32 | 4/28/0 | 81% | +0.20 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.41R (n=16, NEGATIVE); `TREND_PULLBACK_EMA @ LONDON/QUIET/COMPRESSED/BTC_FALLING/ALTCOIN` -1.35R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MAJOR` -1.30R (n=28, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 35 | 23% / -0.60R | 35 | 26% / -0.26R | +0.34 | **ATR** |
| TREND_PULLBACK_EMA | 170 | 41% / -0.40R | 170 | 55% / -0.09R | +0.31 | **ATR** |
| SR_FLIP_RETEST | 76 | 42% / -0.35R | 76 | 53% / -0.13R | +0.21 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 102 | 38% / -0.41R | 102 | 47% / -0.25R | +0.15 | **ATR** |
| MOVER_TREND_PULLBACK | 2280 | 45% / -0.18R | 2280 | 51% / -0.06R | +0.12 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 219 | 48% / -0.24R | 219 | 54% / -0.13R | +0.11 | **ATR** |
| FAILED_AUCTION_RECLAIM | 181 | 40% / -0.19R | 181 | 43% / -0.10R | +0.09 | **ATR** |
| MOVER_AVWAP_SCALP | 317 | 53% / -0.04R | 317 | 58% / +0.02R | +0.06 | **ATR** |
| DIVERGENCE_CONTINUATION | 224 | 48% / -0.04R | 224 | 55% / +0.00R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 424 | 49% / -0.07R | 424 | 49% / -0.08R | -0.01 | **FIXED** |
| MEAN_REVERT | 57 | 51% / -0.07R | 57 | 51% / -0.06R | +0.00 | **ATR** |
| MA_CROSS_TREND_SHIFT | 14 | 50% / -0.17R | 14 | 50% / -0.16R | — | **MEASURING** |
| RANGE_FADE | 7 | 14% / -0.21R | 7 | 14% / -0.35R | — | **MEASURING** |
| BREAKDOWN_SHORT | 7 | 43% / -0.42R | 7 | 43% / -0.36R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 3626 | 28% | -0.20R | 257 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 317 | 57% | +0.02R | 108 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 24 | 21% | -0.27R | 21 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 2548 | 34% / -0.24R | +0.57 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 235 | 37% / -0.12R | +0.52 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 387 | 39% / -0.16R | +0.31 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 212 | 33% / -0.22R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 199 | 47% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 96 | 26% / -0.76R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 145 | 32% / -0.14R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 45 | 22% / -0.74R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 20 | 35% / -0.24R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 13 | 31% / -0.47R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 377 | 39% / -0.08R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 53 | 36% / -0.37R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 49 | 45% / -0.08R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 6 | 67% / +0.15R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 4 | 25% / -0.59R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+0.72R (bound 0.3) (streak 325/6) (sustained 325 cycles)
- **ALERT** `range_fade_emission` — 8405 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 325/6) (sustained 325 cycles)
- **ALERT** `tuned_variants` — 246 non-stamps — atr_arm_uncomputable=246 (seen=8171 stamped=967 skipped=6958) (streak 272/6) (sustained 272 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 47 fed / 0 quiet / 0 never delivered of 47 subscribed; 68050338 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 30 arms current, none stalled; covering 2099/2099 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 59 arms current, none stalled; covering 1101/1101 signals (100%) | 0 |
| auto_dispatch | ok | 74 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=74. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 13/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48842.30 | 0 |
| candle_coverage | ok | 75/75 symbols with ≥20 15m candles, 75/75 updated within 45m [fresh=75; 75 Tier-1 futures + 0 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 385 dup bars, 0 undedupable; ws 0 out-of-order, 260 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 40 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +28 / upstream +21 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1607/1627 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 1 promoted today, nothing refused | 0 |
| dark_resolution | violating | 2 of 98 open dark rows are not being advanced (worst: JELLYJELLYUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 29/120) | 29 |
| dark_sar_arms | ok | no open arms; covering 1603/1623 signals (99%) | 0 |
| depth_feed | ok | 47/47 books fresh (stale 0, never 0, thin 0); 15654444 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+0.72R (bound 0.3) (streak 325/6) | 325 |
| emission_controller | ok | last cycle 1031s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=841, MOVER_AVWAP_SCALP=361, MOVER_TREND_PULLBACK=4240, RANGE_FADE=372, TREND_PULLBACK_EMA=186), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=39, profile_reject=18, cvd_aligned=13. Held back in this window: session_quality=87, profile_reject=6, cvd_aligned=4. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 2/6) | 2 |
| firestore_read_budget | ok | 1,309 reads/day of 50,000 [engine 1,309, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 5640 sealed bars over 47 symbols; 1398 incomplete, 5 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +3 / upstream +247 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 119514 frozen value(s) avoided; 632422 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.4h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.33R over n=690 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +18 / upstream +247 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | no pairs held (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2966 rows held, 4650387 evicted (sampled: execution:trigger_not_confirmed 400/1607161, execution:overextended 400/1400669, setup_compat:regime_STRONG_TREND 400/842934) | 0 |
| price_action_lane | ok | 588966 evaluated, 909 emitted; layer1 909 stamped / 0 blind; cooldown=92985, delta_opposed=53569, no_footprint=204951, no_opposing_target=2066, no_sweep=184233, rr_below_floor=50253 | 0 |
| promoted_pair_integrity | ok | no pairs under promotion | 0 |
| range_fade_emission | violating | 8405 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 325/6) | 325 |
| range_fade_path | ok | output +5 / upstream +247 | 0 |
| sar_alignment_crosscheck | ok | 663/20930 disagreed (3.2%) | 0 |
| sar_exit_shadow | ok | output +6 / upstream +247 | 0 |
| sar_hold_arm | ok | 1763 held arms settled, 238 unscored, 56 still walking (47 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 2/49 unfetchable (4%); top cause: located bar does not contain the stamp; symbols: FIGHTUSDT, SAHARAUSDT | 0 |
| sar_live_arms | ok | 57 arms current, none stalled; covering 1101/1101 signals (100%) | 0 |
| sar_refresh_budget | ok | 6 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 1 resolved, 46 still mid-window | 0 |
| scan_cycle | ok | last 28.28s, worst 292.64s over 7345 lifetime cycles; lifetime 137 over 60s, 18 over 120s (plus 1/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 6.95s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 268497 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 7s ago (13.03s to run, worst 147.94s), 922 overrun(s) of 6604 cycles, TTL 900s; slowest engine_state=6.85s, signals=2.81s, tickers=2.13s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=1, gate reads=0, withheld=1) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +4 / upstream +247 | 0 |
| structural_snap | ok | 6000/6000 measured, 33 blind, 0 levels moved (refusals: redetect_cooldown=906) | 0 |
| structural_veto_lane | ok | 1707 stamped; 0 with no readable level book, 105 with clear air ahead, 1242 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +247 / upstream +21 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 246 non-stamps — atr_arm_uncomputable=246 (seen=8171 stamped=967 skipped=6958) (streak 272/6) | 272 |
| unlock_shorts | ok | 14 open, 44 scheduled, calendar 13.8h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2245812`
- `Path funnel` emissions: `56`
- `Regime distribution` emissions: `56`
- `QUIET_SCALP_BLOCK` events: `235`
- `confidence_gate` events: `11508`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **12**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 4394 | 4394 | 4394 | 0 |
| futures_aggtrade | 6 | 4266 | 8927 | 12257 | 0 |
| futures_liq | 4 | 3522 | 5813 | 7041 | 0 |
| futures_mover | 1 | 3368 | 3368 | 3368 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[absent=1, present=346689] state[empty=1, populated=346689] buckets[few=4, many=346644, none=1, some=41] sources[none] quality[none]
- funding_rate: presence[absent=30532, present=316158] state[empty=30532, populated=316158] buckets[few=316158, none=30532] sources[none] quality[none]
- liquidation_clusters: presence[absent=198201, present=148489] state[empty=198201, populated=148489] buckets[few=121204, none=198201, some=27285] sources[none] quality[none]
- oi_snapshot: presence[absent=30532, present=316158] state[empty=30532, populated=316158] buckets[few=229, many=312908, none=30532, some=3021] sources[none] quality[none]
- order_book: presence[absent=103496, present=243194] state[populated=243194, unavailable=103496] buckets[few=243194, none=103496] sources[book_ticker=243194, unavailable=103496] quality[none=103496, top_of_book_only=243194]
- orderblocks: presence[absent=346690] state[empty=346690] buckets[none=346690] sources[measured_dark=346690] quality[none]
- recent_ticks: presence[present=346690] state[populated=346690] buckets[many=346690] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.1056599617004395` sec
- Median create→first breach: `3828.8727905750275` sec
- Median create→terminal: `3829.039925098419` sec
- Median first breach→terminal: `6.699562072753906e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.7999999999999933 | 2.039452752147631 | 0.39226209048361577 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 1.2145897074801906 | 2.9703230900835704 | 0.4089082805621721 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 1.561947709855942 | 1.8059750018515932 | 0.8063597965648701 | 0 | 6 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 1.1273691412931732 | 1.1292896620278476 | 0.8832793733681408 | 1 | 5 |
| MOVER_AVWAP_SCALP | 5 | 5 | 3.6065292793427033 | 2.9793000000000114 | 1.210529077079411 | 4 | 1 |
| MOVER_TREND_PULLBACK | 36 | 36 | 4.151368239128807 | 3.0 | 1.4651634613205826 | 34 | 1 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 1.2476260856416033 | 1.2476262613016762 | 0.9999999073563752 | 0 | 0 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 3.4075723830735045 | 3.4075723830735045 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 4.329801934592348 | 4.329801934592348 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 6 | 3.1238955027513224 | 3.1238955027513224 | 0 | 0 | 0 | 0 | 0 | 6 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 1.6921568627450878 | 1.6975717647058748 | 3 | 0 | 0 | 0 | 0 | 4 |
| MOVER_AVWAP_SCALP | 5 | 3.6064793837788858 | 3.9541870299048423 | 3 | 0 | 0 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 36 | 6.7739246104739745 | 4.503237763921234 | 6 | 3 | 1 | 29 | 6 | 1 |
| QUIET_COMPRESSION_BREAK | 6 | 3.1190653217083346 | 3.1190653217083346 | 0 | 0 | 0 | 0 | 0 | 6 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.0394 | 12642.369077920914 | 12642.36912202835 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.9701 | 5995.862993001938 | 5995.863059997559 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 0.0 | 83.3 | 0.0 | 0.0 | -1.45 | 5614.023006916046 | 5614.023064374924 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 0.0 | 85.7 | 0.0 | 0.0 | -1.6211 | 3818.9622271060944 | 3818.9622530937195 |
| MOVER_AVWAP_SCALP | 5 | 5 | 20.0 | 40.0 | 20.0 | 0.0 | -0.179 | 3838.7833540439606 | 3839.117597103119 |
| MOVER_TREND_PULLBACK | 36 | 36 | 38.9 | 33.3 | 38.9 | 0.0 | 1.0782 | 3178.2065485715866 | 3178.565262079239 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 16.7 | 66.7 | 16.7 | 0.0 | -0.0437 | 38453.76096999645 | 38453.9607104063 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 524 | 5 | 179 | 0.0 | 0.0 | None | None | 345 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1788 | 29 | 1415 | 0.0 | 0.0 | None | None | 373 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `190`
- Gating Δ: `8502`
- No-generation Δ: `509881`
- Fast failures Δ: `0`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -6.2589, "current_avg_pnl": -1.45, "current_win_rate": 0.0, "previous_avg_pnl": 4.8089, "previous_win_rate": 50.0, "win_rate_delta": -50.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -1.6211, "current_avg_pnl": -1.6211, "current_win_rate": 0.0, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.0807, "current_avg_pnl": -0.179, "current_win_rate": 20.0, "previous_avg_pnl": -0.2597, "previous_win_rate": 20.0, "win_rate_delta": 0.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.3928, "current_avg_pnl": 1.0782, "current_win_rate": 38.9, "previous_avg_pnl": 0.6854, "previous_win_rate": 41.4, "win_rate_delta": -2.5}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.2557, "current_avg_pnl": -0.0437, "current_win_rate": 16.7, "previous_avg_pnl": -0.2994, "previous_win_rate": 10.0, "win_rate_delta": 6.7}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -1, "geometry_changed_delta": 0, "geometry_preserved_delta": 252, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 4, "geometry_changed_delta": 0, "geometry_preserved_delta": 172, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -708.17, "median_terminal_delta_sec": -709.03, "sl_rate_delta": 0.0, "win_rate_delta": -100.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **MEAN_REVERT**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
