# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM, TREND_PULLBACK_EMA
- Top promising signals/paths: LIQUIDITY_SWEEP_REVERSAL
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `1` sec (warning=False)
- Latest performance record age: `372` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 58 | 58 | 36 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 8360 | 8360 | 7595 | 11 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 61549 | 61548 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 60511 | 60511 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 60189 | 58070 | 2424 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 60555 | 59900 | 716 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 61011 | 60718 | 335 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 54156 | 54167 | 3 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 60622 | 60644 | 13 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 60661 | 58977 | 2307 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 64867 | 68212 | 393 | 0 | 0 | 0 | low-sample (no_mover_leg) |
| EVAL::MOVER_TREND_PULLBACK | 61560 | 56875 | 7937 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 60629 | 60629 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 60520 | 60548 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 60164 | 60073 | 113 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 61296 | 60487 | 1191 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 59748 | 59905 | 209 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 53040 | 50930 | 2325 | 0 | 0 | 0 | low-sample (adx_reject) |
| EVAL::TREND_PULLBACK | 53259 | 52873 | 474 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 61520 | 61538 | 7 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 54171 | 54176 | 13 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2567 | 2567 | 1711 | 18 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 1148 | 1148 | 197 | 4 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 11 | 11 | 10 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 12371 | 12371 | 11795 | 40 | active-healthy (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 20 | 20 | 5 | 5 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 5773 | 5773 | 4388 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1040 | 1040 | 329 | 43 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 20891 | 20891 | 10737 | 304 | active-low-quality (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 439 | 439 | 195 | 50 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 2961 | 2961 | 2399 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 840 | 840 | 386 | 7 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1660 | 1660 | 1398 | 24 | active-low-quality (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 26 | 26 | 1 | 3 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 1707 | 1707 | 87 | 0 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=61548): breakout_not_found=31752, basic_filters_failed=18764, move_not_fresh=6584, breakout_stale=2940, retest_proximity_failed=761, volume_spike_missing=745, missing_fvg_or_orderblock=2
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=60511): cls_disabled_merged_into_lsr=60511
- **EVAL::DIVERGENCE_CONTINUATION** (total=58070): cvd_divergence_failed=21494, basic_filters_failed=17275, h1_trend_not_aligned=13680, ema_alignment_reject=4803, retest_proximity_failed=544, missing_fvg_or_orderblock=274
- **EVAL::FAILED_AUCTION_RECLAIM** (total=59900): auction_not_detected=35508, basic_filters_failed=17076, tail_too_small=3182, reclaim_hold_failed=2937, regime_blocked=1189, rsi_reject=8
- **EVAL::FUNDING_EXTREME** (total=60718): funding_not_extreme=39165, basic_filters_failed=16902, ema_alignment_reject=2203, missing_funding_rate=1175, rsi_reject=701, cvd_divergence_failed=284, momentum_reject=248, missing_fvg_or_orderblock=40
- **EVAL::LIQUIDATION_REVERSAL** (total=54167): cascade_threshold_not_met=36677, basic_filters_failed=17005, cvd_divergence_failed=259, rsi_reject=206, missing_fvg_or_orderblock=15, volume_spike_missing=5
- **EVAL::MA_CROSS_TREND_SHIFT** (total=60644): no_ma_cross=42760, basic_filters_failed=17297, ma_cross_cooldown=497, ma_cross_htf_misaligned=90
- **EVAL::MEAN_REVERT** (total=58977): no_extension=47650, basic_filters_failed=11327
- **EVAL::MOVER_AVWAP_SCALP** (total=68212): no_mover_leg=23786, no_avwap_tag=19000, basic_filters_failed=18985, avwap_slope_against=3882, avwap_reclaim_no_volume=1473, no_avwap_reclaim=1064, anchor_too_recent=22
- **EVAL::MOVER_TREND_PULLBACK** (total=56875): mover_run_too_small=27247, basic_filters_failed=18888, no_reclaim=9079, no_pullback_tag=1661
- **EVAL::OPENING_RANGE_BREAKOUT** (total=60629): feature_disabled=60629
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=60548): regime_blocked=40713, breakout_not_found=12163, basic_filters_failed=5031, adx_reject=2587, ema_alignment_reject=50, rsi_reject=4
- **EVAL::QUIET_COMPRESSION_BREAK** (total=60073): regime_blocked=20925, compression_not_detected=19416, basic_filters_failed=12030, breakout_not_detected=7153, volume_confirmation_failed=526, macd_reject=19, rsi_reject=3, missing_fvg_or_orderblock=1
- **EVAL::RANGE_FADE** (total=60487): no_range_edge=49148, basic_filters_failed=11339
- **EVAL::SR_FLIP_RETEST** (total=59905): flip_close_not_confirmed=36771, basic_filters_failed=17052, retest_out_of_zone=1461, long_break_volume_thin=1412, regime_blocked=1176, h1_break_not_confirmed=883, reclaim_hold_failed=674, long_acceptance_not_held=167, whipsaw_flip=122, wick_quality_failed=73, ema_alignment_reject=73, missing_fvg_or_orderblock=41
- **EVAL::STANDARD** (total=50930): adx_reject=16964, momentum_reject=14273, basic_filters_failed=7433, sweeps_not_detected=5364, macd_reject=3565, ema_alignment_reject=2298, htf_poi_unanchored=945, invalid_sl_geometry=46, rsi_reject=41, mtf_reject=1
- **EVAL::TREND_PULLBACK** (total=52873): h1_trend_not_aligned=17796, basic_filters_failed=9467, ema_alignment_reject=8968, h1_pullback_not_confirmed=4704, no_ema_reclaim_close=3667, ema_not_tested_prev=2926, body_conviction_fail=2295, rsi_reject=1498, prev_already_above_emas=627, no_prev_high_break=360, prev_already_below_emas=228, no_prev_low_break=144, momentum_flat=103, missing_fvg_or_orderblock=49, ema21_not_tagged=24, momentum_reject=17
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=61538): breakout_not_found=33948, basic_filters_failed=18762, move_not_fresh=4845, breakout_stale=2485, volume_spike_missing=796, retest_proximity_failed=667, move_exhausted=20, missing_fvg_or_orderblock=15
- **EVAL::WHALE_MOMENTUM** (total=54176): momentum_reject=38335, recent_ticks_insufficient=11535, basic_filters_failed=4306

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=5): execution:overextended=5
- **DIVERGENCE_CONTINUATION** (total=223): setup_compat:regime_VOLATILE_UNSUITABLE=209, setup_compat:regime_BREAKOUT_EXPANSION=14
- **FAILED_AUCTION_RECLAIM** (total=428): execution:overextended=218, setup_compat:regime_STRONG_TREND=210
- **FUNDING_EXTREME_SIGNAL** (total=949): execution:trigger_not_confirmed=949
- **LIQUIDATION_REVERSAL** (total=11): execution:trigger_not_confirmed=11
- **LIQUIDITY_SWEEP_REVERSAL** (total=2716): execution:overextended=1244, execution:trigger_not_confirmed=994, setup_compat:regime_STRONG_TREND=478
- **MA_CROSS_TREND_SHIFT** (total=16): setup_compat:regime_DIRTY_RANGE=6, setup_compat:regime_CLEAN_RANGE=6, execution:overextended=2, execution:trigger_not_confirmed=2
- **MEAN_REVERT** (total=3676): setup_compat:regime_WEAK_TREND=1696, setup_compat:regime_STRONG_TREND=1356, execution:overextended=605, entry_quality=19
- **MOVER_AVWAP_SCALP** (total=756): execution:overextended=510, entry_quality=201, execution:trigger_not_confirmed=45
- **MOVER_TREND_PULLBACK** (total=9586): execution:trigger_not_confirmed=4687, execution:overextended=3470, entry_quality=1429
- **QUIET_COMPRESSION_BREAK** (total=11): execution:trigger_not_confirmed=11
- **RANGE_FADE** (total=1703): setup_compat:regime_WEAK_TREND=687, setup_compat:regime_STRONG_TREND=590, setup_compat:regime_VOLATILE_UNSUITABLE=284, execution:overextended=97, context_edge=27, setup_compat:regime_BREAKOUT_EXPANSION=18
- **TREND_PULLBACK_EMA** (total=1394): setup_compat:regime_CLEAN_RANGE=917, setup_compat:regime_DIRTY_RANGE=369, entry_quality=56, setup_compat:regime_VOLATILE_UNSUITABLE=52
- **VOLUME_SURGE_BREAKOUT** (total=1): execution:overextended=1
- **WHALE_MOMENTUM** (total=1609): execution:trigger_not_confirmed=1558, context_floor=51

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 148216 | 42.0% |
| QUIET | 76752 | 21.8% |
| TRENDING_DOWN | 58960 | 16.7% |
| TRENDING_UP | 56059 | 15.9% |
| VOLATILE | 12737 | 3.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **156**
- Average confidence gap to threshold: **12.17** (samples=156) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BTCUSDT=36, PONSUSDT=12, SOLUSDT=9, INJUSDT=8, AKEUSDT=8, XRPUSDT=7, TNSRUSDT=7, BARDUSDT=6, BCHUSDT=6, QNTUSDT=6

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 10 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 3 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 86 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 4 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 123 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 316 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 6 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 128 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 126 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 7 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 4 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 6 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 31 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 9 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 194 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 2 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 6 |
| MEAN_REVERT | filtered | min_confidence | 27 |
| MEAN_REVERT | kept | min_confidence_pass | 1 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 181 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 7 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 276 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1778 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 37 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2922 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 71 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 50 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 133 |
| SR_FLIP_RETEST | filtered | min_confidence | 89 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 15 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 25 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 27 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 8 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 83 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 15 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 3 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 20 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 60.60 | 61.00 | 0.40 | 16.94 | 16.92 | 20.00 | 4.50 | 22.90 |
| BREAKDOWN_SHORT | kept | 3 | 67.03 | 65.00 | -2.03 | 18.53 | 17.00 | 20.00 | 4.33 | 9.30 |
| DIVERGENCE_CONTINUATION | filtered | 90 | 50.33 | 62.29 | 11.96 | 20.08 | 19.89 | 17.43 | 0.78 | 17.53 |
| DIVERGENCE_CONTINUATION | kept | 123 | 70.50 | 65.00 | -5.50 | 20.02 | 19.27 | 17.91 | 1.19 | 0.63 |
| FAILED_AUCTION_RECLAIM | filtered | 322 | 55.63 | 64.96 | 9.33 | 21.02 | 18.94 | 20.00 | 3.02 | 8.10 |
| FAILED_AUCTION_RECLAIM | kept | 128 | 72.84 | 65.00 | -7.84 | 22.55 | 19.72 | 20.00 | 3.20 | 2.88 |
| FUNDING_EXTREME_SIGNAL | filtered | 133 | 45.15 | 64.28 | 19.13 | 20.11 | 14.38 | 17.22 | 3.48 | 9.21 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 69.43 | 65.00 | -4.43 | 20.98 | 13.93 | 16.62 | 3.50 | 3.02 |
| LIQUIDATION_REVERSAL | filtered | 6 | 69.12 | 10.00 | -59.12 | 21.02 | 8.00 | 19.03 | 5.67 | -2.50 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 40 | 52.12 | 63.38 | 11.26 | 20.28 | 17.78 | 17.33 | 0.97 | 17.74 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 194 | 69.42 | 65.00 | -4.42 | 20.27 | 19.21 | 17.62 | 2.45 | 0.66 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 49.15 | 61.00 | 11.85 | 20.45 | 17.10 | 15.80 | 0.00 | 14.00 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.47 | 65.00 | -3.47 | 20.37 | 18.97 | 15.80 | 0.00 | 0.42 |
| MEAN_REVERT | filtered | 27 | 53.63 | 65.00 | 11.37 | 18.28 | 15.19 | 15.23 | 0.00 | 14.81 |
| MEAN_REVERT | kept | 1 | 67.30 | 65.00 | -2.30 | 20.90 | 19.00 | 13.50 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 188 | 54.98 | 61.12 | 6.14 | 19.39 | 16.99 | 15.80 | 4.13 | 18.61 |
| MOVER_AVWAP_SCALP | kept | 276 | 78.89 | 65.00 | -13.89 | 19.77 | 15.58 | 15.80 | 4.39 | 4.49 |
| MOVER_TREND_PULLBACK | filtered | 1815 | 56.38 | 63.50 | 7.12 | 19.38 | 18.52 | 15.80 | 4.09 | 19.38 |
| MOVER_TREND_PULLBACK | kept | 2922 | 76.59 | 65.00 | -11.59 | 19.84 | 18.63 | 15.80 | 4.23 | 1.59 |
| QUIET_COMPRESSION_BREAK | filtered | 121 | 50.53 | 64.80 | 14.27 | 20.35 | 19.49 | 20.00 | 0.00 | 11.61 |
| QUIET_COMPRESSION_BREAK | kept | 133 | 75.19 | 65.00 | -10.19 | 20.87 | 19.39 | 20.00 | 0.00 | 0.29 |
| SR_FLIP_RETEST | filtered | 104 | 54.59 | 64.63 | 10.04 | 22.30 | 20.00 | 15.49 | 1.53 | 13.67 |
| SR_FLIP_RETEST | kept | 25 | 68.76 | 65.00 | -3.76 | 21.92 | 20.00 | 15.33 | 2.08 | 6.21 |
| TREND_PULLBACK_EMA | filtered | 35 | 58.15 | 65.00 | 6.85 | 20.69 | 19.84 | 17.83 | 4.86 | 12.01 |
| TREND_PULLBACK_EMA | kept | 83 | 75.59 | 65.00 | -10.59 | 19.99 | 19.82 | 17.73 | 5.11 | -0.73 |
| VOLUME_SURGE_BREAKOUT | filtered | 15 | 56.22 | 62.73 | 6.51 | 19.97 | 18.25 | 20.00 | 3.73 | 12.04 |
| VOLUME_SURGE_BREAKOUT | kept | 3 | 75.83 | 65.00 | -10.83 | 19.77 | 19.53 | 20.00 | 4.83 | 7.10 |
| WHALE_MOMENTUM | filtered | 20 | 56.33 | 65.00 | 8.67 | 23.53 | 14.60 | 17.00 | 0.00 | 11.33 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 60.60 | 17.00 | 18.00 | 15.00 | 14.00 | 5.00 | 10.00 | 4.50 |
| BREAKDOWN_SHORT | kept | 3 | 67.03 | 12.00 | 16.67 | 15.00 | 14.00 | 5.00 | 9.33 | 4.33 |
| DIVERGENCE_CONTINUATION | filtered | 90 | 50.33 | 22.60 | 14.44 | 5.57 | 12.20 | 5.73 | 8.52 | 0.78 |
| DIVERGENCE_CONTINUATION | kept | 123 | 70.50 | 22.79 | 15.24 | 5.98 | 13.10 | 5.05 | 8.80 | 1.19 |
| FAILED_AUCTION_RECLAIM | filtered | 322 | 55.63 | 21.47 | 15.80 | 5.82 | 13.52 | 6.41 | 5.27 | 3.02 |
| FAILED_AUCTION_RECLAIM | kept | 128 | 72.84 | 22.42 | 16.28 | 7.34 | 12.20 | 6.23 | 8.20 | 3.20 |
| FUNDING_EXTREME_SIGNAL | filtered | 133 | 45.15 | 23.14 | 10.89 | 5.80 | 12.69 | 8.02 | 4.56 | 3.48 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 69.43 | 23.00 | 13.50 | 6.00 | 12.00 | 7.88 | 6.58 | 3.50 |
| LIQUIDATION_REVERSAL | filtered | 6 | 69.12 | 25.00 | 16.00 | 14.50 | 8.00 | 5.92 | 6.53 | 5.67 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 40 | 52.12 | 23.00 | 15.30 | 5.78 | 12.35 | 6.14 | 6.32 | 0.97 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 194 | 69.42 | 23.85 | 14.35 | 5.12 | 12.38 | 5.47 | 6.64 | 2.45 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 49.15 | 21.00 | 14.00 | 6.00 | 15.50 | 5.50 | 8.65 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.47 | 20.67 | 14.00 | 5.50 | 13.50 | 6.33 | 8.88 | 0.00 |
| MEAN_REVERT | filtered | 27 | 53.63 | 23.52 | 14.74 | 9.78 | 12.74 | 5.00 | 6.56 | 0.00 |
| MEAN_REVERT | kept | 1 | 67.30 | 17.00 | 18.00 | 12.00 | 13.00 | 5.00 | 2.30 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 188 | 54.98 | 18.76 | 18.05 | 10.71 | 13.55 | 7.00 | 4.64 | 4.13 |
| MOVER_AVWAP_SCALP | kept | 276 | 78.89 | 20.93 | 18.01 | 11.66 | 13.88 | 6.54 | 8.04 | 4.39 |
| MOVER_TREND_PULLBACK | filtered | 1815 | 56.38 | 18.39 | 18.08 | 7.92 | 12.37 | 6.30 | 9.41 | 4.09 |
| MOVER_TREND_PULLBACK | kept | 2922 | 76.59 | 19.09 | 18.06 | 7.82 | 13.37 | 6.77 | 9.05 | 4.23 |
| QUIET_COMPRESSION_BREAK | filtered | 121 | 50.53 | 19.91 | 15.65 | 11.58 | 14.17 | 6.12 | 5.17 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 133 | 75.19 | 20.43 | 17.04 | 11.46 | 14.12 | 6.44 | 7.11 | 0.00 |
| SR_FLIP_RETEST | filtered | 104 | 54.59 | 19.27 | 16.56 | 5.37 | 14.65 | 6.36 | 4.54 | 1.53 |
| SR_FLIP_RETEST | kept | 25 | 68.76 | 22.12 | 18.00 | 6.00 | 12.72 | 6.94 | 7.14 | 2.08 |
| TREND_PULLBACK_EMA | filtered | 35 | 58.15 | 17.03 | 18.00 | 7.76 | 14.17 | 7.63 | 9.29 | 4.86 |
| TREND_PULLBACK_EMA | kept | 83 | 75.59 | 14.37 | 18.00 | 7.61 | 14.10 | 7.79 | 9.45 | 5.11 |
| VOLUME_SURGE_BREAKOUT | filtered | 15 | 56.22 | 17.53 | 16.00 | 13.00 | 15.20 | 5.00 | 6.79 | 3.73 |
| VOLUME_SURGE_BREAKOUT | kept | 3 | 75.83 | 19.67 | 16.67 | 14.00 | 14.00 | 5.00 | 8.77 | 4.83 |
| WHALE_MOMENTUM | filtered | 20 | 56.33 | 22.50 | 8.00 | 7.35 | 13.70 | 7.58 | 8.54 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 60.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| BREAKDOWN_SHORT | kept | 3 | 67.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 90 | 50.33 | 0.00 | 0.00 | 1.33 | 0.00 | 0.53 | 0.00 | 0.00 | 0.00 | **1.86** |
| DIVERGENCE_CONTINUATION | kept | 123 | 70.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FAILED_AUCTION_RECLAIM | filtered | 322 | 55.63 | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.06** |
| FAILED_AUCTION_RECLAIM | kept | 128 | 72.84 | 0.00 | 0.00 | 0.00 | 0.00 | 0.09 | 0.00 | 0.00 | 0.00 | **0.09** |
| FUNDING_EXTREME_SIGNAL | filtered | 133 | 45.15 | 0.00 | 0.00 | 5.44 | 0.00 | 0.32 | 0.00 | 0.00 | 0.00 | **5.76** |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 69.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDATION_REVERSAL | filtered | 6 | 69.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 40 | 52.12 | 0.00 | 0.00 | 2.36 | 0.00 | 1.08 | 0.00 | 0.00 | 0.00 | **3.44** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 194 | 69.42 | 0.00 | 0.00 | 0.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.30** |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 49.15 | 0.00 | 0.00 | 4.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.00** |
| MA_CROSS_TREND_SHIFT | kept | 6 | 68.47 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 27 | 53.63 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | kept | 1 | 67.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 188 | 54.98 | 0.00 | 0.00 | 0.25 | 0.00 | 0.27 | 0.00 | 0.00 | 2.65 | **3.17** |
| MOVER_AVWAP_SCALP | kept | 276 | 78.89 | 0.00 | 0.00 | 0.28 | 0.00 | 2.20 | 0.00 | 0.00 | 0.35 | **2.83** |
| MOVER_TREND_PULLBACK | filtered | 1815 | 56.38 | 0.00 | 0.00 | 0.41 | 0.00 | 0.72 | 0.00 | 0.00 | 0.00 | **1.13** |
| MOVER_TREND_PULLBACK | kept | 2922 | 76.59 | 0.00 | 0.00 | 0.51 | 0.00 | 0.11 | 0.03 | 0.00 | 0.00 | **0.65** |
| QUIET_COMPRESSION_BREAK | filtered | 121 | 50.53 | 0.00 | 0.00 | 1.57 | 0.00 | 0.14 | 0.58 | 0.00 | 5.18 | **7.47** |
| QUIET_COMPRESSION_BREAK | kept | 133 | 75.19 | 0.00 | 0.00 | 0.06 | 0.00 | 0.13 | 0.00 | 0.00 | 0.29 | **0.48** |
| SR_FLIP_RETEST | filtered | 104 | 54.59 | 0.00 | 0.00 | 0.00 | 0.00 | 0.83 | 0.00 | 0.00 | 2.54 | **3.37** |
| SR_FLIP_RETEST | kept | 25 | 68.76 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.16 | **2.16** |
| TREND_PULLBACK_EMA | filtered | 35 | 58.15 | 0.00 | 0.00 | 2.88 | 0.00 | 1.23 | 0.00 | 0.00 | 0.00 | **4.11** |
| TREND_PULLBACK_EMA | kept | 83 | 75.59 | 0.00 | 0.00 | 0.54 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.54** |
| VOLUME_SURGE_BREAKOUT | filtered | 15 | 56.22 | 0.00 | 0.00 | 0.80 | 0.00 | 0.00 | 0.00 | 0.00 | 2.24 | **3.04** |
| VOLUME_SURGE_BREAKOUT | kept | 3 | 75.83 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| WHALE_MOMENTUM | filtered | 20 | 56.33 | 0.00 | 0.00 | 0.00 | 0.00 | 1.08 | 0.00 | 0.00 | 0.00 | **1.08** |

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
- Outcomes recorded: **230251 held of 1257692 seen** across 21 strategies; 5214 cells past the sample floor; **2921 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51713 | 679/51034/0 | 46% | -0.13 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 29062 | 249/28813/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19231 | 324/18907/0 | 46% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | NY/MARKUP/CASCADE/BTC_NEUTRAL (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18224 | 412/17812/0 | 40% | -0.24 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16824 | 106/16718/0 | 40% | -0.27 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15906 | 239/15667/0 | 42% | -0.32 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10907 | 646/10261/0 | 48% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SR_FLIP_RETEST | 9064 | 43/9021/0 | 47% | -0.28 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_MEAN_REVERT | 9012 | 0/0/9012 | 42% | -0.12 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.95R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SHADOW_RANGE_FADE | 8676 | 0/0/8676 | 36% | -0.15 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.48R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8533 | 0/0/8533 | 36% | -0.37 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.11R) | ASIA/MARKDOWN/NORMAL/BTC_FALLING (-0.94R) |
| MEAN_REVERT | 6863 | 97/6766/0 | 38% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6182 | 12/6170/0 | 32% | -0.42 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5787 | 8/5779/0 | 46% | -0.27 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5521 | 0/5521/0 | 34% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| RANGE_FADE | 3942 | 6/3936/0 | 47% | +0.11 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2184 | 0/0/2184 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1414 | 144/1270/0 | 35% | -0.29 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 624 | 0/624/0 | 32% | -0.35 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 342 | 58/284/0 | 43% | -0.20 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 684 | 30% / -0.50R | 684 | 52% / -0.09R | +0.41 | **ATR** |
| LIQUIDATION_REVERSAL | 46 | 24% / -0.67R | 46 | 43% / -0.39R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1863 | 39% / -0.35R | 1863 | 52% / -0.07R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2757 | 46% / -0.30R | 2757 | 59% / -0.09R | +0.21 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 334 | 36% / -0.17R | 334 | 47% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1108 | 47% / -0.27R | 1108 | 53% / -0.13R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 110 | 47% / -0.12R | 110 | 53% / +0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 716 | 48% / -0.27R | 716 | 51% / -0.16R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 123 | 42% / -0.12R | 123 | 47% / -0.02R | +0.10 | **ATR** |
| MOVER_AVWAP_SCALP | 3553 | 48% / -0.13R | 3553 | 54% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10157 | 50% / -0.10R | 10157 | 56% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2243 | 42% / -0.20R | 2243 | 44% / -0.13R | +0.07 | **ATR** |
| RANGE_FADE | 234 | 42% / -0.02R | 234 | 50% / +0.05R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2760 | 48% / -0.12R | 2760 | 53% / -0.05R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 2018 | 49% / -0.08R | 2018 | 49% / -0.07R | +0.00 | **ATR** |
| MEAN_REVERT | 649 | 46% / -0.17R | 649 | 45% / -0.17R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13171 | 28% | -0.20R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3553 | 52% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 212 | 47% | -0.04R | 91 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2379 | 34% / -0.15R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3184 | 41% / -0.11R | +0.90 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4241 | 37% / -0.13R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12268 | 38% / -0.03R | +0.51 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3149 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 245 | 33% / -0.34R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1951 | 36% / -0.13R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1917 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 506 | 34% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 820 | 32% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 528 | 47% / -0.09R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 201 | 43% / +0.08R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 172 | 44% / -0.00R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 941 | 36% / -0.27R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 166 | 32% / +0.16R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 61 | 34% / -0.63R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 377/7208 disagreed (5.2%) (streak 106/6) (sustained 106 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.75R (bound 0.3) (streak 106/6) (sustained 106 cycles)
- **ALERT** `range_fade_emission` — 549 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3936, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 22/6) (sustained 22 cycles)
- **ALERT** `tuned_variants` — 135 non-stamps — atr_arm_uncomputable=135 (seen=2811 stamped=340 skipped=2336) (streak 95/6) (sustained 95 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 42 fed / 0 quiet / 0 never delivered of 42 subscribed; 14996800 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 48 arms current, none stalled; covering 2090/2090 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 91h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 100 arms current, none stalled; covering 1101/1101 signals (100%) | 0 |
| auto_dispatch | ok | 47 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=47. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 162/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 46983.00 | 0 |
| candle_coverage | ok | 85/85 symbols with ≥20 15m candles, 85/85 updated within 45m [fresh=85; 74 Tier-1 futures + 11 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 886 dup bars, 0 undedupable; ws 0 out-of-order, 221 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +37 / upstream +18 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1295/1314 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 5 promoted today, nothing refused | 0 |
| dark_resolution | violating | 20 of 103 open dark rows are not being advanced (worst: ZETAUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 54/120) | 54 |
| dark_sar_arms | ok | no open arms; covering 1293/1312 signals (99%) | 0 |
| depth_feed | ok | 42/42 books fresh (stale 0, never 0, thin 0); 3964199 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 74 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.75R (bound 0.3) (streak 106/6) | 106 |
| emission_controller | ok | last cycle 836s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=760, MOVER_AVWAP_SCALP=301, MOVER_TREND_PULLBACK=4132, RANGE_FADE=589, TREND_PULLBACK_EMA=218), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 2899 evaluated, 984 suppressed, 1194 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,341 reads/day of 50,000 [engine 1,341, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4964 sealed bars over 42 symbols; 1101 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | counter reset | 0 |
| geometry_ab | ok | output +14 / upstream +264 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 21691 frozen value(s) avoided; 118694 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6766 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +65 / upstream +264 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 11 held, 11 with scan counts, 11 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 10 locked / 10 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2390 rows held, 4390262 evicted (sampled: execution:trigger_not_confirmed 314/1529788, execution:overextended 315/1330868, setup_compat:regime_STRONG_TREND 314/781270) | 0 |
| price_action_lane | ok | 225626 evaluated, 343 emitted; layer1 343 stamped / 0 blind; cooldown=31460, delta_opposed=25252, no_footprint=85792, no_opposing_target=248, no_sweep=58117, rr_below_floor=24414 | 0 |
| promoted_pair_integrity | ok | 11/11 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 549 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.11R over n=3936, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 22/6) | 22 |
| range_fade_path | violating | upstream +264 but output +0 (streak 1/72) | 1 |
| sar_alignment_crosscheck | violating | 377/7208 disagreed (5.2%) (streak 106/6) | 106 |
| sar_exit_shadow | ok | output +8 / upstream +264 | 0 |
| sar_hold_arm | ok | 1827 held arms settled, 173 unscored, 98 still walking (81 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 16/73 unfetchable (22%); top cause: located bar does not contain the stamp; symbols: AAVEUSDT, ADAUSDT, ASTERUSDT, DOGEUSDT, DOTUSDT +4 more | 0 |
| sar_live_arms | ok | 98 arms current, none stalled; covering 1100/1100 signals (100%) | 0 |
| sar_refresh_budget | ok | 4 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 473 records await one (57 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 44.52s, worst 214.52s over 2760 lifetime cycles; lifetime 127 over 60s, 19 over 120s (plus 1/0 during boot warm-up, not counted); recent 2/1 warn/kill breaches in 20/20 cycles; heartbeat age 80.26s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 92085 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 4m ago | 0 |
| snapshot_writer | ok | last cycle 21s ago (80.66s to run, worst 153.33s), 606 overrun(s) of 2245 cycles, TTL 900s; slowest desk=42.62s, signals=10.59s, tickers=3.82s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | counter reset | 0 |
| strategy_edge | ok | output +10 / upstream +264 | 0 |
| structural_snap | ok | 6000/6000 measured, 50 blind, 0 levels moved (refusals: redetect_cooldown=486) | 0 |
| structural_veto_lane | ok | 823 stamped; 0 with no readable level book, 51 with clear air ahead, 660 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +264 / upstream +18 | 0 |
| tuned_variants | violating | 135 non-stamps — atr_arm_uncomputable=135 (seen=2811 stamped=340 skipped=2336) (streak 95/6) | 95 |
| unlock_shorts | ok | 15 open, 45 scheduled, calendar 3.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1687038`
- `Path funnel` emissions: `44`
- `Regime distribution` emissions: `44`
- `QUIET_SCALP_BLOCK` events: `156`
- `confidence_gate` events: `6829`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **11**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 2 | 7114 | 7114 | 7366 | 0 |
| futures_depth | 5 | 5339 | 5637 | 6090 | 0 |
| futures_liq | 4 | 2149 | 2807 | 3534 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=243356] state[populated=243356] buckets[many=243356] sources[none] quality[none]
- funding_rate: presence[absent=14232, present=229124] state[empty=14232, populated=229124] buckets[few=229124, none=14232] sources[none] quality[none]
- liquidation_clusters: presence[absent=139821, present=103535] state[empty=139821, populated=103535] buckets[few=81082, none=139821, some=22453] sources[none] quality[none]
- oi_snapshot: presence[absent=13634, present=229722] state[empty=13634, populated=229722] buckets[few=57, many=228980, none=13634, some=685] sources[none] quality[none]
- order_book: presence[absent=84220, present=159136] state[populated=159136, unavailable=84220] buckets[few=159136, none=84220] sources[book_ticker=159136, unavailable=84220] quality[none=84220, top_of_book_only=159136]
- orderblocks: presence[absent=243356] state[empty=243356] buckets[none=243356] sources[measured_dark=243356] quality[none]
- recent_ticks: presence[present=243356] state[populated=243356] buckets[many=243356] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.7340229749679565` sec
- Median create→first breach: `3806.913957953453` sec
- Median create→terminal: `3806.9140565395355` sec
- Median first breach→terminal: `8.392333984375e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.4}, "under_180s": {"count": 1, "pct": 1.4}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.4}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 1.8406168924762227 | 2.553561975345988 | 0.6700378425795578 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 0.8000000000000024 | 1.1193557778388654 | 0.8658287379276084 | 0 | 7 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 0.8 | 1.0624579502130498 | 0.8694505770417418 | 3 | 4 |
| MEAN_REVERT | 1 | 1 | 0.8 | 0.26546599692892386 | 3.0135686274509683 | 1 | 0 |
| MOVER_AVWAP_SCALP | 7 | 7 | 2.4457445590700924 | 2.4751054152933425 | 0.9870807151754183 | 3 | 4 |
| MOVER_TREND_PULLBACK | 36 | 36 | 4.8445772375642004 | 3.0 | 1.614859079188067 | 30 | 5 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.2895927178836777 | 1.4234567927054065 | 0.9058941506952275 | 0 | 7 |
| TREND_PULLBACK_EMA | 3 | 3 | 1.8555364125122213 | 2.298302498569522 | 0.8861670971576497 | 0 | 2 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 4.165244277340512 | 3.457907869153715 | 0 | 0 | 0 | 1 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 8 | 1.7099338727948012 | 1.6000000000000048 | 0 | 0 | 0 | 5 | 0 | 3 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 1.471742543171118 | 1.488226059654638 | 4 | 3 | 2 | 3 | 0 | 0 |
| MEAN_REVERT | 1 | 0.2894880670431684 | 0.8779777737292587 | 1 | 1 | 1 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 7 | 2.5633412698412696 | 3.2456390674929794 | 6 | 4 | 2 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 36 | 6.380039203127342 | 3.966639917864473 | 5 | 3 | 2 | 31 | 8 | 0 |
| QUIET_COMPRESSION_BREAK | 10 | 3.5696912559938596 | 2.040424098446427 | 0 | 0 | 0 | 7 | 1 | 3 |
| TREND_PULLBACK_EMA | 3 | 3.480589022757695 | 2.825040128410914 | 0 | 0 | 0 | 2 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 2 | 2 | 100.0 | 0.0 | 100.0 | 0.0 | 3.4579 | 16770.44402551651 | 16771.55560040474 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 0.0 | 62.5 | 0.0 | 0.0 | -0.5442 | 8416.163215517998 | 8416.163308024406 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 71.4 | 28.6 | 71.4 | 0.0 | 0.4382 | 4847.029154062271 | 4847.568869113922 |
| MEAN_REVERT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 0.878 | 12106.736443042755 | 12107.005985021591 |
| MOVER_AVWAP_SCALP | 7 | 7 | 42.9 | 14.3 | 42.9 | 0.0 | 1.1217 | 10659.82312297821 | 10659.823188066483 |
| MOVER_TREND_PULLBACK | 36 | 36 | 33.3 | 38.9 | 33.3 | 0.0 | 0.3251 | 2011.3864960670471 | 2011.3865840435028 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 30.0 | 30.0 | 30.0 | 0.0 | 0.0326 | 10798.221220374107 | 10798.221244454384 |
| TREND_PULLBACK_EMA | 3 | 3 | 0.0 | 100.0 | 0.0 | 0.0 | -1.8541 | 3060.5355880260468 | 3060.535672903061 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 840 | 7 | 386 | 0.0 | 0.0 | None | None | 454 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1660 | 24 | 1398 | 0.0 | 100.0 | 3060.5355880260468 | 3060.535672903061 | 262 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `90`
- Gating Δ: `-8866`
- No-generation Δ: `-268792`
- Fast failures Δ: `-3`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.0846, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": -0.0846, "previous_win_rate": 20.0, "win_rate_delta": -20.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -0.8751, "current_avg_pnl": -0.5442, "current_win_rate": 0.0, "previous_avg_pnl": 0.3309, "previous_win_rate": 66.7, "win_rate_delta": -66.7}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 1.1584, "current_avg_pnl": 0.4382, "current_win_rate": 71.4, "previous_avg_pnl": -0.7202, "previous_win_rate": 0.0, "win_rate_delta": 71.4}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.5405, "current_avg_pnl": 1.1217, "current_win_rate": 42.9, "previous_avg_pnl": 0.5812, "previous_win_rate": 50.0, "win_rate_delta": -7.1}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.1307, "current_avg_pnl": 0.3251, "current_win_rate": 33.3, "previous_avg_pnl": 0.1944, "previous_win_rate": 35.1, "win_rate_delta": -1.8}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.128, "current_avg_pnl": 0.0326, "current_win_rate": 30.0, "previous_avg_pnl": 0.1606, "previous_win_rate": 27.3, "win_rate_delta": 2.7}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": -0.233, "current_avg_pnl": -1.8541, "current_win_rate": 0.0, "previous_avg_pnl": -1.6211, "previous_win_rate": 0.0, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -1, "geometry_changed_delta": 0, "geometry_preserved_delta": 186, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -1564.05, "median_terminal_delta_sec": -1566.48, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -1, "geometry_changed_delta": 0, "geometry_preserved_delta": -57, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 2180.93, "median_terminal_delta_sec": 2180.93, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **LIQUIDITY_SWEEP_REVERSAL**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
