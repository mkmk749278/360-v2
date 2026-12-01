# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP
- Top promising signals/paths: MOVER_TREND_PULLBACK
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `1` sec (warning=False)
- Latest performance record age: `2240` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 157 | 157 | 147 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 8392 | 8392 | 7405 | 19 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 81414 | 81382 | 59 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 79078 | 79078 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 78775 | 76841 | 2225 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 79110 | 78119 | 1060 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 79367 | 79188 | 205 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 69068 | 69087 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 79181 | 79213 | 1 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 79217 | 76349 | 3750 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 85487 | 91582 | 702 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 81445 | 73429 | 12006 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 78731 | 78731 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 79082 | 79091 | 14 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 78762 | 78688 | 83 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 80105 | 78332 | 2320 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 78100 | 78587 | 145 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 68133 | 65228 | 3181 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 68419 | 67944 | 551 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 81376 | 81364 | 45 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 69091 | 69087 | 27 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3024 | 3024 | 2133 | 14 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 763 | 763 | 310 | 8 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 7 | 7 | 7 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 15105 | 15105 | 14605 | 35 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 5 | 5 | 3 | 1 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 8108 | 8108 | 6643 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1601 | 1601 | 538 | 56 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 28237 | 28237 | 15127 | 326 | active-healthy (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 54 | 54 | 54 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 398 | 398 | 231 | 20 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 5732 | 5732 | 5089 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 528 | 528 | 371 | 5 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 2029 | 2029 | 1661 | 30 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 191 | 191 | 45 | 3 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 874 | 874 | 8 | 0 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=81382): breakout_not_found=42811, basic_filters_failed=26660, move_not_fresh=7971, breakout_stale=2809, retest_proximity_failed=928, volume_spike_missing=169, move_exhausted=29, missing_fvg_or_orderblock=5
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=79078): cls_disabled_merged_into_lsr=79078
- **EVAL::DIVERGENCE_CONTINUATION** (total=76841): cvd_divergence_failed=32588, basic_filters_failed=23529, h1_trend_not_aligned=14998, ema_alignment_reject=4855, retest_proximity_failed=639, missing_fvg_or_orderblock=232
- **EVAL::FAILED_AUCTION_RECLAIM** (total=78119): auction_not_detected=45856, basic_filters_failed=22834, reclaim_hold_failed=3495, regime_blocked=3315, tail_too_small=2612, rsi_reject=7
- **EVAL::FUNDING_EXTREME** (total=79188): funding_not_extreme=49911, basic_filters_failed=22275, missing_funding_rate=4296, ema_alignment_reject=1591, rsi_reject=717, momentum_reject=197, cvd_divergence_failed=164, missing_fvg_or_orderblock=37
- **EVAL::LIQUIDATION_REVERSAL** (total=69087): cascade_threshold_not_met=44523, basic_filters_failed=23682, cvd_divergence_failed=458, rsi_reject=402, missing_fvg_or_orderblock=22
- **EVAL::MA_CROSS_TREND_SHIFT** (total=79213): no_ma_cross=54202, basic_filters_failed=23546, ma_cross_htf_misaligned=1097, ma_cross_cooldown=368
- **EVAL::MEAN_REVERT** (total=76349): no_extension=62815, basic_filters_failed=13534
- **EVAL::MOVER_AVWAP_SCALP** (total=91582): no_avwap_tag=36004, basic_filters_failed=26835, no_mover_leg=18000, avwap_slope_against=6859, avwap_reclaim_no_volume=2124, no_avwap_reclaim=1739, anchor_too_recent=21
- **EVAL::MOVER_TREND_PULLBACK** (total=73429): mover_run_too_small=28128, basic_filters_failed=26744, no_reclaim=16083, no_pullback_tag=2474
- **EVAL::OPENING_RANGE_BREAKOUT** (total=78731): feature_disabled=78731
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=79091): regime_blocked=44284, breakout_not_found=23460, basic_filters_failed=7613, adx_reject=3662, ema_alignment_reject=72
- **EVAL::QUIET_COMPRESSION_BREAK** (total=78688): regime_blocked=38000, compression_not_detected=22484, basic_filters_failed=15206, breakout_not_detected=2799, volume_confirmation_failed=194, rsi_reject=5
- **EVAL::RANGE_FADE** (total=78332): no_range_edge=64793, basic_filters_failed=13539
- **EVAL::SR_FLIP_RETEST** (total=78587): flip_close_not_confirmed=45391, basic_filters_failed=22810, regime_blocked=3303, long_break_volume_thin=2428, retest_out_of_zone=1947, h1_break_not_confirmed=1532, reclaim_hold_failed=777, long_acceptance_not_held=185, wick_quality_failed=90, ema_alignment_reject=72, missing_fvg_or_orderblock=26, whipsaw_flip=26
- **EVAL::STANDARD** (total=65228): momentum_reject=21661, adx_reject=17554, basic_filters_failed=10170, sweeps_not_detected=5484, ema_alignment_reject=5217, macd_reject=4290, htf_poi_unanchored=735, invalid_sl_geometry=93, rsi_reject=23, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=67944): h1_trend_not_aligned=18214, basic_filters_failed=14860, ema_alignment_reject=11599, h1_pullback_not_confirmed=7858, ema_not_tested_prev=5405, no_ema_reclaim_close=4561, body_conviction_fail=1824, rsi_reject=1696, prev_already_above_emas=555, no_prev_high_break=381, prev_already_below_emas=341, no_prev_low_break=326, momentum_flat=157, ema21_not_tagged=122, missing_fvg_or_orderblock=32, momentum_reject=13
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=81364): breakout_not_found=39816, basic_filters_failed=26657, move_not_fresh=9748, breakout_stale=3529, retest_proximity_failed=1346, volume_spike_missing=241, missing_fvg_or_orderblock=13, move_exhausted=13, ema_alignment_reject=1
- **EVAL::WHALE_MOMENTUM** (total=69087): momentum_reject=47075, recent_ticks_insufficient=13638, basic_filters_failed=8374

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=37): execution:overextended=37
- **DIVERGENCE_CONTINUATION** (total=137): setup_compat:regime_VOLATILE_UNSUITABLE=122, setup_compat:regime_BREAKOUT_EXPANSION=15
- **FAILED_AUCTION_RECLAIM** (total=848): setup_compat:regime_STRONG_TREND=548, execution:overextended=261, setup_compat:regime_VOLATILE_UNSUITABLE=39
- **FUNDING_EXTREME_SIGNAL** (total=522): execution:trigger_not_confirmed=522
- **LIQUIDATION_REVERSAL** (total=7): execution:trigger_not_confirmed=7
- **LIQUIDITY_SWEEP_REVERSAL** (total=5130): execution:overextended=1915, setup_compat:regime_STRONG_TREND=1795, execution:trigger_not_confirmed=1420
- **MA_CROSS_TREND_SHIFT** (total=6): setup_compat:regime_DIRTY_RANGE=2, execution:overextended=2, setup_compat:regime_CLEAN_RANGE=1, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=6307): setup_compat:regime_STRONG_TREND=3225, setup_compat:regime_WEAK_TREND=1985, execution:overextended=1080, entry_quality=17
- **MOVER_AVWAP_SCALP** (total=1166): execution:overextended=710, entry_quality=246, execution:trigger_not_confirmed=210
- **MOVER_TREND_PULLBACK** (total=13863): execution:trigger_not_confirmed=7597, execution:overextended=4363, entry_quality=1903
- **QUIET_COMPRESSION_BREAK** (total=9): execution:trigger_not_confirmed=9
- **RANGE_FADE** (total=4363): setup_compat:regime_STRONG_TREND=1925, setup_compat:regime_WEAK_TREND=1422, setup_compat:regime_VOLATILE_UNSUITABLE=711, execution:overextended=217, context_edge=84, setup_compat:regime_BREAKOUT_EXPANSION=4
- **TREND_PULLBACK_EMA** (total=1469): setup_compat:regime_CLEAN_RANGE=887, setup_compat:regime_DIRTY_RANGE=358, entry_quality=148, setup_compat:regime_VOLATILE_UNSUITABLE=76
- **VOLUME_SURGE_BREAKOUT** (total=2): execution:overextended=2
- **WHALE_MOMENTUM** (total=726): execution:trigger_not_confirmed=716, context_floor=10

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 161591 | 37.5% |
| TRENDING_UP | 110692 | 25.7% |
| TRENDING_DOWN | 67860 | 15.7% |
| QUIET | 66266 | 15.4% |
| VOLATILE | 24799 | 5.8% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **231**
- Average confidence gap to threshold: **10.76** (samples=231) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: AAVEUSDT=63, PUMPUSDT=32, INJUSDT=27, ADAUSDT=19, UNIUSDT=10, LINKUSDT=9, BCHUSDT=9, PENGUUSDT=6, AVAXUSDT=6, XLMUSDT=5

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 10 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 225 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 13 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 82 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 217 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 24 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 71 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 56 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 11 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 94 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 9 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 152 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 1 |
| MEAN_REVERT | filtered | min_confidence | 25 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 1 |
| MEAN_REVERT | kept | min_confidence_pass | 1 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 226 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 5 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 420 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1850 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 132 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 4340 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 53 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 37 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 42 |
| SR_FLIP_RETEST | filtered | min_confidence | 35 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 7 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 65 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 18 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 104 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 84 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 19 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 3 |
| WHALE_MOMENTUM | filtered | min_confidence | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 10 | 80.05 | 65.00 | -15.05 | 17.60 | 14.92 | 20.00 | 4.45 | 1.50 |
| DIVERGENCE_CONTINUATION | filtered | 238 | 53.34 | 63.76 | 10.42 | 20.90 | 19.82 | 18.12 | 1.01 | 14.92 |
| DIVERGENCE_CONTINUATION | kept | 82 | 68.20 | 65.00 | -3.20 | 20.73 | 19.57 | 17.65 | 3.68 | 3.20 |
| FAILED_AUCTION_RECLAIM | filtered | 241 | 51.76 | 63.54 | 11.78 | 20.78 | 19.28 | 20.00 | 2.73 | 10.17 |
| FAILED_AUCTION_RECLAIM | kept | 71 | 68.94 | 65.00 | -3.94 | 20.76 | 19.60 | 20.00 | 4.42 | 3.51 |
| FUNDING_EXTREME_SIGNAL | filtered | 56 | 47.16 | 63.50 | 16.34 | 19.62 | 14.64 | 17.68 | 3.05 | 8.35 |
| FUNDING_EXTREME_SIGNAL | kept | 11 | 72.31 | 65.00 | -7.31 | 19.93 | 18.07 | 17.00 | 1.82 | 0.45 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 103 | 53.06 | 64.83 | 11.77 | 20.36 | 18.15 | 18.19 | 1.38 | 15.69 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 152 | 69.75 | 65.00 | -4.75 | 22.27 | 19.28 | 17.44 | 2.74 | 0.61 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 76.00 | 65.00 | -11.00 | 20.90 | 16.00 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 26 | 52.69 | 61.62 | 8.93 | 19.73 | 14.24 | 15.72 | 0.00 | 15.05 |
| MEAN_REVERT | kept | 1 | 66.70 | 65.00 | -1.70 | 21.90 | 19.00 | 14.00 | 0.00 | -3.00 |
| MOVER_AVWAP_SCALP | filtered | 231 | 50.68 | 64.62 | 13.94 | 21.23 | 15.35 | 15.80 | 3.91 | 17.68 |
| MOVER_AVWAP_SCALP | kept | 420 | 78.42 | 65.00 | -13.42 | 20.71 | 16.00 | 15.80 | 4.67 | 5.51 |
| MOVER_TREND_PULLBACK | filtered | 1982 | 56.30 | 64.34 | 8.04 | 20.49 | 18.66 | 15.80 | 4.08 | 17.75 |
| MOVER_TREND_PULLBACK | kept | 4340 | 76.82 | 65.00 | -11.82 | 20.49 | 18.75 | 15.80 | 4.36 | 2.06 |
| QUIET_COMPRESSION_BREAK | filtered | 90 | 50.15 | 64.51 | 14.36 | 21.21 | 18.78 | 20.00 | 0.00 | 13.71 |
| QUIET_COMPRESSION_BREAK | kept | 42 | 72.14 | 65.00 | -7.14 | 21.79 | 19.56 | 20.00 | 0.00 | 4.21 |
| SR_FLIP_RETEST | filtered | 42 | 57.42 | 65.00 | 7.58 | 20.45 | 20.00 | 15.24 | 1.18 | 13.01 |
| SR_FLIP_RETEST | kept | 65 | 70.93 | 65.00 | -5.93 | 19.79 | 20.00 | 15.97 | 2.28 | 2.65 |
| TREND_PULLBACK_EMA | filtered | 18 | 47.70 | 65.00 | 17.30 | 20.96 | 18.48 | 17.41 | 4.50 | 14.28 |
| TREND_PULLBACK_EMA | kept | 104 | 79.40 | 65.00 | -14.40 | 20.50 | 19.70 | 17.75 | 5.17 | 2.49 |
| VOLUME_SURGE_BREAKOUT | filtered | 84 | 46.41 | 63.95 | 17.54 | 20.40 | 18.11 | 20.00 | 3.88 | 16.29 |
| VOLUME_SURGE_BREAKOUT | kept | 19 | 80.43 | 65.00 | -15.43 | 21.10 | 18.64 | 20.00 | 4.74 | 2.39 |
| WHALE_MOMENTUM | filtered | 4 | 57.05 | 64.00 | 6.95 | 23.62 | 15.35 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 10 | 80.05 | 17.00 | 17.60 | 12.90 | 14.00 | 5.60 | 10.00 | 4.45 |
| DIVERGENCE_CONTINUATION | filtered | 238 | 53.34 | 22.61 | 14.85 | 3.97 | 12.25 | 4.84 | 8.73 | 1.01 |
| DIVERGENCE_CONTINUATION | kept | 82 | 68.20 | 23.05 | 10.68 | 6.95 | 13.43 | 6.28 | 8.28 | 3.68 |
| FAILED_AUCTION_RECLAIM | filtered | 241 | 51.76 | 23.03 | 16.62 | 4.77 | 12.93 | 5.60 | 4.79 | 2.73 |
| FAILED_AUCTION_RECLAIM | kept | 71 | 68.94 | 24.77 | 15.63 | 4.86 | 11.65 | 8.05 | 3.15 | 4.42 |
| FUNDING_EXTREME_SIGNAL | filtered | 56 | 47.16 | 21.86 | 10.32 | 5.79 | 11.91 | 9.07 | 6.64 | 3.05 |
| FUNDING_EXTREME_SIGNAL | kept | 11 | 72.31 | 22.09 | 16.36 | 3.82 | 13.73 | 6.59 | 8.35 | 1.82 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 103 | 53.06 | 23.19 | 14.54 | 4.46 | 13.50 | 5.46 | 6.21 | 1.38 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 152 | 69.75 | 24.28 | 14.11 | 4.48 | 12.03 | 7.60 | 5.18 | 2.74 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 76.00 | 25.00 | 16.00 | 3.00 | 17.00 | 5.00 | 10.00 | 0.00 |
| MEAN_REVERT | filtered | 26 | 52.69 | 17.62 | 15.08 | 13.62 | 12.85 | 5.00 | 5.90 | 0.00 |
| MEAN_REVERT | kept | 1 | 66.70 | 17.00 | 18.00 | 6.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 231 | 50.68 | 19.65 | 18.00 | 11.65 | 13.27 | 5.88 | 5.07 | 3.91 |
| MOVER_AVWAP_SCALP | kept | 420 | 78.42 | 19.82 | 18.01 | 12.69 | 13.60 | 6.60 | 8.67 | 4.67 |
| MOVER_TREND_PULLBACK | filtered | 1982 | 56.30 | 18.76 | 18.06 | 7.79 | 12.43 | 5.88 | 8.57 | 4.08 |
| MOVER_TREND_PULLBACK | kept | 4340 | 76.82 | 19.67 | 18.03 | 7.93 | 13.06 | 6.72 | 9.30 | 4.36 |
| QUIET_COMPRESSION_BREAK | filtered | 90 | 50.15 | 20.64 | 15.64 | 10.73 | 14.47 | 5.91 | 4.14 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 42 | 72.14 | 19.86 | 17.14 | 11.64 | 14.14 | 5.60 | 8.98 | 0.00 |
| SR_FLIP_RETEST | filtered | 42 | 57.42 | 17.95 | 16.33 | 5.79 | 14.86 | 5.65 | 8.67 | 1.18 |
| SR_FLIP_RETEST | kept | 65 | 70.93 | 22.91 | 17.85 | 3.05 | 13.43 | 5.72 | 8.35 | 2.28 |
| TREND_PULLBACK_EMA | filtered | 18 | 47.70 | 12.83 | 18.00 | 7.50 | 15.33 | 6.39 | 8.26 | 4.50 |
| TREND_PULLBACK_EMA | kept | 104 | 79.40 | 20.62 | 18.00 | 7.77 | 14.41 | 7.59 | 9.28 | 5.17 |
| VOLUME_SURGE_BREAKOUT | filtered | 84 | 46.41 | 17.95 | 16.95 | 12.46 | 12.61 | 5.00 | 4.71 | 3.88 |
| VOLUME_SURGE_BREAKOUT | kept | 19 | 80.43 | 18.68 | 17.89 | 14.21 | 13.53 | 4.61 | 9.16 | 4.74 |
| WHALE_MOMENTUM | filtered | 4 | 57.05 | 23.00 | 8.00 | 12.75 | 12.50 | 9.62 | 1.18 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 10 | 80.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 238 | 53.34 | 0.00 | 0.00 | 1.16 | 0.00 | 0.27 | 0.00 | 0.00 | 0.00 | **1.43** |
| DIVERGENCE_CONTINUATION | kept | 82 | 68.20 | 0.00 | 0.00 | 0.18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.18** |
| FAILED_AUCTION_RECLAIM | filtered | 241 | 51.76 | 0.00 | 0.00 | 0.74 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 | **0.79** |
| FAILED_AUCTION_RECLAIM | kept | 71 | 68.94 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 56 | 47.16 | 0.00 | 0.00 | 2.36 | 0.00 | 0.43 | 0.00 | 0.00 | 0.00 | **2.79** |
| FUNDING_EXTREME_SIGNAL | kept | 11 | 72.31 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 103 | 53.06 | 0.00 | 0.00 | 2.47 | 0.00 | 1.05 | 0.00 | 0.00 | 0.00 | **3.52** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 152 | 69.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 1 | 76.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 26 | 52.69 | 0.00 | 0.00 | 1.23 | 0.00 | 11.77 | 0.00 | 0.00 | 0.00 | **13.00** |
| MEAN_REVERT | kept | 1 | 66.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 231 | 50.68 | 0.00 | 0.00 | 0.38 | 0.00 | 2.69 | 0.00 | 0.00 | 2.18 | **5.25** |
| MOVER_AVWAP_SCALP | kept | 420 | 78.42 | 0.00 | 0.00 | 0.30 | 0.00 | 2.97 | 0.00 | 0.00 | 0.07 | **3.34** |
| MOVER_TREND_PULLBACK | filtered | 1982 | 56.30 | 0.50 | 0.00 | 1.87 | 0.00 | 0.93 | 0.00 | 0.00 | 0.00 | **3.30** |
| MOVER_TREND_PULLBACK | kept | 4340 | 76.82 | 0.01 | 0.00 | 0.30 | 0.00 | 0.15 | 0.01 | 0.00 | 0.00 | **0.47** |
| QUIET_COMPRESSION_BREAK | filtered | 90 | 50.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.05 | 0.00 | 0.00 | 5.73 | **5.78** |
| QUIET_COMPRESSION_BREAK | kept | 42 | 72.14 | 0.00 | 0.00 | 0.00 | 0.00 | 0.92 | 0.00 | 0.00 | 0.26 | **1.18** |
| SR_FLIP_RETEST | filtered | 42 | 57.42 | 0.00 | 0.00 | 0.00 | 0.00 | 3.60 | 0.00 | 0.00 | 0.71 | **4.31** |
| SR_FLIP_RETEST | kept | 65 | 70.93 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 18 | 47.70 | 0.00 | 0.00 | 0.00 | 0.00 | 5.33 | 0.00 | 0.00 | 0.00 | **5.33** |
| TREND_PULLBACK_EMA | kept | 104 | 79.40 | 0.00 | 0.00 | 0.52 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.52** |
| VOLUME_SURGE_BREAKOUT | filtered | 84 | 46.41 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.81 | **2.81** |
| VOLUME_SURGE_BREAKOUT | kept | 19 | 80.43 | 0.00 | 0.00 | 0.42 | 0.00 | 0.38 | 0.00 | 0.00 | 0.00 | **0.80** |
| WHALE_MOMENTUM | filtered | 4 | 57.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **214416 held of 1101509 seen** across 21 strategies; 4848 cells past the sample floor; **2668 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 50265 | 564/49701/0 | 43% | -0.19 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/MAJOR (+1.17R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 27695 | 199/27496/0 | 44% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 17575 | 290/17285/0 | 47% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.60R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 16695 | 266/16429/0 | 39% | -0.26 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.69R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 15768 | 85/15683/0 | 40% | -0.29 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 13793 | 199/13594/0 | 39% | -0.41 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10366 | 543/9823/0 | 46% | -0.10 | ASIA/DISTRIBUTION/NORMAL/BTC_FALLING/ALTCOIN (+1.71R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8703 | 0/0/8703 | 41% | -0.13 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.53R) | OVERLAP/MARKDOWN/EXPANDED/BTC_FALLING (-0.94R) |
| SR_FLIP_RETEST | 8369 | 39/8330/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.68R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8291 | 0/0/8291 | 35% | -0.15 | ASIA/MARKDOWN/NORMAL/BTC_FALLING (+0.73R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 7977 | 0/0/7977 | 35% | -0.39 | ASIA/MARKDOWN/CASCADE/BTC_FALLING (+0.04R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6473 | 85/6388/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5330 | 6/5324/0 | 33% | -0.40 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 4972 | 0/4972/0 | 36% | -0.22 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4512 | 4/4508/0 | 47% | -0.28 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3671 | 6/3665/0 | 49% | +0.19 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 1930 | 0/0/1930 | 51% | -0.10 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (+0.18R) | LONDON/MARKDOWN/CASCADE/BTC_FALLING (-0.79R) |
| BREAKDOWN_SHORT | 939 | 96/843/0 | 34% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 298 | 46/252/0 | 46% | -0.14 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 198 | 14/184/0 | 66% | +0.34 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 555 | 29% / -0.52R | 555 | 52% / -0.09R | +0.43 | **ATR** |
| TREND_PULLBACK_EMA | 1667 | 39% / -0.36R | 1667 | 51% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2246 | 44% / -0.36R | 2246 | 56% / -0.12R | +0.24 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 35 | 74% / +0.26R | 35 | 74% / +0.08R | -0.18 | **FIXED** |
| SR_FLIP_RETEST | 961 | 48% / -0.26R | 961 | 53% / -0.12R | +0.13 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 287 | 38% / -0.15R | 287 | 49% / -0.02R | +0.12 | **ATR** |
| MA_CROSS_TREND_SHIFT | 96 | 49% / -0.11R | 96 | 53% / +0.01R | +0.11 | **ATR** |
| MOVER_TREND_PULLBACK | 9631 | 47% / -0.15R | 9631 | 53% / -0.04R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3222 | 47% / -0.13R | 3222 | 53% / -0.03R | +0.10 | **ATR** |
| WHALE_MOMENTUM | 494 | 47% / -0.29R | 494 | 49% / -0.19R | +0.10 | **ATR** |
| FAILED_AUCTION_RECLAIM | 1919 | 42% / -0.21R | 1919 | 44% / -0.13R | +0.08 | **ATR** |
| BREAKDOWN_SHORT | 73 | 41% / -0.16R | 73 | 45% / -0.09R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2399 | 47% / -0.13R | 2399 | 52% / -0.06R | +0.07 | **ATR** |
| RANGE_FADE | 209 | 43% / +0.04R | 209 | 50% / +0.09R | +0.05 | **ATR** |
| MEAN_REVERT | 589 | 45% / -0.18R | 589 | 44% / -0.19R | -0.00 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 1871 | 48% / -0.08R | 1871 | 48% / -0.08R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12748 | 27% | -0.21R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3222 | 51% | -0.02R | 249 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 180 | 48% | -0.03R | 83 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2113 | 33% / -0.15R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2580 | 39% / -0.16R | +0.85 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3857 | 36% / -0.16R | +0.69 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11767 | 37% / -0.12R | +0.41 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2759 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 179 | 34% / -0.39R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1819 | 37% / -0.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1617 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 425 | 34% / -0.15R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 677 | 31% / -0.30R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 483 | 48% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 124 | 44% / +0.17R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 148 | 45% / +0.02R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 816 | 36% / -0.25R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 145 | 32% / +0.06R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 55 | 55% / +0.39R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.49R (bound 0.3) (streak 50/6) (sustained 50 cycles)
- **ALERT** `range_fade_emission` — 1190 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3665, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 49/6) (sustained 49 cycles)
- **ALERT** `tuned_variants` — 63 non-stamps — atr_arm_uncomputable=63 (seen=1824 stamped=223 skipped=1538) (streak 50/6) (sustained 50 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 10952576 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 31 arms current, none stalled; covering 2040/2040 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 52m ago | 0 |
| atr_trail_live_arms | ok | 60 arms current, none stalled; covering 1044/1044 signals (100%) | 0 |
| auto_dispatch | ok | 12 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=12. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 275/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 60680.00 | 0 |
| candle_coverage | ok | 90/90 symbols with ≥20 15m candles, 90/90 updated within 45m [fresh=90; 74 Tier-1 futures + 16 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 585 dup bars, 0 undedupable; ws 0 out-of-order, 159 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 66 cohorts, 23 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +32 / upstream +26 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1114/1133 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 2 promoted today, nothing refused | 0 |
| dark_resolution | ok | 76 open rows, all advancing | 0 |
| dark_sar_arms | ok | no open arms; covering 1110/1129 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 1794622 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 74 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.49R (bound 0.3) (streak 50/6) | 50 |
| emission_controller | ok | last cycle 403s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=717, MOVER_AVWAP_SCALP=431, MOVER_TREND_PULLBACK=4353, RANGE_FADE=364, TREND_PULLBACK_EMA=135), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=70. Held back in this window: cvd_aligned=39, mover_stack_15m=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,315 reads/day of 50,000 [engine 1,315, signing 0]; top site runtime_tunables.doc at 290/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 40 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +13 / upstream +538 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 4226 frozen value(s) avoided; 48081 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6388 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +4 / upstream +538 | 0 |
| mover_admission_metadata | ok | 958 symbols known, 249 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 16 held, 16 with scan counts, 16 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 5 locked / 5 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2239 rows held, 4071557 evicted (sampled: execution:trigger_not_confirmed 280/1411390, execution:overextended 280/1233267, setup_compat:regime_STRONG_TREND 280/726187) | 0 |
| price_action_lane | ok | 126040 evaluated, 156 emitted; layer1 156 stamped / 0 blind; cooldown=15500, delta_opposed=12076, no_footprint=58211, no_sweep=28451, rr_below_floor=11646 | 0 |
| promoted_pair_integrity | ok | 16/16 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 1190 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3665, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 49/6) | 49 |
| range_fade_path | ok | output +26 / upstream +538 | 0 |
| sar_alignment_crosscheck | ok | 179/5042 disagreed (3.6%) | 0 |
| sar_exit_shadow | ok | output +8 / upstream +538 | 0 |
| sar_hold_arm | ok | 1820 held arms settled, 180 unscored, 60 still walking (54 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 4/61 unfetchable (7%); top cause: located bar does not contain the stamp; symbols: EULUSDT, IDOLUSDT, MARSCOINUSDT, USELESSUSDT | 0 |
| sar_live_arms | ok | 60 arms current, none stalled; covering 1041/1041 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 461 records await one (57 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 89.61s, worst 147.19s over 1465 lifetime cycles; lifetime 63 over 60s, 7 over 120s (plus 2/0 during boot warm-up, not counted); recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 3.25s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 52674 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 3m ago | 0 |
| snapshot_writer | ok | last cycle 95s ago (1.08s to run, worst 138.3s), 220 overrun(s) of 1173 cycles, TTL 900s; slowest tickers=17.67s, trail_governor=10.56s, pair_context=10.06s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +76 / upstream +538 | 0 |
| structural_snap | ok | 6000/6000 measured, 52 blind, 0 levels moved (refusals: redetect_cooldown=415) | 0 |
| structural_veto_lane | ok | 588 stamped; 0 with no readable level book, 6 with clear air ahead, 459 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +538 / upstream +26 | 0 |
| tuned_variants | violating | 63 non-stamps — atr_arm_uncomputable=63 (seen=1824 stamped=223 skipped=1538) (streak 50/6) | 50 |
| unlock_shorts | ok | 15 open, 49 scheduled, calendar 14.4h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2137255`
- `Path funnel` emissions: `52`
- `Regime distribution` emissions: `52`
- `QUIET_SCALP_BLOCK` events: `231`
- `confidence_gate` events: `8433`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **9**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_aggtrade | 5 | 4826 | 11802 | 18496 | 0 |
| futures_liq | 1 | 3115 | 3115 | 3115 | 0 |
| futures_mover | 3 | 6989 | 6989 | 28244 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=303866] state[populated=303866] buckets[many=303866] sources[none] quality[none]
- funding_rate: presence[absent=37787, present=266079] state[empty=37787, populated=266079] buckets[few=266079, none=37787] sources[none] quality[none]
- liquidation_clusters: presence[absent=177880, present=125986] state[empty=177880, populated=125986] buckets[few=102009, none=177880, some=23977] sources[none] quality[none]
- oi_snapshot: presence[absent=37225, present=266641] state[empty=37225, populated=266641] buckets[few=315, many=264650, none=37225, some=1676] sources[none] quality[none]
- order_book: presence[absent=102716, present=201150] state[populated=201150, unavailable=102716] buckets[few=201150, none=102716] sources[book_ticker=201150, unavailable=102716] quality[none=102716, top_of_book_only=201150]
- orderblocks: presence[absent=303866] state[empty=303866] buckets[none=303866] sources[measured_dark=303866] quality[none]
- recent_ticks: presence[present=303866] state[populated=303866] buckets[many=303866] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.7262065410614014` sec
- Median create→first breach: `3982.5142409801483` sec
- Median create→terminal: `3984.5265649557114` sec
- Median first breach→terminal: `7.545948028564453e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 2.8853354923590766 | 3.0 | 0.9617784974530256 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 11 | 11 | 1.110538809776228 | 1.243979773346731 | 0.9015150735741525 | 0 | 10 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 2.341454985311895 | 3.0 | 0.780484995103965 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 0.8470954674453919 | 1.0115157156829475 | 0.8394030913622024 | 0 | 4 |
| MOVER_AVWAP_SCALP | 7 | 7 | 2.0198201201339248 | 2.033597366720507 | 1.0537921378528572 | 4 | 3 |
| MOVER_TREND_PULLBACK | 34 | 34 | 4.474896804579596 | 3.0 | 1.5436175614955978 | 28 | 6 |
| QUIET_COMPRESSION_BREAK | 12 | 12 | 0.9649852586738144 | 1.1464254381130448 | 0.891192919785281 | 0 | 8 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 3.881186114765716 | 4.328003238538615 | 1 | 0 | 0 | 0 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 11 | 1.9421353435564608 | 1.6658082146643352 | 2 | 1 | 1 | 4 | 0 | 5 |
| FUNDING_EXTREME_SIGNAL | 1 | 4.487687921202686 | 3.51218247796785 | 0 | 0 | 0 | 1 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 1.5254181036578895 | 1.2721105004689974 | 0 | 0 | 0 | 3 | 0 | 1 |
| MOVER_AVWAP_SCALP | 7 | 2.0198212290502817 | 2.6766227094401316 | 6 | 3 | 3 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 34 | 5.967184783530758 | 3.9992323107331043 | 6 | 5 | 3 | 28 | 6 | 0 |
| QUIET_COMPRESSION_BREAK | 12 | 3.0212746286250374 | 1.812970397917776 | 0 | 0 | 0 | 8 | 0 | 4 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 26426.362174987793 | 26426.362242937088 |
| FAILED_AUCTION_RECLAIM | 11 | 11 | 0.0 | 54.5 | 0.0 | 0.0 | -0.5931 | 7741.606981039047 | 7741.6070058345795 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.3415 | 7974.591323852539 | 7974.591382026672 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 25.0 | 75.0 | 25.0 | 0.0 | -0.4717 | 7036.753352046013 | 7036.753409028053 |
| MOVER_AVWAP_SCALP | 7 | 7 | 42.9 | 28.6 | 42.9 | 0.0 | 0.3221 | 7553.398452997208 | 7553.39847111702 |
| MOVER_TREND_PULLBACK | 34 | 34 | 47.1 | 29.4 | 47.1 | 0.0 | 1.0207 | 3190.2753599882126 | 3190.2754024267197 |
| QUIET_COMPRESSION_BREAK | 12 | 12 | 16.7 | 58.3 | 16.7 | 0.0 | -0.262 | 11779.215727448463 | 11779.215961933136 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 528 | 5 | 371 | 0.0 | 0.0 | None | None | 157 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 2029 | 30 | 1661 | 0.0 | 0.0 | None | None | 368 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `49`
- Gating Δ: `25680`
- No-generation Δ: `668483`
- Fast failures Δ: `-3`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 0.0762, "current_avg_pnl": 0.0, "current_win_rate": 0.0, "previous_avg_pnl": -0.0762, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -0.0715, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": 0.0715, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -1.4592, "current_avg_pnl": -0.5931, "current_win_rate": 0.0, "previous_avg_pnl": 0.8661, "previous_win_rate": 28.6, "win_rate_delta": -28.6}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.3636, "current_avg_pnl": -0.4717, "current_win_rate": 25.0, "previous_avg_pnl": -0.1081, "previous_win_rate": 20.0, "win_rate_delta": 5.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 2.5603, "current_avg_pnl": 0.3221, "current_win_rate": 42.9, "previous_avg_pnl": -2.2382, "previous_win_rate": 0.0, "win_rate_delta": 42.9}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.5309, "current_avg_pnl": 1.0207, "current_win_rate": 47.1, "previous_avg_pnl": 1.5516, "previous_win_rate": 35.0, "win_rate_delta": 12.1}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.3641, "current_avg_pnl": -0.262, "current_win_rate": 16.7, "previous_avg_pnl": 0.1021, "previous_win_rate": 16.7, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -2, "geometry_changed_delta": 0, "geometry_preserved_delta": -62, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -7487.52, "median_terminal_delta_sec": -7487.52, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 10, "geometry_changed_delta": 0, "geometry_preserved_delta": 141, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **MOVER_TREND_PULLBACK**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
