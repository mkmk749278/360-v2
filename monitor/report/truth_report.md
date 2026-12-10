# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `6` sec (warning=False)
- Latest performance record age: `1187` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 1 | 1 | 0 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 529 | 529 | 426 | 4 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 7973 | 7976 | 0 | 0 | 0 | 0 | non-generating (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 8133 | 8133 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 8099 | 7905 | 228 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 8136 | 7938 | 219 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 8093 | 8062 | 35 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 7109 | 7114 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 8158 | 8162 | 0 | 0 | 0 | 0 | non-generating (no_ma_cross) |
| EVAL::MEAN_REVERT | 8163 | 7952 | 276 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 8427 | 8863 | 130 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 7976 | 7331 | 1091 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 8034 | 8034 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 8134 | 8135 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 8097 | 8099 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::RANGE_FADE | 8228 | 8129 | 135 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 8038 | 8079 | 11 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 7044 | 6723 | 375 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 7101 | 7052 | 55 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 7967 | 7965 | 8 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 7115 | 7086 | 35 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 520 | 520 | 462 | 2 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 102 | 102 | 43 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 1634 | 1634 | 1548 | 6 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 1 | 1 | 1 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 462 | 462 | 438 | 0 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 269 | 269 | 21 | 5 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 2374 | 2374 | 1599 | 25 | active-low-quality (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 12 | 12 | 11 | 1 | low-sample (none) |
| RANGE_FADE | 0 | 0 | 283 | 283 | 283 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 37 | 37 | 37 | 0 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 142 | 142 | 119 | 4 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 15 | 15 | 10 | 1 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 883 | 883 | 8 | 0 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=7976): breakout_not_found=4201, basic_filters_failed=2611, move_not_fresh=530, breakout_stale=513, retest_proximity_failed=110, volume_spike_missing=9, missing_fvg_or_orderblock=2
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=8133): cls_disabled_merged_into_lsr=8133
- **EVAL::DIVERGENCE_CONTINUATION** (total=7905): cvd_divergence_failed=2900, basic_filters_failed=2485, h1_trend_not_aligned=2114, ema_alignment_reject=233, retest_proximity_failed=125, missing_fvg_or_orderblock=48
- **EVAL::FAILED_AUCTION_RECLAIM** (total=7938): auction_not_detected=4582, basic_filters_failed=2426, regime_blocked=314, reclaim_hold_failed=306, tail_too_small=301, rsi_reject=9
- **EVAL::FUNDING_EXTREME** (total=8062): funding_not_extreme=5035, basic_filters_failed=2404, missing_funding_rate=249, ema_alignment_reject=193, rsi_reject=137, momentum_reject=24, cvd_divergence_failed=20
- **EVAL::LIQUIDATION_REVERSAL** (total=7114): cascade_threshold_not_met=4589, basic_filters_failed=2439, cvd_divergence_failed=43, rsi_reject=38, missing_fvg_or_orderblock=5
- **EVAL::MA_CROSS_TREND_SHIFT** (total=8162): no_ma_cross=5556, basic_filters_failed=2487, ma_cross_cooldown=96, ma_cross_htf_misaligned=23
- **EVAL::MEAN_REVERT** (total=7952): no_extension=6455, basic_filters_failed=1497
- **EVAL::MOVER_AVWAP_SCALP** (total=8863): no_avwap_tag=2868, basic_filters_failed=2643, no_mover_leg=2590, avwap_slope_against=352, avwap_reclaim_no_volume=267, no_avwap_reclaim=143
- **EVAL::MOVER_TREND_PULLBACK** (total=7331): mover_run_too_small=3353, basic_filters_failed=2625, no_reclaim=1165, no_pullback_tag=188
- **EVAL::OPENING_RANGE_BREAKOUT** (total=8034): feature_disabled=8034
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=8135): regime_blocked=4994, breakout_not_found=1842, basic_filters_failed=1019, adx_reject=272, ema_alignment_reject=8
- **EVAL::QUIET_COMPRESSION_BREAK** (total=8099): regime_blocked=3442, compression_not_detected=3138, basic_filters_failed=1404, breakout_not_detected=102, volume_confirmation_failed=12, missing_fvg_or_orderblock=1
- **EVAL::RANGE_FADE** (total=8129): no_range_edge=6631, basic_filters_failed=1498
- **EVAL::SR_FLIP_RETEST** (total=8079): flip_close_not_confirmed=4573, basic_filters_failed=2420, long_break_volume_thin=403, regime_blocked=312, retest_out_of_zone=150, h1_break_not_confirmed=110, ema_alignment_reject=40, reclaim_hold_failed=35, long_acceptance_not_held=19, wick_quality_failed=11, whipsaw_flip=6
- **EVAL::STANDARD** (total=6723): momentum_reject=2170, adx_reject=1473, basic_filters_failed=1177, sweeps_not_detected=731, macd_reject=595, ema_alignment_reject=433, htf_poi_unanchored=121, rsi_reject=11, invalid_sl_geometry=9, mtf_reject=3
- **EVAL::TREND_PULLBACK** (total=7052): h1_trend_not_aligned=2728, basic_filters_failed=1306, ema_alignment_reject=748, h1_pullback_not_confirmed=670, ema_not_tested_prev=520, no_ema_reclaim_close=412, body_conviction_fail=251, rsi_reject=220, no_prev_low_break=50, prev_already_below_emas=39, momentum_flat=38, prev_already_above_emas=30, no_prev_high_break=29, ema21_not_tagged=6, momentum_reject=3, missing_fvg_or_orderblock=2
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=7965): breakout_not_found=4517, basic_filters_failed=2610, move_not_fresh=509, breakout_stale=188, retest_proximity_failed=107, volume_spike_missing=22, move_exhausted=10, missing_fvg_or_orderblock=2
- **EVAL::WHALE_MOMENTUM** (total=7086): momentum_reject=4839, recent_ticks_insufficient=1354, basic_filters_failed=893

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=12): setup_compat:regime_BREAKOUT_EXPANSION=8, setup_compat:regime_VOLATILE_UNSUITABLE=4
- **FAILED_AUCTION_RECLAIM** (total=245): setup_compat:regime_STRONG_TREND=126, execution:overextended=119
- **FUNDING_EXTREME_SIGNAL** (total=102): execution:trigger_not_confirmed=102
- **LIQUIDATION_REVERSAL** (total=2): execution:trigger_not_confirmed=2
- **LIQUIDITY_SWEEP_REVERSAL** (total=392): execution:overextended=188, execution:trigger_not_confirmed=116, setup_compat:regime_STRONG_TREND=88
- **MA_CROSS_TREND_SHIFT** (total=1): setup_compat:regime_DIRTY_RANGE=1
- **MEAN_REVERT** (total=302): setup_compat:regime_STRONG_TREND=118, execution:overextended=93, setup_compat:regime_WEAK_TREND=91
- **MOVER_AVWAP_SCALP** (total=153): execution:overextended=100, entry_quality=41, execution:trigger_not_confirmed=12
- **MOVER_TREND_PULLBACK** (total=1175): execution:overextended=575, execution:trigger_not_confirmed=504, entry_quality=96
- **RANGE_FADE** (total=149): setup_compat:regime_STRONG_TREND=94, execution:overextended=32, setup_compat:regime_WEAK_TREND=21, setup_compat:regime_VOLATILE_UNSUITABLE=2
- **TREND_PULLBACK_EMA** (total=97): setup_compat:regime_CLEAN_RANGE=61, setup_compat:regime_DIRTY_RANGE=33, entry_quality=3
- **VOLUME_SURGE_BREAKOUT** (total=6): execution:overextended=6
- **WHALE_MOMENTUM** (total=854): execution:trigger_not_confirmed=750, context_floor=104

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 15215 | 37.9% |
| TRENDING_UP | 8243 | 20.5% |
| QUIET | 7919 | 19.7% |
| TRENDING_DOWN | 6723 | 16.8% |
| VOLATILE | 2030 | 5.1% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **9**
- Average confidence gap to threshold: **14.34** (samples=9) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BTCUSDT=3, TAOUSDT=3, 1000PEPEUSDT=2, ADAUSDT=1

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 1 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 12 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 38 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 27 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 2 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 2 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 18 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 4 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 18 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 56 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 38 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 52 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 196 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 1 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 20 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 4 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 1 |
| WHALE_MOMENTUM | filtered | min_confidence | 27 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 3 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 64.80 | 65.00 | 0.20 | 21.00 | 17.40 | 20.00 | 4.50 | 9.00 |
| DIVERGENCE_CONTINUATION | filtered | 12 | 54.03 | 60.00 | 5.97 | 19.64 | 18.23 | 17.92 | 3.33 | 5.30 |
| DIVERGENCE_CONTINUATION | kept | 38 | 71.85 | 65.00 | -6.85 | 20.83 | 19.83 | 16.41 | -0.03 | -2.12 |
| FAILED_AUCTION_RECLAIM | filtered | 29 | 57.65 | 63.21 | 5.56 | 23.31 | 18.31 | 20.00 | 1.00 | 6.00 |
| FAILED_AUCTION_RECLAIM | kept | 2 | 70.20 | 65.00 | -5.20 | 21.50 | 18.30 | 20.00 | 3.75 | 3.10 |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.09 | 63.67 | 19.58 | 19.61 | 13.67 | 17.97 | 4.33 | 9.54 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 4 | 62.65 | 65.00 | 2.35 | 21.30 | 19.30 | 19.25 | 0.50 | 5.10 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 69.85 | 65.00 | -4.85 | 21.62 | 17.79 | 17.66 | 1.17 | 0.16 |
| MOVER_AVWAP_SCALP | filtered | 56 | 58.35 | 65.00 | 6.65 | 20.75 | 18.00 | 15.80 | 3.96 | 10.02 |
| MOVER_AVWAP_SCALP | kept | 38 | 77.46 | 65.00 | -12.46 | 20.71 | 15.86 | 15.80 | 4.36 | 2.53 |
| MOVER_TREND_PULLBACK | filtered | 52 | 56.32 | 63.65 | 7.33 | 20.59 | 19.32 | 15.80 | 3.64 | 9.94 |
| MOVER_TREND_PULLBACK | kept | 196 | 75.23 | 65.00 | -10.23 | 20.02 | 18.21 | 15.80 | 4.64 | 0.24 |
| QUIET_COMPRESSION_BREAK | kept | 1 | 70.00 | 65.00 | -5.00 | 20.60 | 18.60 | 20.00 | 0.00 | -3.00 |
| TREND_PULLBACK_EMA | kept | 20 | 70.71 | 65.00 | -5.71 | 20.09 | 18.66 | 19.76 | 5.22 | -0.86 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 55.20 | 65.00 | 9.80 | 20.80 | 15.80 | 20.00 | 4.50 | 0.00 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 75.50 | 65.00 | -10.50 | 20.40 | 14.40 | 20.00 | 4.50 | 0.00 |
| WHALE_MOMENTUM | filtered | 30 | 43.32 | 63.07 | 19.75 | 23.25 | 16.99 | 17.00 | 0.00 | 10.73 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 64.80 | 25.00 | 14.00 | 12.00 | 11.00 | 5.00 | 2.30 | 4.50 |
| DIVERGENCE_CONTINUATION | filtered | 12 | 54.03 | 17.00 | 18.00 | 3.00 | 16.75 | 5.00 | 10.00 | 3.33 |
| DIVERGENCE_CONTINUATION | kept | 38 | 71.85 | 25.00 | 17.47 | 3.00 | 14.03 | 5.08 | 8.58 | -0.03 |
| FAILED_AUCTION_RECLAIM | filtered | 29 | 57.65 | 17.00 | 17.72 | 9.62 | 14.00 | 5.36 | 6.70 | 1.00 |
| FAILED_AUCTION_RECLAIM | kept | 2 | 70.20 | 24.00 | 18.00 | 3.00 | 11.50 | 6.75 | 6.35 | 3.75 |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.09 | 20.56 | 14.11 | 3.83 | 11.33 | 8.42 | 6.06 | 4.33 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 4 | 62.65 | 18.50 | 14.00 | 8.25 | 17.00 | 5.00 | 4.50 | 0.50 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 69.85 | 22.67 | 14.44 | 6.00 | 13.94 | 5.69 | 6.09 | 1.17 |
| MOVER_AVWAP_SCALP | filtered | 56 | 58.35 | 17.00 | 18.00 | 12.99 | 14.00 | 6.88 | 6.52 | 3.96 |
| MOVER_AVWAP_SCALP | kept | 38 | 77.46 | 19.68 | 18.00 | 11.21 | 14.00 | 5.55 | 7.19 | 4.36 |
| MOVER_TREND_PULLBACK | filtered | 52 | 56.32 | 19.00 | 18.12 | 7.67 | 12.27 | 5.89 | 7.74 | 3.64 |
| MOVER_TREND_PULLBACK | kept | 196 | 75.23 | 17.87 | 18.00 | 7.79 | 13.03 | 6.44 | 9.19 | 4.64 |
| QUIET_COMPRESSION_BREAK | kept | 1 | 70.00 | 17.00 | 14.00 | 12.00 | 14.00 | 5.00 | 8.00 | 0.00 |
| TREND_PULLBACK_EMA | kept | 20 | 70.71 | 18.60 | 18.00 | 7.50 | 16.25 | 5.38 | 9.55 | 5.22 |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 55.20 | 2.00 | 18.00 | 15.00 | 17.00 | 5.00 | 8.70 | 4.50 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 75.50 | 17.00 | 18.00 | 12.00 | 11.00 | 5.00 | 8.00 | 4.50 |
| WHALE_MOMENTUM | filtered | 30 | 43.32 | 23.73 | 16.33 | 6.30 | 12.87 | 5.47 | 4.35 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 64.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.00 | **6.00** |
| DIVERGENCE_CONTINUATION | filtered | 12 | 54.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | kept | 38 | 71.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FAILED_AUCTION_RECLAIM | filtered | 29 | 57.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FAILED_AUCTION_RECLAIM | kept | 2 | 70.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.09 | 0.00 | 0.00 | 7.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **7.60** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 4 | 62.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 69.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 56 | 58.35 | 0.00 | 0.00 | 0.57 | 0.00 | 4.76 | 0.00 | 0.00 | 0.00 | **5.33** |
| MOVER_AVWAP_SCALP | kept | 38 | 77.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.32 | 0.00 | 0.00 | 2.21 | **2.53** |
| MOVER_TREND_PULLBACK | filtered | 52 | 56.32 | 0.00 | 0.00 | 2.94 | 0.00 | 1.85 | 0.00 | 0.00 | 0.00 | **4.79** |
| MOVER_TREND_PULLBACK | kept | 196 | 75.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.31 | 0.00 | 0.00 | 0.00 | **0.31** |
| QUIET_COMPRESSION_BREAK | kept | 1 | 70.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | kept | 20 | 70.71 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| VOLUME_SURGE_BREAKOUT | filtered | 4 | 55.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 75.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| WHALE_MOMENTUM | filtered | 30 | 43.32 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | 0.00 | 0.00 | 0.00 | **0.40** |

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
- Outcomes recorded: **225184 held of 1213330 seen** across 21 strategies; 5083 cells past the sample floor; **2844 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51549 | 668/50881/0 | 46% | -0.11 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28811 | 239/28572/0 | 45% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18856 | 320/18536/0 | 46% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17607 | 376/17231/0 | 39% | -0.26 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16521 | 97/16424/0 | 40% | -0.27 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15603 | 213/15390/0 | 42% | -0.33 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10555 | 621/9934/0 | 48% | -0.08 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8893 | 0/0/8893 | 42% | -0.12 | NY/MARKDOWN/CASCADE/BTC_NEUTRAL (+0.70R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SR_FLIP_RETEST | 8745 | 41/8704/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8582 | 0/0/8582 | 36% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.44R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8428 | 0/0/8428 | 36% | -0.38 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.03R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6724 | 94/6630/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5768 | 10/5758/0 | 33% | -0.41 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5320 | 0/5320/0 | 35% | -0.22 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4776 | 6/4770/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3860 | 6/3854/0 | 48% | +0.14 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2132 | 0/0/2132 | 50% | -0.12 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1302 | 134/1168/0 | 35% | -0.29 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 618 | 0/618/0 | 32% | -0.34 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 330 | 52/278/0 | 44% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 204 | 16/188/0 | 65% | +0.32 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 616 | 30% / -0.50R | 616 | 53% / -0.08R | +0.41 | **ATR** |
| LIQUIDATION_REVERSAL | 44 | 23% / -0.68R | 44 | 43% / -0.38R | +0.29 | **ATR** |
| TREND_PULLBACK_EMA | 1823 | 40% / -0.34R | 1823 | 52% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2658 | 46% / -0.31R | 2658 | 59% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 319 | 36% / -0.17R | 319 | 48% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1059 | 48% / -0.25R | 1059 | 53% / -0.12R | +0.13 | **ATR** |
| MA_CROSS_TREND_SHIFT | 108 | 47% / -0.12R | 108 | 53% / +0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 544 | 47% / -0.27R | 544 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3469 | 48% / -0.13R | 3469 | 53% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 117 | 43% / -0.12R | 117 | 48% / -0.02R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10066 | 50% / -0.09R | 10066 | 56% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2125 | 42% / -0.20R | 2125 | 44% / -0.12R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2677 | 48% / -0.12R | 2677 | 53% / -0.05R | +0.06 | **ATR** |
| RANGE_FADE | 230 | 43% / +0.00R | 230 | 50% / +0.06R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1939 | 50% / -0.06R | 1939 | 50% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 635 | 46% / -0.17R | 635 | 45% / -0.17R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13111 | 29% | -0.20R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3469 | 52% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 200 | 48% | -0.03R | 87 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2312 | 34% / -0.14R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3065 | 40% / -0.12R | +0.89 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4157 | 37% / -0.12R | +0.72 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12190 | 38% / -0.03R | +0.50 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3067 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 197 | 34% / -0.29R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1870 | 37% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1809 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 482 | 34% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 762 | 32% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 514 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 190 | 44% / +0.13R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 168 | 44% / +0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 895 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 161 | 33% / +0.20R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 59 | 36% / -0.62R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 59 | 51% / +0.27R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `sar_ledger_candles` — 40/69 unfetchable (58%); top cause: gap or duplicate bar in the 15m window; symbols: AAVEUSDT, BTCUSDT, CAPUSDT, ENAUSDT, EVAAUSDT +13 more (streak 20/6) (sustained 20 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.69R (bound 0.3) (streak 20/6) (sustained 20 cycles)
- **ALERT** `range_fade_emission` — 288 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 20/6) (sustained 20 cycles)
- **ALERT** `tuned_variants` — 11 non-stamps — atr_arm_uncomputable=11 (seen=334 stamped=61 skipped=262) (streak 10/6) (sustained 10 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 4380833 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 31 arms current, none stalled; covering 2034/2034 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 31m ago | 0 |
| atr_trail_live_arms | ok | 61 arms current, none stalled; covering 1036/1036 signals (100%) | 0 |
| auto_dispatch | ok | 11 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=12. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 141/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48121.40 | 0 |
| candle_coverage | ok | 83/83 symbols with ≥20 15m candles, 83/83 updated within 45m [fresh=83; 75 Tier-1 futures + 8 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 941 dup bars, 0 undedupable; ws 0 out-of-order, 100 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 40 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +22 / upstream +15 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1124/1143 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 2 promoted today, nothing refused | 0 |
| dark_resolution | violating | 3 of 92 open dark rows are not being advanced (worst: FHEUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 20/120) | 20 |
| dark_sar_arms | ok | no open arms; covering 1118/1137 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 890975 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.69R (bound 0.3) (streak 20/6) | 20 |
| emission_controller | ok | last cycle 1639s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=539, MOVER_AVWAP_SCALP=481, MOVER_TREND_PULLBACK=4347, RANGE_FADE=438, TREND_PULLBACK_EMA=195), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=40, mover_stack_15m=30. Held back in this window: cvd_aligned=6, mover_stack_15m=5. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,325 reads/day of 50,000 [engine 1,325, signing 0]; top site kill_switch.global_doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 120 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +14 / upstream +236 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 1073 frozen value(s) avoided; 15493 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6630 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +20 / upstream +236 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 8 held, 8 with scan counts, 8 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 12 locked / 12 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2393 rows held, 4281810 evicted (sampled: execution:trigger_not_confirmed 309/1484857, execution:overextended 309/1303726, setup_compat:regime_STRONG_TREND 308/764366) | 0 |
| price_action_lane | ok | 40475 evaluated, 91 emitted; layer1 91 stamped / 0 blind; cooldown=5772, delta_opposed=4978, no_footprint=16691, no_opposing_target=59, no_sweep=8578, rr_below_floor=4306 | 0 |
| promoted_pair_integrity | ok | 8/8 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 288 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 20/6) | 20 |
| range_fade_path | ok | output +26 / upstream +236 | 0 |
| sar_alignment_crosscheck | ok | 11/700 disagreed (1.6%) | 0 |
| sar_exit_shadow | ok | output +12 / upstream +236 | 0 |
| sar_hold_arm | ok | 1805 held arms settled, 196 unscored, 60 still walking (47 awaiting the second arm) | 0 |
| sar_ledger_candles | violating | 40/69 unfetchable (58%); top cause: gap or duplicate bar in the 15m window; symbols: AAVEUSDT, BTCUSDT, CAPUSDT, ENAUSDT, EVAAUSDT +13 more (streak 20/6) | 20 |
| sar_live_arms | ok | 61 arms current, none stalled; covering 1036/1036 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 1 resolved, 28 still mid-window | 0 |
| scan_cycle | ok | last 99.45s, worst 236.55s over 503 lifetime cycles; lifetime 42 over 60s, 10 over 120s (plus 1/0 during boot warm-up, not counted); recent 4/1 warn/kill breaches in 20/20 cycles; heartbeat age 12.1s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 16651 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 36s ago (52.35s to run, worst 162.04s), 166 overrun(s) of 464 cycles, TTL 900s; slowest desk=38.63s, signals=34.46s, pair_context=0.13s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +77 / upstream +236 | 0 |
| structural_snap | ok | 6000/6000 measured, 47 blind, 0 levels moved (refusals: redetect_cooldown=59) | 0 |
| structural_veto_lane | ok | 118 stamped; 0 with no readable level book, 10 with clear air ahead, 57 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +236 / upstream +15 | 0 |
| tuned_variants | violating | 11 non-stamps — atr_arm_uncomputable=11 (seen=334 stamped=61 skipped=262) (streak 10/6) | 10 |
| unlock_shorts | ok | 15 open, 44 scheduled, calendar 8.1h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `14985`
- `Path funnel` emissions: `5`
- `Regime distribution` emissions: `5`
- `QUIET_SCALP_BLOCK` events: `9`
- `confidence_gate` events: `520`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **5**
- Total REST-fallback activations: **2**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 2 | 2169 | 2169 | 9913 | 0 |
| futures_aggtrade | 3 | 24411 | 24411 | 24625 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 2 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=27907] state[populated=27907] buckets[many=27907] sources[none] quality[none]
- funding_rate: presence[absent=2565, present=25342] state[empty=2565, populated=25342] buckets[few=25342, none=2565] sources[none] quality[none]
- liquidation_clusters: presence[absent=16682, present=11225] state[empty=16682, populated=11225] buckets[few=7874, none=16682, some=3351] sources[none] quality[none]
- oi_snapshot: presence[absent=2004, present=25903] state[empty=2004, populated=25903] buckets[many=25903, none=2004] sources[none] quality[none]
- order_book: presence[absent=10423, present=17484] state[populated=17484, unavailable=10423] buckets[few=17484, none=10423] sources[book_ticker=17484, unavailable=10423] quality[none=10423, top_of_book_only=17484]
- orderblocks: presence[absent=27907] state[empty=27907] buckets[none=27907] sources[measured_dark=27907] quality[none]
- recent_ticks: presence[present=27907] state[populated=27907] buckets[many=27907] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `6.236748933792114` sec
- Median create→first breach: `6122.951000928879` sec
- Median create→terminal: `6122.951120853424` sec
- Median first breach→terminal: `8.0108642578125e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.8}, "under_180s": {"count": 1, "pct": 1.8}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.8}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 2.650983969764122 | 3.0 | 0.8836613232547074 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 1.2455343291895766 | 1.4950827127508362 | 0.8330872389647862 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 9 | 9 | 1.4984380063861167 | 1.6376723970750962 | 0.8805229019407165 | 0 | 9 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 1.2476720953661995 | 1.4873661456661593 | 0.839016574696722 | 0 | 2 |
| MOVER_AVWAP_SCALP | 5 | 5 | 2.329588516499728 | 2.5480779748670916 | 0.8685916497682337 | 0 | 5 |
| MOVER_TREND_PULLBACK | 32 | 32 | 3.7818975917818527 | 3.0 | 1.2606325305939508 | 22 | 10 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 1.5421820525344623 | 1.6967195619089037 | 0.9167447184327934 | 0 | 4 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 5.343411964029722 | 3.976475954646165 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 1 | 1.8682849184241952 | 1.8682849184241952 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 9 | 2.7410569671803864 | 2.347367483621732 | 2 | 0 | 0 | 4 | 0 | 3 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2.4392644853299017 | 1.8715081427449816 | 0 | 0 | 0 | 2 | 0 | 0 |
| MOVER_AVWAP_SCALP | 5 | 2.3295891735137775 | 3.4108502870952138 | 5 | 4 | 3 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 32 | 5.355363324198672 | 3.942704999999995 | 9 | 6 | 3 | 23 | 3 | 0 |
| QUIET_COMPRESSION_BREAK | 5 | 3.9839830425884397 | 2.3132730815152445 | 1 | 0 | 0 | 3 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.651 | 7544.854997873306 | 7544.855065822601 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.3183 | 2208.2183680534363 | 2209.970118999481 |
| FAILED_AUCTION_RECLAIM | 9 | 9 | 22.2 | 33.3 | 22.2 | 0.0 | 0.2453 | 9941.120378017426 | 9941.120468854904 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.0 | 50.0 | 0.0 | 0.0 | -0.4258 | 2958.1807800531387 | 2958.180878639221 |
| MOVER_AVWAP_SCALP | 5 | 5 | 20.0 | 20.0 | 20.0 | 0.0 | -0.0716 | 12020.04024195671 | 12020.040314912796 |
| MOVER_TREND_PULLBACK | 32 | 32 | 31.2 | 46.9 | 31.2 | 0.0 | -0.1807 | 3915.5691380500793 | 3915.7903693914413 |
| QUIET_COMPRESSION_BREAK | 5 | 5 | 0.0 | 60.0 | 0.0 | 0.0 | -1.1316 | 7764.287365913391 | 7764.287446022034 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 37 | 0 | 37 | 0.0 | 0.0 | None | None | 0 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 142 | 4 | 119 | 0.0 | 0.0 | None | None | 23 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-388`
- Gating Δ: `-34202`
- No-generation Δ: `-702384`
- Fast failures Δ: `-2`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 1.8043, "current_avg_pnl": 0.3183, "current_win_rate": 0.0, "previous_avg_pnl": -1.486, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 1.7923, "current_avg_pnl": 0.2453, "current_win_rate": 22.2, "previous_avg_pnl": -1.547, "previous_win_rate": 0.0, "win_rate_delta": 22.2}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -1.4587, "current_avg_pnl": -0.4258, "current_win_rate": 0.0, "previous_avg_pnl": 1.0329, "previous_win_rate": 66.7, "win_rate_delta": -66.7}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.2647, "current_avg_pnl": -0.0716, "current_win_rate": 20.0, "previous_avg_pnl": -0.3363, "previous_win_rate": 40.0, "win_rate_delta": -20.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.6207, "current_avg_pnl": -0.1807, "current_win_rate": 31.2, "previous_avg_pnl": 0.44, "previous_win_rate": 40.5, "win_rate_delta": -9.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -1.4079, "current_avg_pnl": -1.1316, "current_win_rate": 0.0, "previous_avg_pnl": 0.2763, "previous_win_rate": 37.5, "win_rate_delta": -37.5}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -5, "geometry_changed_delta": 0, "geometry_preserved_delta": -135, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -12, "geometry_changed_delta": 0, "geometry_preserved_delta": -91, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **MEAN_REVERT**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
