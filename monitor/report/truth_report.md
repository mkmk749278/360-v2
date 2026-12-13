# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, DIVERGENCE_CONTINUATION
- Top promising signals/paths: MOVER_AVWAP_SCALP, FAILED_AUCTION_RECLAIM
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `1220` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 164 | 164 | 65 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 8035 | 8035 | 6979 | 16 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 77406 | 77422 | 2 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 77129 | 77129 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 76817 | 74863 | 2250 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 77161 | 76201 | 1021 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 77399 | 77254 | 183 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 70604 | 70614 | 5 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 77230 | 77265 | 7 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 77276 | 75474 | 2796 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 80299 | 83513 | 697 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::MOVER_TREND_PULLBACK | 77427 | 72809 | 7447 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 77054 | 77054 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 77135 | 77149 | 10 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 76778 | 76581 | 232 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 78278 | 76332 | 2405 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 76392 | 76602 | 126 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 69789 | 67920 | 2053 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 69977 | 69641 | 398 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 77379 | 77388 | 14 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 70622 | 70622 | 31 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3450 | 3450 | 2493 | 18 | active-healthy (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 1153 | 1153 | 376 | 3 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 17 | 17 | 8 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 13241 | 13241 | 12672 | 35 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 11 | 11 | 5 | 1 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 8791 | 8791 | 6645 | 3 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1992 | 1992 | 626 | 49 | active-healthy (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 24704 | 24704 | 14431 | 237 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 58 | 58 | 40 | 1 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 919 | 919 | 493 | 34 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 5592 | 5592 | 4511 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 684 | 684 | 381 | 9 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1836 | 1836 | 1516 | 26 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 143 | 143 | 29 | 2 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 6186 | 6186 | 356 | 2 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=77422): breakout_not_found=36566, basic_filters_failed=29457, move_not_fresh=7740, breakout_stale=3161, retest_proximity_failed=379, volume_spike_missing=112, move_exhausted=7
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=77129): cls_disabled_merged_into_lsr=77129
- **EVAL::DIVERGENCE_CONTINUATION** (total=74863): cvd_divergence_failed=28931, basic_filters_failed=28252, h1_trend_not_aligned=12415, ema_alignment_reject=4502, retest_proximity_failed=497, missing_fvg_or_orderblock=263, cvd_insufficient=3
- **EVAL::FAILED_AUCTION_RECLAIM** (total=76201): auction_not_detected=39144, basic_filters_failed=27580, reclaim_hold_failed=5015, tail_too_small=2281, regime_blocked=2160, rsi_reject=21
- **EVAL::FUNDING_EXTREME** (total=77254): funding_not_extreme=45677, basic_filters_failed=28233, ema_alignment_reject=1560, rsi_reject=1232, cvd_divergence_failed=253, momentum_reject=251, missing_fvg_or_orderblock=24, missing_funding_rate=24
- **EVAL::LIQUIDATION_REVERSAL** (total=70614): cascade_threshold_not_met=42289, basic_filters_failed=27947, cvd_divergence_failed=195, rsi_reject=171, missing_fvg_or_orderblock=8, volume_spike_missing=4
- **EVAL::MA_CROSS_TREND_SHIFT** (total=77265): no_ma_cross=46437, basic_filters_failed=28287, ma_cross_htf_misaligned=1493, ma_cross_cooldown=1048
- **EVAL::MEAN_REVERT** (total=75474): no_extension=58158, basic_filters_failed=17316
- **EVAL::MOVER_AVWAP_SCALP** (total=83513): basic_filters_failed=29713, no_mover_leg=25656, no_avwap_tag=20175, avwap_slope_against=5285, avwap_reclaim_no_volume=1576, no_avwap_reclaim=1105, anchor_too_recent=3
- **EVAL::MOVER_TREND_PULLBACK** (total=72809): mover_run_too_small=32411, basic_filters_failed=29583, no_reclaim=9265, no_pullback_tag=1550
- **EVAL::OPENING_RANGE_BREAKOUT** (total=77054): feature_disabled=77054
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=77149): regime_blocked=43455, breakout_not_found=18835, basic_filters_failed=11583, adx_reject=3220, ema_alignment_reject=56
- **EVAL::QUIET_COMPRESSION_BREAK** (total=76581): regime_blocked=35733, compression_not_detected=18244, basic_filters_failed=15974, breakout_not_detected=5985, volume_confirmation_failed=626, missing_fvg_or_orderblock=10, rsi_reject=9
- **EVAL::RANGE_FADE** (total=76332): no_range_edge=59009, basic_filters_failed=17323
- **EVAL::SR_FLIP_RETEST** (total=76602): flip_close_not_confirmed=40114, basic_filters_failed=27530, retest_out_of_zone=2211, regime_blocked=2145, long_break_volume_thin=1911, h1_break_not_confirmed=1356, reclaim_hold_failed=865, ema_alignment_reject=188, long_acceptance_not_held=104, wick_quality_failed=100, whipsaw_flip=60, missing_fvg_or_orderblock=18
- **EVAL::STANDARD** (total=67920): momentum_reject=24794, adx_reject=15392, basic_filters_failed=13192, sweeps_not_detected=6958, macd_reject=3548, ema_alignment_reject=3384, htf_poi_unanchored=495, rsi_reject=70, invalid_sl_geometry=57, mtf_reject=30
- **EVAL::TREND_PULLBACK** (total=69641): h1_trend_not_aligned=19327, basic_filters_failed=17154, ema_alignment_reject=11217, h1_pullback_not_confirmed=6655, no_ema_reclaim_close=4535, ema_not_tested_prev=4254, body_conviction_fail=2562, rsi_reject=2431, prev_already_below_emas=473, prev_already_above_emas=327, no_prev_low_break=234, no_prev_high_break=230, momentum_flat=112, ema21_not_tagged=60, momentum_reject=39, missing_fvg_or_orderblock=31
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=77388): breakout_not_found=36293, basic_filters_failed=29454, move_not_fresh=7917, breakout_stale=2796, retest_proximity_failed=771, volume_spike_missing=146, move_exhausted=7, missing_fvg_or_orderblock=4
- **EVAL::WHALE_MOMENTUM** (total=70622): momentum_reject=58523, recent_ticks_insufficient=8346, basic_filters_failed=3753

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=45): context_floor=45
- **DIVERGENCE_CONTINUATION** (total=537): setup_compat:regime_VOLATILE_UNSUITABLE=537
- **FAILED_AUCTION_RECLAIM** (total=1086): setup_compat:regime_STRONG_TREND=554, execution:overextended=531, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **FUNDING_EXTREME_SIGNAL** (total=852): execution:trigger_not_confirmed=852
- **LIQUIDATION_REVERSAL** (total=17): execution:trigger_not_confirmed=17
- **LIQUIDITY_SWEEP_REVERSAL** (total=3688): execution:trigger_not_confirmed=1310, execution:overextended=1216, setup_compat:regime_STRONG_TREND=1162
- **MA_CROSS_TREND_SHIFT** (total=8): setup_compat:regime_DIRTY_RANGE=4, execution:trigger_not_confirmed=2, setup_compat:regime_CLEAN_RANGE=2
- **MEAN_REVERT** (total=6716): setup_compat:regime_STRONG_TREND=2938, setup_compat:regime_WEAK_TREND=2830, execution:overextended=930, entry_quality=18
- **MOVER_AVWAP_SCALP** (total=1333): execution:overextended=987, entry_quality=193, execution:trigger_not_confirmed=153
- **MOVER_TREND_PULLBACK** (total=11944): execution:trigger_not_confirmed=6389, execution:overextended=4076, entry_quality=1479
- **QUIET_COMPRESSION_BREAK** (total=74): execution:trigger_not_confirmed=74
- **RANGE_FADE** (total=3171): setup_compat:regime_WEAK_TREND=1492, setup_compat:regime_STRONG_TREND=1028, setup_compat:regime_VOLATILE_UNSUITABLE=486, execution:overextended=158, setup_compat:regime_BREAKOUT_EXPANSION=7
- **TREND_PULLBACK_EMA** (total=1400): setup_compat:regime_CLEAN_RANGE=870, setup_compat:regime_DIRTY_RANGE=419, entry_quality=60, setup_compat:regime_VOLATILE_UNSUITABLE=51
- **VOLUME_SURGE_BREAKOUT** (total=19): execution:overextended=19
- **WHALE_MOMENTUM** (total=5445): execution:trigger_not_confirmed=5340, context_floor=105

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 165703 | 34.3% |
| QUIET | 112355 | 23.3% |
| TRENDING_UP | 95960 | 19.9% |
| TRENDING_DOWN | 87280 | 18.1% |
| VOLATILE | 21334 | 4.4% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **246**
- Average confidence gap to threshold: **17.14** (samples=246) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BTCUSDT=93, TRXUSDT=19, INJUSDT=18, ETHUSDT=16, XRPUSDT=13, ENAUSDT=11, HYPEUSDT=8, DOGEUSDT=6, ADAUSDT=6, AAVEUSDT=6

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 15 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 358 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 95 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 275 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 31 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 56 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 83 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 3 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 5 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 2 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 15 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 14 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 91 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 10 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 307 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 7 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 450 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1145 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 4 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2668 |
| POST_DISPLACEMENT_CONTINUATION | filtered | min_confidence | 17 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 1 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 83 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 72 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 155 |
| SR_FLIP_RETEST | filtered | min_confidence | 77 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 40 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 71 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 4 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 107 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 69 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 15 |
| WHALE_MOMENTUM | filtered | min_confidence | 224 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 99 |
| WHALE_MOMENTUM | kept | min_confidence_pass | 6 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 15 | 76.98 | 65.00 | -11.98 | 19.03 | 17.27 | 20.00 | 4.60 | 2.80 |
| DIVERGENCE_CONTINUATION | filtered | 358 | 51.88 | 62.87 | 10.99 | 20.57 | 19.75 | 18.46 | 2.61 | 17.10 |
| DIVERGENCE_CONTINUATION | kept | 95 | 71.98 | 65.00 | -6.98 | 20.56 | 19.86 | 17.15 | 1.99 | -0.19 |
| FAILED_AUCTION_RECLAIM | filtered | 306 | 43.26 | 64.57 | 21.31 | 20.27 | 19.30 | 20.00 | 2.02 | 14.31 |
| FAILED_AUCTION_RECLAIM | kept | 56 | 71.02 | 65.00 | -6.02 | 20.89 | 18.77 | 20.00 | 2.96 | 0.63 |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 49.45 | 63.47 | 14.02 | 20.13 | 16.70 | 17.00 | 2.40 | 7.75 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.96 | 65.00 | -2.96 | 18.46 | 16.36 | 17.00 | 3.00 | 2.42 |
| LIQUIDATION_REVERSAL | filtered | 2 | 56.50 | 10.00 | -46.50 | 20.95 | 8.00 | 16.75 | 5.00 | 10.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 29 | 54.23 | 65.00 | 10.77 | 21.64 | 18.14 | 17.18 | 1.76 | 15.64 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 91 | 70.21 | 65.00 | -5.21 | 21.35 | 18.95 | 17.42 | 1.96 | -0.03 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 65.95 | 65.00 | -0.95 | 22.45 | 18.70 | 15.80 | 0.00 | 7.20 |
| MEAN_REVERT | kept | 10 | 69.92 | 65.00 | -4.92 | 20.98 | 18.92 | 14.26 | 0.00 | 0.16 |
| MOVER_AVWAP_SCALP | filtered | 317 | 54.20 | 64.20 | 10.00 | 20.44 | 15.64 | 15.80 | 4.30 | 16.60 |
| MOVER_AVWAP_SCALP | kept | 450 | 79.75 | 65.00 | -14.75 | 20.55 | 15.90 | 15.80 | 4.25 | 2.64 |
| MOVER_TREND_PULLBACK | filtered | 1149 | 57.02 | 64.51 | 7.49 | 20.24 | 18.58 | 15.80 | 4.26 | 13.94 |
| MOVER_TREND_PULLBACK | kept | 2668 | 76.82 | 65.00 | -11.82 | 19.92 | 18.66 | 15.80 | 4.27 | 1.36 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 17 | 59.60 | 62.41 | 2.81 | 21.85 | 20.00 | 18.60 | 4.50 | 6.80 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 85.20 | 65.00 | -20.20 | 21.20 | 20.00 | 20.00 | 4.50 | 0.00 |
| QUIET_COMPRESSION_BREAK | filtered | 155 | 52.83 | 64.87 | 12.04 | 20.85 | 19.08 | 20.00 | 0.00 | 6.99 |
| QUIET_COMPRESSION_BREAK | kept | 155 | 74.51 | 65.00 | -9.51 | 21.61 | 19.71 | 20.00 | 0.00 | 1.01 |
| SR_FLIP_RETEST | filtered | 77 | 56.74 | 64.53 | 7.79 | 19.84 | 20.00 | 15.25 | 2.05 | 11.17 |
| SR_FLIP_RETEST | kept | 40 | 70.08 | 65.00 | -5.08 | 20.45 | 20.00 | 16.61 | 1.80 | 1.12 |
| TREND_PULLBACK_EMA | filtered | 75 | 59.24 | 64.33 | 5.09 | 20.59 | 19.46 | 17.91 | 4.99 | 12.79 |
| TREND_PULLBACK_EMA | kept | 107 | 76.87 | 65.00 | -11.87 | 20.72 | 19.62 | 17.62 | 5.14 | 2.99 |
| VOLUME_SURGE_BREAKOUT | filtered | 69 | 50.80 | 64.13 | 13.33 | 20.13 | 18.75 | 20.00 | 4.28 | 23.35 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.40 | 65.00 | -13.40 | 18.25 | 19.41 | 20.00 | 5.13 | 5.02 |
| WHALE_MOMENTUM | filtered | 323 | 51.56 | 64.86 | 13.30 | 23.56 | 14.94 | 17.00 | 0.00 | 12.33 |
| WHALE_MOMENTUM | kept | 6 | 68.45 | 65.00 | -3.45 | 22.88 | 15.00 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 15 | 76.98 | 16.53 | 18.00 | 12.20 | 13.80 | 5.00 | 9.65 | 4.60 |
| DIVERGENCE_CONTINUATION | filtered | 358 | 51.88 | 22.90 | 13.42 | 4.15 | 13.90 | 5.51 | 7.92 | 2.61 |
| DIVERGENCE_CONTINUATION | kept | 95 | 71.98 | 22.14 | 16.21 | 5.81 | 12.68 | 5.39 | 8.74 | 1.99 |
| FAILED_AUCTION_RECLAIM | filtered | 306 | 43.26 | 21.05 | 16.44 | 5.36 | 14.15 | 6.14 | 4.98 | 2.02 |
| FAILED_AUCTION_RECLAIM | kept | 56 | 71.02 | 23.82 | 15.50 | 4.88 | 14.71 | 5.12 | 4.67 | 2.96 |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 49.45 | 21.74 | 8.47 | 5.20 | 13.99 | 7.52 | 7.31 | 2.40 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.96 | 23.40 | 12.00 | 5.40 | 11.00 | 8.20 | 7.40 | 3.00 |
| LIQUIDATION_REVERSAL | filtered | 2 | 56.50 | 25.00 | 13.00 | 13.50 | 8.00 | 5.00 | 4.50 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 29 | 54.23 | 23.07 | 14.14 | 7.03 | 12.55 | 6.47 | 4.87 | 1.76 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 91 | 70.21 | 23.79 | 14.44 | 5.04 | 12.54 | 6.20 | 6.25 | 1.96 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 65.95 | 25.00 | 14.00 | 7.50 | 14.00 | 5.00 | 7.65 | 0.00 |
| MEAN_REVERT | kept | 10 | 69.92 | 21.00 | 14.40 | 9.60 | 13.00 | 5.00 | 7.10 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 317 | 54.20 | 17.76 | 18.01 | 12.17 | 13.91 | 6.74 | 6.95 | 4.30 |
| MOVER_AVWAP_SCALP | kept | 450 | 79.75 | 19.82 | 18.04 | 12.89 | 14.08 | 7.02 | 7.51 | 4.25 |
| MOVER_TREND_PULLBACK | filtered | 1149 | 57.02 | 18.00 | 18.08 | 7.75 | 12.88 | 6.14 | 8.82 | 4.26 |
| MOVER_TREND_PULLBACK | kept | 2668 | 76.82 | 19.54 | 18.02 | 7.94 | 13.32 | 6.95 | 9.26 | 4.27 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 17 | 59.60 | 2.00 | 18.00 | 15.00 | 14.00 | 5.00 | 8.00 | 4.50 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 85.20 | 17.00 | 18.00 | 15.00 | 14.00 | 9.00 | 7.70 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 155 | 52.83 | 17.52 | 16.14 | 11.34 | 13.97 | 7.78 | 4.88 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 155 | 74.51 | 17.93 | 17.95 | 11.98 | 14.01 | 5.72 | 8.64 | 0.00 |
| SR_FLIP_RETEST | filtered | 77 | 56.74 | 21.62 | 18.00 | 4.09 | 12.22 | 5.00 | 4.92 | 2.05 |
| SR_FLIP_RETEST | kept | 40 | 70.08 | 20.60 | 15.75 | 5.62 | 13.65 | 5.08 | 8.78 | 1.80 |
| TREND_PULLBACK_EMA | filtered | 75 | 59.24 | 18.43 | 18.00 | 7.62 | 14.68 | 6.00 | 8.80 | 4.99 |
| TREND_PULLBACK_EMA | kept | 107 | 76.87 | 18.89 | 18.00 | 8.05 | 14.53 | 6.89 | 9.19 | 5.14 |
| VOLUME_SURGE_BREAKOUT | filtered | 69 | 50.80 | 18.86 | 14.58 | 12.43 | 12.71 | 4.71 | 8.76 | 4.28 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.40 | 22.87 | 14.27 | 14.40 | 14.00 | 3.67 | 9.09 | 5.13 |
| WHALE_MOMENTUM | filtered | 323 | 51.56 | 20.44 | 14.25 | 7.07 | 13.43 | 6.41 | 6.94 | 0.00 |
| WHALE_MOMENTUM | kept | 6 | 68.45 | 25.00 | 11.33 | 9.00 | 15.50 | 8.17 | 9.45 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 15 | 76.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 358 | 51.88 | 0.00 | 0.00 | 2.37 | 0.00 | 0.30 | 0.00 | 0.00 | 0.00 | **2.67** |
| DIVERGENCE_CONTINUATION | kept | 95 | 71.98 | 0.00 | 0.00 | 0.30 | 0.00 | 0.13 | 0.00 | 0.00 | 0.00 | **0.43** |
| FAILED_AUCTION_RECLAIM | filtered | 306 | 43.26 | 0.00 | 0.00 | 0.64 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | **0.98** |
| FAILED_AUCTION_RECLAIM | kept | 56 | 71.02 | 0.00 | 0.00 | 0.29 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.29** |
| FUNDING_EXTREME_SIGNAL | filtered | 86 | 49.45 | 0.00 | 0.00 | 3.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.96** |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 67.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDATION_REVERSAL | filtered | 2 | 56.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 29 | 54.23 | 0.00 | 0.00 | 0.72 | 0.00 | 9.43 | 0.00 | 0.00 | 0.00 | **10.15** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 91 | 70.21 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 65.95 | 0.00 | 0.00 | 0.00 | 0.00 | 3.60 | 0.00 | 0.00 | 0.00 | **3.60** |
| MEAN_REVERT | kept | 10 | 69.92 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 317 | 54.20 | 0.41 | 0.00 | 0.00 | 0.00 | 3.83 | 0.06 | 0.00 | 1.34 | **5.64** |
| MOVER_AVWAP_SCALP | kept | 450 | 79.75 | 0.03 | 0.00 | 0.01 | 0.00 | 0.26 | 0.00 | 0.00 | 0.46 | **0.76** |
| MOVER_TREND_PULLBACK | filtered | 1149 | 57.02 | 0.00 | 0.00 | 1.98 | 0.00 | 0.42 | 0.00 | 0.00 | 0.03 | **2.43** |
| MOVER_TREND_PULLBACK | kept | 2668 | 76.82 | 0.00 | 0.00 | 0.77 | 0.00 | 0.23 | 0.00 | 0.00 | 0.00 | **1.00** |
| POST_DISPLACEMENT_CONTINUATION | filtered | 17 | 59.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 85.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 155 | 52.83 | 0.00 | 0.00 | 0.25 | 0.00 | 0.22 | 0.00 | 0.00 | 1.93 | **2.40** |
| QUIET_COMPRESSION_BREAK | kept | 155 | 74.51 | 0.00 | 0.00 | 0.00 | 0.00 | 0.92 | 0.00 | 0.00 | 0.00 | **0.92** |
| SR_FLIP_RETEST | filtered | 77 | 56.74 | 0.00 | 0.00 | 0.94 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.94** |
| SR_FLIP_RETEST | kept | 40 | 70.08 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 75 | 59.24 | 0.00 | 0.00 | 2.90 | 0.00 | 0.29 | 0.00 | 0.00 | 0.00 | **3.19** |
| TREND_PULLBACK_EMA | kept | 107 | 76.87 | 0.00 | 0.00 | 1.70 | 0.00 | 1.93 | 0.00 | 0.00 | 0.00 | **3.63** |
| VOLUME_SURGE_BREAKOUT | filtered | 69 | 50.80 | 0.00 | 0.00 | 0.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.70** |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| WHALE_MOMENTUM | filtered | 323 | 51.56 | 0.00 | 0.00 | 0.00 | 0.00 | 2.44 | 0.00 | 0.00 | 0.00 | **2.44** |
| WHALE_MOMENTUM | kept | 6 | 68.45 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **228996 held of 1245839 seen** across 21 strategies; 5179 cells past the sample floor; **2903 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51690 | 667/51023/0 | 46% | -0.12 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28979 | 237/28742/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 19161 | 327/18834/0 | 46% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | NY/MARKUP/CASCADE/BTC_NEUTRAL (-1.19R) |
| FAILED_AUCTION_RECLAIM | 18007 | 398/17609/0 | 40% | -0.23 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16746 | 100/16646/0 | 40% | -0.27 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15798 | 225/15573/0 | 42% | -0.32 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10803 | 640/10163/0 | 48% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8997 | 0/0/8997 | 41% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.95R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SR_FLIP_RETEST | 8907 | 43/8864/0 | 48% | -0.26 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8665 | 0/0/8665 | 36% | -0.15 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.48R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8510 | 0/0/8510 | 36% | -0.38 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.11R) | ASIA/MARKDOWN/NORMAL/BTC_FALLING (-0.93R) |
| MEAN_REVERT | 6832 | 95/6737/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 6008 | 12/5996/0 | 33% | -0.40 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| WHALE_MOMENTUM | 5739 | 8/5731/0 | 46% | -0.26 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 5501 | 0/5501/0 | 34% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| RANGE_FADE | 3892 | 6/3886/0 | 48% | +0.13 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2175 | 0/0/2175 | 50% | -0.12 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1388 | 140/1248/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 622 | 0/622/0 | 32% | -0.35 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 336 | 58/278/0 | 43% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 240 | 18/222/0 | 56% | +0.23 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | ASIA/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-0.36R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 660 | 30% / -0.50R | 660 | 52% / -0.09R | +0.41 | **ATR** |
| LIQUIDATION_REVERSAL | 45 | 24% / -0.66R | 45 | 44% / -0.38R | +0.28 | **ATR** |
| TREND_PULLBACK_EMA | 1848 | 39% / -0.35R | 1848 | 51% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2722 | 46% / -0.31R | 2722 | 59% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 38 | 71% / +0.23R | 38 | 71% / +0.07R | -0.15 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 331 | 36% / -0.18R | 331 | 47% / -0.03R | +0.15 | **ATR** |
| SR_FLIP_RETEST | 1083 | 48% / -0.26R | 1083 | 53% / -0.12R | +0.13 | **ATR** |
| MA_CROSS_TREND_SHIFT | 109 | 47% / -0.12R | 109 | 52% / -0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 695 | 48% / -0.27R | 695 | 51% / -0.16R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 122 | 42% / -0.13R | 122 | 47% / -0.02R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3533 | 48% / -0.13R | 3533 | 54% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10145 | 50% / -0.10R | 10145 | 56% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2206 | 42% / -0.19R | 2206 | 44% / -0.12R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2746 | 48% / -0.12R | 2746 | 53% / -0.05R | +0.06 | **ATR** |
| RANGE_FADE | 232 | 43% / -0.01R | 232 | 49% / +0.05R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1990 | 49% / -0.07R | 1990 | 50% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 645 | 46% / -0.17R | 645 | 45% / -0.18R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13158 | 28% | -0.19R | 315 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3533 | 52% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 210 | 47% | -0.04R | 90 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2358 | 34% / -0.15R | +0.91 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3138 | 40% / -0.11R | +0.90 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4222 | 37% / -0.14R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12257 | 38% / -0.03R | +0.51 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3127 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 238 | 33% / -0.33R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1924 | 37% / -0.12R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1882 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 499 | 34% / -0.12R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 801 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 524 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 198 | 43% / +0.09R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 170 | 44% / +0.00R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 920 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 163 | 33% / +0.19R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 60 | 35% / -0.62R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 61 | 51% / +0.29R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `dark_resolution` — 3 of 124 open dark rows are not being advanced (worst: BABYUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 148/120) (sustained 148 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.68R (bound 0.3) (streak 358/6) (sustained 358 cycles)
- **ALERT** `range_fade_emission` — 5922 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.13R over n=3886, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 230/6) (sustained 230 cycles)
- **ALERT** `tuned_variants` — 569 non-stamps — atr_arm_uncomputable=569 (seen=7849 stamped=850 skipped=6430) (streak 314/6) (sustained 314 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 44 fed / 0 quiet / 0 never delivered of 44 subscribed; 114080954 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 38 arms current, none stalled; covering 2140/2140 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 66h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 78 arms current, none stalled; covering 1148/1148 signals (100%) | 0 |
| auto_dispatch | ok | 111 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=111. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 234/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 47921.20 | 0 |
| candle_coverage | ok | 82/82 symbols with ≥20 15m candles, 82/82 updated within 45m [fresh=82; 73 Tier-1 futures + 9 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 397 dup bars, 0 undedupable; ws 0 out-of-order, 250 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 38 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +17 / upstream +24 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1459/1478 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 6 promoted today, nothing refused | 0 |
| dark_resolution | violating | 3 of 124 open dark rows are not being advanced (worst: BABYUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 148/120) | 148 |
| dark_sar_arms | ok | no open arms; covering 1459/1478 signals (99%) | 0 |
| depth_feed | ok | 44/44 books fresh (stale 0, never 0, thin 0); 32033849 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.68R (bound 0.3) (streak 358/6) | 358 |
| emission_controller | ok | last cycle 1156s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=628, MOVER_AVWAP_SCALP=316, MOVER_TREND_PULLBACK=4266, RANGE_FADE=601, TREND_PULLBACK_EMA=189), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=130. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,315 reads/day of 50,000 [engine 1,315, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 5280 sealed bars over 44 symbols; 1461 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +7 / upstream +350 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 149955 frozen value(s) avoided; 1175839 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6737 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +53 / upstream +350 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 9 held, 9 with scan counts, 8 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 11 locked / 11 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2511 rows held, 4367610 evicted (sampled: execution:trigger_not_confirmed 334/1521123, execution:overextended 334/1324317, setup_compat:regime_STRONG_TREND 334/778500) | 0 |
| price_action_lane | ok | 796391 evaluated, 1020 emitted; layer1 1020 stamped / 0 blind; cooldown=115157, delta_opposed=72207, no_footprint=291371, no_opposing_target=523, no_sweep=247209, rr_below_floor=68904 | 0 |
| promoted_pair_integrity | ok | 9/9 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 5922 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.13R over n=3886, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 230/6) | 230 |
| range_fade_path | ok | output +42 / upstream +350 | 0 |
| sar_alignment_crosscheck | ok | 688/21377 disagreed (3.2%) | 0 |
| sar_exit_shadow | ok | output +6 / upstream +350 | 0 |
| sar_hold_arm | ok | 1806 held arms settled, 194 unscored, 77 still walking (59 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 8/70 unfetchable (11%); top cause: gap or duplicate bar in the 15m window; symbols: 1000000MOGUSDT, ARKUSDT, GIGGLEUSDT, ICNTUSDT, TNSRUSDT | 0 |
| sar_live_arms | ok | 77 arms current, none stalled; covering 1146/1146 signals (100%) | 0 |
| sar_refresh_budget | ok | 2 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 470 records await one (62 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 10.89s, worst 166.54s over 10167 lifetime cycles; lifetime 295 over 60s, 22 over 120s (plus 1/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 0.28s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 307929 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 6s ago (61.45s to run, worst 203.56s), 1714 overrun(s) of 7189 cycles, TTL 900s; slowest trail_governor=17.62s, data_intake=10.48s, tickers=9.98s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +1 / upstream +0 | 0 |
| strategy_edge | ok | output +76 / upstream +350 | 0 |
| structural_snap | ok | 6000/6000 measured, 46 blind, 0 levels moved (refusals: redetect_cooldown=1309) | 0 |
| structural_veto_lane | ok | 2103 stamped; 0 with no readable level book, 80 with clear air ahead, 1547 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +350 / upstream +24 | 0 |
| tuned_variants | violating | 569 non-stamps — atr_arm_uncomputable=569 (seen=7849 stamped=850 skipped=6430) (streak 314/6) | 314 |
| unlock_shorts | ok | 17 open, 44 scheduled, calendar 18.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2197908`
- `Path funnel` emissions: `63`
- `Regime distribution` emissions: `63`
- `QUIET_SCALP_BLOCK` events: `246`
- `confidence_gate` events: `6679`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **19**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_aggtrade | 11 | 7674 | 25959 | 42246 | 0 |
| futures_depth | 2 | 4555 | 4555 | 44452 | 0 |
| futures_liq | 6 | 5411 | 6164 | 6957 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=330270] state[populated=330270] buckets[few=9, many=330260, some=1] sources[none] quality[none]
- funding_rate: presence[absent=10778, present=319492] state[empty=10778, populated=319492] buckets[few=319492, none=10778] sources[none] quality[none]
- liquidation_clusters: presence[absent=195690, present=134580] state[empty=195690, populated=134580] buckets[few=107918, none=195690, some=26662] sources[none] quality[none]
- oi_snapshot: presence[absent=10778, present=319492] state[empty=10778, populated=319492] buckets[few=207, many=317521, none=10778, some=1764] sources[none] quality[none]
- order_book: presence[absent=102079, present=228191] state[populated=228191, unavailable=102079] buckets[few=228191, none=102079] sources[book_ticker=228191, unavailable=102079] quality[none=102079, top_of_book_only=228191]
- orderblocks: presence[absent=330270] state[empty=330270] buckets[none=330270] sources[measured_dark=330270] quality[none]
- recent_ticks: presence[present=330270] state[populated=330270] buckets[many=330270] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.553042888641357` sec
- Median create→first breach: `4930.647063970566` sec
- Median create→terminal: `4930.6471610069275` sec
- Median first breach→terminal: `9.107589721679688e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 2.9}, "under_180s": {"count": 3, "pct": 4.3}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 2, "pct": 2.9}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 1.4}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.076220655610892 | 2.494025132988977 | 0.43151957106426186 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 5 | 5 | 0.7999999999999942 | 0.9966708322523296 | 0.8677829710236072 | 0 | 5 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 0.8183859747118275 | 1.0945105052639337 | 0.8448763701909173 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 1.070185838240555 | 1.2553870710295294 | 0.8524747967675874 | 0 | 3 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 2.0902196755855353 | 2.735030474840544 | 0.7642399946959999 | 0 | 1 |
| MOVER_AVWAP_SCALP | 4 | 4 | 1.9961640439762602 | 2.4941698265227537 | 0.8733007508952793 | 0 | 4 |
| MOVER_TREND_PULLBACK | 34 | 34 | 3.5645198941381278 | 3.0 | 1.2576434052638983 | 26 | 7 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 0.888346832776037 | 1.5139826422372227 | 0.5867615704386945 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 11 | 11 | 0.9165288723195011 | 1.0656183553379783 | 0.8947540926037401 | 0 | 10 |
| SR_FLIP_RETEST | 1 | 1 | 1.3801897498985514 | 3.0 | 0.4600632499661838 | 0 | 1 |
| TREND_PULLBACK_EMA | 2 | 2 | 1.6210944414173762 | 1.8899984180969671 | 0.8676889490966785 | 0 | 2 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 5.936319481921211 | 5.936319481921211 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 5 | 1.303803180204877 | 1.2000000000000068 | 0 | 0 | 0 | 4 | 1 | 1 |
| FAILED_AUCTION_RECLAIM | 6 | 1.7388221549263638 | 1.5419233658903067 | 0 | 0 | 0 | 4 | 1 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 1.964669869549257 | 1.605278762937195 | 0 | 0 | 0 | 3 | 0 | 0 |
| MA_CROSS_TREND_SHIFT | 1 | 8.385308385308395 | 3.135405574429975 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 4 | 2.1931619100796214 | 3.037398739737315 | 3 | 2 | 0 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 34 | 4.969715383589206 | 3.991844999999999 | 8 | 4 | 1 | 26 | 3 | 0 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1.9479267116682815 | 1.9479267116682815 | 0 | 0 | 0 | 0 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 11 | 2.3602476943733044 | 1.6606656828124133 | 0 | 0 | 0 | 8 | 2 | 3 |
| SR_FLIP_RETEST | 1 | 3.326659479439389 | 3.326659479439389 | 0 | 0 | 0 | 0 | 0 | 1 |
| TREND_PULLBACK_EMA | 2 | 2.8288626852929943 | 2.431641662126058 | 0 | 0 | 0 | 2 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.494 | 262.5320842266083 | 262.53210520744324 |
| DIVERGENCE_CONTINUATION | 5 | 5 | 20.0 | 60.0 | 20.0 | 0.0 | -0.0846 | 6236.095731973648 | 6236.095756053925 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 66.7 | 33.3 | 66.7 | 0.0 | 0.3309 | 14589.25165450573 | 14590.70329451561 |
| LIQUIDITY_SWEEP_REVERSAL | 3 | 3 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0576 | 13015.276522159576 | 13015.276609182358 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.0902 | 36129.84352707863 | 36129.843576192856 |
| MOVER_AVWAP_SCALP | 4 | 4 | 50.0 | 25.0 | 50.0 | 0.0 | 1.1219 | 7220.9746425151825 | 7224.990319013596 |
| MOVER_TREND_PULLBACK | 34 | 34 | 41.2 | 44.1 | 41.2 | 0.0 | 0.5589 | 2370.600585579872 | 2370.600686073303 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 1.9479 | 4870.793401002884 | 4874.564857006073 |
| QUIET_COMPRESSION_BREAK | 11 | 11 | 27.3 | 27.3 | 27.3 | 0.0 | 0.1606 | 34435.73964095116 | 34435.73970794678 |
| SR_FLIP_RETEST | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 4.8307 | 1564.0537328720093 | 1566.480679988861 |
| TREND_PULLBACK_EMA | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -1.6211 | 879.6023470163345 | 879.602415561676 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 684 | 9 | 381 | 0.0 | 0.0 | 1564.0537328720093 | 1566.480679988861 | 303 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1836 | 26 | 1516 | 0.0 | 100.0 | 879.6023470163345 | 879.602415561676 | 320 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `32`
- Gating Δ: `3134`
- No-generation Δ: `186964`
- Fast failures Δ: `2`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.712, "current_avg_pnl": -0.0846, "current_win_rate": 20.0, "previous_avg_pnl": -0.7966, "previous_win_rate": 0.0, "win_rate_delta": 20.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.8541, "current_avg_pnl": 0.3309, "current_win_rate": 66.7, "previous_avg_pnl": -0.5232, "previous_win_rate": 20.0, "win_rate_delta": 46.7}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 1.9424, "current_avg_pnl": -1.0576, "current_win_rate": 0.0, "previous_avg_pnl": -3.0, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 1.5923, "current_avg_pnl": 1.1219, "current_win_rate": 50.0, "previous_avg_pnl": -0.4704, "previous_win_rate": 0.0, "win_rate_delta": 50.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.4749, "current_avg_pnl": 0.5589, "current_win_rate": 41.2, "previous_avg_pnl": 0.084, "previous_win_rate": 30.6, "win_rate_delta": 10.6}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.4128, "current_avg_pnl": 0.1606, "current_win_rate": 27.3, "previous_avg_pnl": -0.2522, "previous_win_rate": 20.0, "win_rate_delta": 7.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 4, "geometry_changed_delta": 0, "geometry_preserved_delta": -8, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 1564.05, "median_terminal_delta_sec": 1566.48, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 3, "geometry_changed_delta": 0, "geometry_preserved_delta": 96, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 879.6, "median_terminal_delta_sec": 879.6, "sl_rate_delta": 100.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **MOVER_AVWAP_SCALP**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
