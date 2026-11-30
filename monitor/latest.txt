# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: QUIET_COMPRESSION_BREAK
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `6` sec (warning=False)
- Latest performance record age: `1135` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 90 | 90 | 3 | 5 | active-low-quality (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 4810 | 4810 | 4216 | 11 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 53647 | 53675 | 6 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 52028 | 52028 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 51724 | 50739 | 1270 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 52070 | 51323 | 822 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 52628 | 52503 | 165 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 45099 | 45107 | 8 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 52156 | 52181 | 9 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 52195 | 50401 | 2583 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 56120 | 60774 | 679 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 53683 | 50946 | 5113 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 52233 | 52233 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 52034 | 52037 | 27 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 51703 | 51679 | 41 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 52992 | 52392 | 934 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 51264 | 51567 | 81 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 44004 | 42341 | 1905 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 44249 | 44111 | 188 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 53618 | 53624 | 21 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 45119 | 45138 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3158 | 3158 | 2604 | 10 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 642 | 642 | 196 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 14 | 14 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 9678 | 9678 | 8803 | 69 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 12 | 12 | 4 | 2 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 6713 | 6713 | 4846 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1927 | 1927 | 901 | 31 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 14405 | 14405 | 7802 | 280 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 125 | 125 | 106 | 6 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 146 | 146 | 33 | 5 | active-healthy (none) |
| RANGE_FADE | 0 | 0 | 2586 | 2586 | 1889 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 324 | 324 | 197 | 3 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 794 | 794 | 531 | 16 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 107 | 107 | 46 | 4 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=53675): breakout_not_found=28431, basic_filters_failed=15636, move_not_fresh=7433, breakout_stale=1629, retest_proximity_failed=485, volume_spike_missing=53, move_exhausted=5, ema_alignment_reject=3
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=52028): cls_disabled_merged_into_lsr=52028
- **EVAL::DIVERGENCE_CONTINUATION** (total=50739): cvd_divergence_failed=18298, h1_trend_not_aligned=15107, basic_filters_failed=13867, ema_alignment_reject=3037, retest_proximity_failed=292, missing_fvg_or_orderblock=138
- **EVAL::FAILED_AUCTION_RECLAIM** (total=51323): auction_not_detected=30899, basic_filters_failed=13350, reclaim_hold_failed=2954, tail_too_small=2114, regime_blocked=1961, rsi_reject=45
- **EVAL::FUNDING_EXTREME** (total=52503): funding_not_extreme=35448, basic_filters_failed=14049, ema_alignment_reject=1502, rsi_reject=642, missing_funding_rate=537, cvd_divergence_failed=161, momentum_reject=149, missing_fvg_or_orderblock=15
- **EVAL::LIQUIDATION_REVERSAL** (total=45107): cascade_threshold_not_met=30491, basic_filters_failed=13952, cvd_divergence_failed=353, rsi_reject=284, missing_fvg_or_orderblock=27
- **EVAL::MA_CROSS_TREND_SHIFT** (total=52181): no_ma_cross=37119, basic_filters_failed=13896, ma_cross_cooldown=596, ma_cross_htf_misaligned=570
- **EVAL::MEAN_REVERT** (total=50401): no_extension=40217, basic_filters_failed=10184
- **EVAL::MOVER_AVWAP_SCALP** (total=60774): no_avwap_tag=22571, no_mover_leg=17062, basic_filters_failed=15843, avwap_slope_against=2903, avwap_reclaim_no_volume=1333, no_avwap_reclaim=1037, anchor_too_recent=25
- **EVAL::MOVER_TREND_PULLBACK** (total=50946): mover_run_too_small=27997, basic_filters_failed=15743, no_reclaim=6183, no_pullback_tag=1023
- **EVAL::OPENING_RANGE_BREAKOUT** (total=52233): feature_disabled=52233
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=52037): regime_blocked=25649, breakout_not_found=20169, basic_filters_failed=4589, adx_reject=1559, ema_alignment_reject=71
- **EVAL::QUIET_COMPRESSION_BREAK** (total=51679): regime_blocked=28182, compression_not_detected=12791, basic_filters_failed=8740, breakout_not_detected=1837, volume_confirmation_failed=109, rsi_reject=19, missing_fvg_or_orderblock=1
- **EVAL::RANGE_FADE** (total=52392): no_range_edge=42203, basic_filters_failed=10189
- **EVAL::SR_FLIP_RETEST** (total=51567): flip_close_not_confirmed=31192, basic_filters_failed=13309, regime_blocked=1947, h1_break_not_confirmed=1819, retest_out_of_zone=1642, long_break_volume_thin=883, reclaim_hold_failed=457, ema_alignment_reject=138, wick_quality_failed=93, long_acceptance_not_held=56, whipsaw_flip=27, missing_fvg_or_orderblock=4
- **EVAL::STANDARD** (total=42341): momentum_reject=15032, basic_filters_failed=8562, adx_reject=6771, sweeps_not_detected=5976, ema_alignment_reject=3538, macd_reject=2150, htf_poi_unanchored=240, rsi_reject=38, invalid_sl_geometry=34
- **EVAL::TREND_PULLBACK** (total=44111): h1_trend_not_aligned=18826, ema_alignment_reject=6213, basic_filters_failed=6151, h1_pullback_not_confirmed=4514, ema_not_tested_prev=3532, no_ema_reclaim_close=1835, body_conviction_fail=1348, rsi_reject=998, prev_already_below_emas=256, no_prev_low_break=159, prev_already_above_emas=91, no_prev_high_break=86, momentum_flat=58, momentum_reject=22, ema21_not_tagged=16, missing_fvg_or_orderblock=6
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=53624): breakout_not_found=28320, basic_filters_failed=15632, move_not_fresh=6877, breakout_stale=2014, retest_proximity_failed=634, volume_spike_missing=116, move_exhausted=29, missing_fvg_or_orderblock=2
- **EVAL::WHALE_MOMENTUM** (total=45138): momentum_reject=33946, recent_ticks_insufficient=7578, basic_filters_failed=3614

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=3): execution:overextended=3
- **DIVERGENCE_CONTINUATION** (total=252): setup_compat:regime_VOLATILE_UNSUITABLE=217, execution:overextended=35
- **FAILED_AUCTION_RECLAIM** (total=1778): setup_compat:regime_STRONG_TREND=1189, execution:overextended=589
- **FUNDING_EXTREME_SIGNAL** (total=579): execution:trigger_not_confirmed=579
- **LIQUIDATION_REVERSAL** (total=14): execution:trigger_not_confirmed=14
- **LIQUIDITY_SWEEP_REVERSAL** (total=3376): setup_compat:regime_STRONG_TREND=1307, execution:overextended=1116, execution:trigger_not_confirmed=953
- **MA_CROSS_TREND_SHIFT** (total=7): setup_compat:regime_DIRTY_RANGE=4, execution:trigger_not_confirmed=2, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=5558): setup_compat:regime_STRONG_TREND=2854, setup_compat:regime_WEAK_TREND=2326, execution:overextended=378
- **MOVER_AVWAP_SCALP** (total=1030): execution:overextended=788, entry_quality=126, execution:trigger_not_confirmed=116
- **MOVER_TREND_PULLBACK** (total=6499): execution:overextended=3005, execution:trigger_not_confirmed=2509, entry_quality=985
- **POST_DISPLACEMENT_CONTINUATION** (total=10): execution:overextended=10
- **QUIET_COMPRESSION_BREAK** (total=24): execution:trigger_not_confirmed=24
- **RANGE_FADE** (total=2032): setup_compat:regime_STRONG_TREND=847, setup_compat:regime_WEAK_TREND=704, setup_compat:regime_VOLATILE_UNSUITABLE=237, execution:overextended=164, setup_compat:regime_BREAKOUT_EXPANSION=52, context_edge=28
- **TREND_PULLBACK_EMA** (total=619): setup_compat:regime_CLEAN_RANGE=325, setup_compat:regime_DIRTY_RANGE=157, entry_quality=79, setup_compat:regime_VOLATILE_UNSUITABLE=58
- **VOLUME_SURGE_BREAKOUT** (total=21): execution:overextended=21

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 102776 | 32.2% |
| TRENDING_UP | 79722 | 25.0% |
| TRENDING_DOWN | 75209 | 23.6% |
| QUIET | 46469 | 14.6% |
| VOLATILE | 14656 | 4.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **101**
- Average confidence gap to threshold: **10.88** (samples=101) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: LINKUSDT=18, AAVEUSDT=10, BCHUSDT=9, ASTERUSDT=7, SOLUSDT=6, XMRUSDT=6, ZECUSDT=5, UNIUSDT=4, BNBUSDT=4, LTCUSDT=4

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 7 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 10 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 121 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 9 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 57 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 146 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 21 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 14 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 26 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 112 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 36 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 212 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | filtered | min_confidence | 42 |
| MEAN_REVERT | kept | min_confidence_pass | 8 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 247 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 6 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 214 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1066 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 12 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 1937 |
| POST_DISPLACEMENT_CONTINUATION | filtered | min_confidence | 9 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 10 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 20 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 16 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 40 |
| SR_FLIP_RETEST | filtered | min_confidence | 76 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 7 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 31 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 82 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 41 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 11 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 7 | 52.91 | 65.00 | 12.09 | 21.20 | 18.03 | 20.00 | 4.21 | 19.80 |
| BREAKDOWN_SHORT | kept | 10 | 75.91 | 65.00 | -10.91 | 20.35 | 18.29 | 20.00 | 4.40 | 2.46 |
| DIVERGENCE_CONTINUATION | filtered | 130 | 56.89 | 64.96 | 8.07 | 20.49 | 19.41 | 18.67 | 1.82 | 11.36 |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.24 | 65.00 | -5.24 | 20.91 | 19.68 | 18.43 | 2.47 | 2.90 |
| FAILED_AUCTION_RECLAIM | filtered | 167 | 50.77 | 64.14 | 13.37 | 20.70 | 18.83 | 20.00 | 2.75 | 9.56 |
| FAILED_AUCTION_RECLAIM | kept | 14 | 68.69 | 65.00 | -3.69 | 20.92 | 19.38 | 20.00 | 4.00 | 2.04 |
| FUNDING_EXTREME_SIGNAL | filtered | 26 | 55.33 | 61.77 | 6.44 | 19.46 | 13.93 | 17.36 | 4.15 | 3.38 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 67.70 | 65.00 | -2.70 | 20.00 | 14.00 | 18.80 | 3.00 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 148 | 56.81 | 64.89 | 8.08 | 21.25 | 18.84 | 17.43 | 2.16 | 13.15 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 212 | 69.75 | 65.00 | -4.75 | 21.03 | 18.53 | 18.13 | 1.98 | 0.34 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 69.20 | 65.00 | -4.20 | 18.40 | 19.55 | 15.80 | 0.00 | 1.55 |
| MEAN_REVERT | filtered | 42 | 58.43 | 64.88 | 6.45 | 23.23 | 17.70 | 16.50 | 0.00 | 8.11 |
| MEAN_REVERT | kept | 8 | 70.08 | 65.00 | -5.08 | 20.31 | 14.15 | 16.52 | 0.00 | 1.50 |
| MOVER_AVWAP_SCALP | filtered | 256 | 50.10 | 63.54 | 13.44 | 20.05 | 16.77 | 15.80 | 5.07 | 18.30 |
| MOVER_AVWAP_SCALP | kept | 214 | 77.42 | 65.00 | -12.42 | 20.04 | 15.44 | 15.80 | 4.68 | 5.45 |
| MOVER_TREND_PULLBACK | filtered | 1078 | 54.64 | 63.82 | 9.18 | 19.99 | 18.16 | 15.80 | 4.16 | 18.52 |
| MOVER_TREND_PULLBACK | kept | 1937 | 75.30 | 65.00 | -10.30 | 20.21 | 18.48 | 15.80 | 4.11 | 2.19 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 53.40 | 61.00 | 7.60 | 20.44 | 20.00 | 17.20 | 3.50 | 14.40 |
| POST_DISPLACEMENT_CONTINUATION | kept | 10 | 76.86 | 65.00 | -11.86 | 20.62 | 20.00 | 17.17 | 3.75 | 1.76 |
| QUIET_COMPRESSION_BREAK | filtered | 36 | 54.27 | 64.86 | 10.59 | 19.53 | 19.61 | 20.00 | 0.00 | 10.68 |
| QUIET_COMPRESSION_BREAK | kept | 40 | 69.53 | 65.00 | -4.53 | 21.21 | 16.23 | 20.00 | 0.00 | 1.33 |
| SR_FLIP_RETEST | filtered | 76 | 60.00 | 64.00 | 4.00 | 23.10 | 20.00 | 16.01 | 2.24 | 10.56 |
| SR_FLIP_RETEST | kept | 7 | 72.53 | 65.00 | -7.53 | 19.96 | 20.00 | 15.89 | 2.64 | -0.43 |
| TREND_PULLBACK_EMA | filtered | 31 | 56.48 | 64.39 | 7.91 | 20.90 | 20.00 | 18.56 | 4.40 | 22.31 |
| TREND_PULLBACK_EMA | kept | 82 | 79.35 | 65.00 | -14.35 | 20.43 | 19.87 | 17.23 | 5.01 | 0.30 |
| VOLUME_SURGE_BREAKOUT | filtered | 41 | 57.82 | 63.46 | 5.64 | 20.59 | 17.15 | 20.00 | 3.68 | 8.41 |
| VOLUME_SURGE_BREAKOUT | kept | 11 | 72.93 | 65.00 | -7.93 | 19.10 | 17.76 | 20.00 | 4.41 | 3.48 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 7 | 52.91 | 18.14 | 14.00 | 12.00 | 11.86 | 2.50 | 10.00 | 4.21 |
| BREAKDOWN_SHORT | kept | 10 | 75.91 | 18.60 | 17.20 | 12.60 | 12.50 | 5.00 | 8.07 | 4.40 |
| DIVERGENCE_CONTINUATION | filtered | 130 | 56.89 | 20.08 | 14.92 | 5.68 | 12.82 | 5.04 | 7.89 | 1.82 |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.24 | 24.58 | 14.32 | 4.47 | 12.74 | 6.00 | 9.32 | 2.47 |
| FAILED_AUCTION_RECLAIM | filtered | 167 | 50.77 | 21.61 | 15.80 | 5.95 | 12.74 | 6.07 | 5.49 | 2.75 |
| FAILED_AUCTION_RECLAIM | kept | 14 | 68.69 | 23.29 | 15.43 | 5.36 | 12.71 | 7.50 | 3.73 | 4.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 26 | 55.33 | 24.08 | 14.85 | 4.73 | 12.08 | 7.71 | 3.23 | 4.15 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 67.70 | 25.00 | 18.00 | 9.00 | 12.00 | 5.00 | 0.70 | 3.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 148 | 56.81 | 23.26 | 14.46 | 6.53 | 12.74 | 5.80 | 5.01 | 2.16 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 212 | 69.75 | 23.24 | 14.60 | 5.70 | 12.51 | 5.64 | 6.57 | 1.98 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 69.20 | 17.00 | 14.00 | 10.50 | 14.00 | 7.25 | 8.00 | 0.00 |
| MEAN_REVERT | filtered | 42 | 58.43 | 17.00 | 14.76 | 15.00 | 12.17 | 5.00 | 2.62 | 0.00 |
| MEAN_REVERT | kept | 8 | 70.08 | 21.00 | 14.50 | 12.38 | 13.00 | 5.00 | 5.70 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 256 | 50.10 | 18.95 | 18.08 | 9.33 | 13.65 | 6.16 | 6.69 | 5.07 |
| MOVER_AVWAP_SCALP | kept | 214 | 77.42 | 19.77 | 18.36 | 11.47 | 13.79 | 7.09 | 8.56 | 4.68 |
| MOVER_TREND_PULLBACK | filtered | 1078 | 54.64 | 17.89 | 18.08 | 7.82 | 12.70 | 6.18 | 9.22 | 4.16 |
| MOVER_TREND_PULLBACK | kept | 1937 | 75.30 | 19.38 | 18.02 | 7.74 | 12.87 | 6.63 | 9.18 | 4.11 |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 53.40 | 2.00 | 18.00 | 15.00 | 14.00 | 10.00 | 5.30 | 3.50 |
| POST_DISPLACEMENT_CONTINUATION | kept | 10 | 76.86 | 17.80 | 18.00 | 15.00 | 14.00 | 6.20 | 5.37 | 3.75 |
| QUIET_COMPRESSION_BREAK | filtered | 36 | 54.27 | 18.33 | 16.22 | 11.17 | 14.08 | 5.51 | 5.38 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 40 | 69.53 | 17.40 | 17.80 | 10.12 | 12.88 | 5.88 | 7.08 | 0.00 |
| SR_FLIP_RETEST | filtered | 76 | 60.00 | 23.42 | 18.00 | 4.62 | 12.22 | 5.28 | 4.78 | 2.24 |
| SR_FLIP_RETEST | kept | 7 | 72.53 | 25.00 | 18.00 | 3.00 | 14.43 | 5.00 | 4.89 | 2.64 |
| TREND_PULLBACK_EMA | filtered | 31 | 56.48 | 20.35 | 18.00 | 7.50 | 12.45 | 7.26 | 8.82 | 4.40 |
| TREND_PULLBACK_EMA | kept | 82 | 79.35 | 18.68 | 18.00 | 7.52 | 14.04 | 8.34 | 8.76 | 5.01 |
| VOLUME_SURGE_BREAKOUT | filtered | 41 | 57.82 | 17.00 | 17.41 | 13.76 | 13.71 | 4.82 | 5.73 | 3.68 |
| VOLUME_SURGE_BREAKOUT | kept | 11 | 72.93 | 16.45 | 15.45 | 14.18 | 14.55 | 5.27 | 8.82 | 4.41 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 7 | 52.91 | 0.00 | 0.00 | 8.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.00** |
| BREAKDOWN_SHORT | kept | 10 | 75.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.36 | **0.36** |
| DIVERGENCE_CONTINUATION | filtered | 130 | 56.89 | 0.00 | 0.00 | 0.37 | 0.00 | 1.22 | 0.00 | 0.00 | 0.00 | **1.59** |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.24 | 0.00 | 0.00 | 2.16 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.16** |
| FAILED_AUCTION_RECLAIM | filtered | 167 | 50.77 | 0.00 | 0.00 | 0.65 | 0.00 | 1.08 | 0.00 | 0.00 | 0.00 | **1.73** |
| FAILED_AUCTION_RECLAIM | kept | 14 | 68.69 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 26 | 55.33 | 0.00 | 0.00 | 2.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.03** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 67.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 148 | 56.81 | 0.00 | 0.00 | 1.01 | 0.00 | 4.44 | 0.00 | 0.00 | 0.00 | **5.45** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 212 | 69.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | **0.34** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 69.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 42 | 58.43 | 0.00 | 0.00 | 0.00 | 0.00 | 8.11 | 0.00 | 0.00 | 0.00 | **8.11** |
| MEAN_REVERT | kept | 8 | 70.08 | 0.00 | 0.00 | 0.00 | 0.00 | 1.50 | 0.00 | 0.00 | 0.00 | **1.50** |
| MOVER_AVWAP_SCALP | filtered | 256 | 50.10 | 0.00 | 0.00 | 1.69 | 0.00 | 0.71 | 0.07 | 0.00 | 1.42 | **3.89** |
| MOVER_AVWAP_SCALP | kept | 214 | 77.42 | 0.00 | 0.00 | 2.08 | 0.00 | 1.13 | 0.09 | 0.00 | 0.02 | **3.32** |
| MOVER_TREND_PULLBACK | filtered | 1078 | 54.64 | 2.12 | 0.00 | 2.90 | 0.00 | 0.27 | 0.02 | 0.00 | 0.00 | **5.31** |
| MOVER_TREND_PULLBACK | kept | 1937 | 75.30 | 0.16 | 0.00 | 1.24 | 0.00 | 0.06 | 0.01 | 0.00 | 0.00 | **1.47** |
| POST_DISPLACEMENT_CONTINUATION | filtered | 9 | 53.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| POST_DISPLACEMENT_CONTINUATION | kept | 10 | 76.86 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 36 | 54.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.24 | 0.00 | 0.00 | 0.60 | **0.84** |
| QUIET_COMPRESSION_BREAK | kept | 40 | 69.53 | 0.00 | 0.00 | 0.00 | 0.00 | 2.58 | 0.00 | 0.00 | 0.00 | **2.58** |
| SR_FLIP_RETEST | filtered | 76 | 60.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.89 | **1.89** |
| SR_FLIP_RETEST | kept | 7 | 72.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 31 | 56.48 | 0.00 | 0.00 | 3.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.23** |
| TREND_PULLBACK_EMA | kept | 82 | 79.35 | 0.00 | 0.00 | 0.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.62** |
| VOLUME_SURGE_BREAKOUT | filtered | 41 | 57.82 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 1.27 | **6.07** |
| VOLUME_SURGE_BREAKOUT | kept | 11 | 72.93 | 0.00 | 0.00 | 1.16 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.16** |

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
- Outcomes recorded: **211890 held of 1083431 seen** across 21 strategies; 4790 cells past the sample floor; **2643 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 49947 | 583/49364/0 | 43% | -0.20 | OVERLAP/QUIET/COMPRESSED/BTC_RISING/MAJOR (+1.19R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 27497 | 186/27311/0 | 44% | -0.18 | ASIA/MARKUP/EXPANDED/BTC_NEUTRAL/MAJOR (+1.30R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 17370 | 294/17076/0 | 47% | -0.11 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.86R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 16413 | 244/16169/0 | 39% | -0.27 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.69R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 15490 | 85/15405/0 | 40% | -0.29 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 13435 | 188/13247/0 | 39% | -0.40 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10181 | 521/9660/0 | 45% | -0.11 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.96R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8659 | 0/0/8659 | 42% | -0.12 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+1.58R) | OVERLAP/MARKDOWN/EXPANDED/BTC_FALLING (-0.95R) |
| SHADOW_RANGE_FADE | 8238 | 0/0/8238 | 35% | -0.15 | ASIA/MARKDOWN/NORMAL/BTC_FALLING (+0.73R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SR_FLIP_RETEST | 8228 | 39/8189/0 | 47% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.68R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_FUNDING_FADE | 7906 | 0/0/7906 | 35% | -0.40 | ASIA/MARKDOWN/CASCADE/BTC_FALLING (+0.04R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6435 | 85/6350/0 | 38% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5259 | 4/5255/0 | 33% | -0.41 | ASIA/MARKDOWN/COMPRESSED/BTC_FALLING (+0.95R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 4813 | 0/4813/0 | 34% | -0.25 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4506 | 4/4502/0 | 47% | -0.28 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3575 | 6/3569/0 | 51% | +0.24 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.78R) |
| SHADOW_CASCADE_REVERSAL | 1917 | 0/0/1917 | 51% | -0.10 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (+0.18R) | LONDON/MARKDOWN/CASCADE/BTC_FALLING (-0.79R) |
| BREAKDOWN_SHORT | 935 | 92/843/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OVERLAP/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.11R) |
| LIQUIDATION_REVERSAL | 596 | 0/596/0 | 33% | -0.31 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 292 | 46/246/0 | 46% | -0.14 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 198 | 14/184/0 | 66% | +0.34 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.78R (n=47, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 546 | 28% / -0.53R | 546 | 52% / -0.10R | +0.43 | **ATR** |
| TREND_PULLBACK_EMA | 1636 | 39% / -0.36R | 1636 | 50% / -0.09R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2190 | 44% / -0.35R | 2190 | 56% / -0.12R | +0.23 | **ATR** |
| LIQUIDATION_REVERSAL | 41 | 24% / -0.63R | 41 | 41% / -0.41R | +0.23 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 34 | 74% / +0.23R | 34 | 74% / +0.07R | -0.17 | **FIXED** |
| SR_FLIP_RETEST | 938 | 47% / -0.26R | 938 | 52% / -0.13R | +0.13 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 277 | 38% / -0.14R | 277 | 49% / -0.03R | +0.12 | **ATR** |
| MA_CROSS_TREND_SHIFT | 94 | 49% / -0.11R | 94 | 53% / -0.00R | +0.11 | **ATR** |
| MOVER_TREND_PULLBACK | 9555 | 47% / -0.15R | 9555 | 53% / -0.04R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3179 | 47% / -0.13R | 3179 | 53% / -0.03R | +0.10 | **ATR** |
| WHALE_MOMENTUM | 492 | 47% / -0.29R | 492 | 49% / -0.19R | +0.10 | **ATR** |
| FAILED_AUCTION_RECLAIM | 1870 | 42% / -0.21R | 1870 | 44% / -0.12R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2362 | 47% / -0.13R | 2362 | 52% / -0.06R | +0.07 | **ATR** |
| BREAKDOWN_SHORT | 71 | 41% / -0.15R | 71 | 45% / -0.09R | +0.07 | **ATR** |
| RANGE_FADE | 205 | 43% / +0.05R | 205 | 50% / +0.09R | +0.04 | **ATR** |
| MEAN_REVERT | 584 | 45% / -0.18R | 584 | 44% / -0.19R | -0.00 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 1841 | 49% / -0.08R | 1841 | 49% / -0.08R | +0.00 | **ATR** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 12646 | 27% | -0.21R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3179 | 51% | -0.02R | 249 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 175 | 49% | -0.03R | 81 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2074 | 33% / -0.15R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2516 | 39% / -0.14R | +0.86 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 3798 | 37% / -0.14R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 11675 | 36% / -0.13R | +0.40 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2716 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 177 | 34% / -0.38R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1789 | 37% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1583 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 414 | 34% / -0.15R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 662 | 31% / -0.31R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 478 | 48% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 121 | 45% / +0.19R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 146 | 45% / +0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 801 | 36% / -0.24R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 142 | 32% / +0.08R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 54 | 37% / -0.59R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 53 | 55% / +0.42R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 345/6) (sustained 345 cycles)
- **ALERT** `range_fade_emission` — 1311 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.24R over n=3569, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 131/6) (sustained 131 cycles)
- **ALERT** `tuned_variants` — 325 non-stamps — atr_arm_uncomputable=325 (seen=7447 stamped=919 skipped=6203) (streak 243/6) (sustained 243 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 44 fed / 0 quiet / 0 never delivered of 44 subscribed; 148454120 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 25 arms current, none stalled; covering 2131/2131 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 7m ago | 0 |
| atr_trail_live_arms | ok | 49 arms current, none stalled; covering 1130/1130 signals (100%) | 0 |
| auto_dispatch | ok | 102 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=102. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 8/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 59496.00 | 0 |
| candle_coverage | ok | 89/89 symbols with ≥20 15m candles, 89/89 updated within 45m [fresh=89; 78 Tier-1 futures + 12 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 2843 dup bars, 0 undedupable; ws 0 out-of-order, 479 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 65 cohorts, 22 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +40 / upstream +8 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1605/1624 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 6 promoted today, nothing refused | 0 |
| dark_resolution | violating | 3 of 110 open dark rows are not being advanced (worst: ERAUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 48/120) | 48 |
| dark_sar_arms | ok | no open arms; covering 1600/1619 signals (99%) | 0 |
| depth_feed | ok | 44/44 books fresh (stale 0, never 0, thin 0); 25619089 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 78 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.53R (bound 0.3) (streak 345/6) | 345 |
| emission_controller | ok | last cycle 1059s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=487, MOVER_AVWAP_SCALP=473, MOVER_TREND_PULLBACK=4584, RANGE_FADE=235, TREND_PULLBACK_EMA=221), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 8300 evaluated, 2878 suppressed, 5282 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,330 reads/day of 50,000 [engine 1,308, signing 22]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 5280 sealed bars over 44 symbols; 2572 incomplete, 1 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +16 / upstream +123 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 118211 frozen value(s) avoided; 602875 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6350 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +3 / upstream +123 | 0 |
| mover_admission_metadata | ok | 958 symbols known, 249 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 12 held, 12 with scan counts, 9 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 8 locked / 8 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2313 rows held, 4034135 evicted (sampled: execution:trigger_not_confirmed 290/1399630, execution:overextended 290/1223154, setup_compat:regime_STRONG_TREND 290/717854) | 0 |
| price_action_lane | ok | 729974 evaluated, 971 emitted; layer1 971 stamped / 0 blind; cooldown=95991, delta_opposed=80668, no_footprint=252038, no_opposing_target=1717, no_sweep=225718, rr_below_floor=72871 | 0 |
| promoted_pair_integrity | ok | 12/12 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 1311 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.24R over n=3569, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 131/6) | 131 |
| range_fade_path | ok | output +2 / upstream +123 | 0 |
| sar_alignment_crosscheck | ok | 770/24287 disagreed (3.2%) | 0 |
| sar_exit_shadow | ok | output +10 / upstream +123 | 0 |
| sar_hold_arm | ok | 1836 held arms settled, 165 unscored, 47 still walking (40 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 1/72 unfetchable (1%); top cause: located bar does not contain the stamp; symbols: ROBOUSDT | 0 |
| sar_live_arms | ok | 48 arms current, none stalled; covering 1130/1130 signals (100%) | 0 |
| sar_refresh_budget | ok | 4 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 6 resolved, 65 still mid-window | 0 |
| scan_cycle | ok | last 242.81s, worst 329.05s over 9170 lifetime cycles; lifetime 373 over 60s, 91 over 120s; recent 7/4 warn/kill breaches in 20/20 cycles; heartbeat age 43.82s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 235604 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 60s ago (210.58s to run, worst 210.58s), 1381 overrun(s) of 7037 cycles, TTL 900s; slowest user_positions=40.1s, dark_promotion=13.9s, exchange_positions=6.95s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=437, gate reads=0, withheld=437) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +40 / upstream +123 | 0 |
| structural_snap | ok | 5999/5999 measured, 49 blind, 0 levels moved (refusals: redetect_cooldown=1413) | 0 |
| structural_veto_lane | ok | 2334 stamped; 0 with no readable level book, 35 with clear air ahead, 1788 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +123 / upstream +8 | 0 |
| tuned_variants | violating | 325 non-stamps — atr_arm_uncomputable=325 (seen=7447 stamped=919 skipped=6203) (streak 243/6) | 243 |
| unlock_shorts | ok | 14 open, 48 scheduled, calendar 2.8h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1481745`
- `Path funnel` emissions: `39`
- `Regime distribution` emissions: `39`
- `QUIET_SCALP_BLOCK` events: `101`
- `confidence_gate` events: `4652`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **128**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_aggtrade | 122 | 13014 | 49128 | 63627 | 0 |
| futures_depth | 4 | 9100 | 15108 | 39269 | 0 |
| futures_liq | 2 | 4414 | 4414 | 5143 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=232134] state[populated=232134] buckets[many=232134] sources[none] quality[none]
- funding_rate: presence[absent=19919, present=212215] state[empty=19919, populated=212215] buckets[few=212215, none=19919] sources[none] quality[none]
- liquidation_clusters: presence[absent=111715, present=120419] state[empty=111715, populated=120419] buckets[few=99750, none=111715, some=20669] sources[none] quality[none]
- oi_snapshot: presence[absent=19916, present=212218] state[empty=19916, populated=212218] buckets[few=537, many=208769, none=19916, some=2912] sources[none] quality[none]
- order_book: presence[absent=83403, present=148731] state[populated=148731, unavailable=83403] buckets[few=148731, none=83403] sources[book_ticker=148731, unavailable=83403] quality[none=83403, top_of_book_only=148731]
- orderblocks: presence[absent=232134] state[empty=232134] buckets[none=232134] sources[measured_dark=232134] quality[none]
- recent_ticks: presence[present=232134] state[populated=232134] buckets[many=232134] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.765187978744507` sec
- Median create→first breach: `5136.338018536568` sec
- Median create→terminal: `5136.815486550331` sec
- Median first breach→terminal: `7.414817810058594e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 2, "pct": 3.4}, "under_180s": {"count": 3, "pct": 5.2}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 1.503768011093015 | 2.2640753356040895 | 0.9177337880331096 | 0 | 3 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 1.0236230869578977 | 1.1652518263956841 | 0.878456539410998 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 1.4646461751844075 | 1.6369047619047616 | 0.8709128709128733 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 1.3089071250959239 | 1.3341874757558398 | 0.9587190765148599 | 0 | 6 |
| MOVER_AVWAP_SCALP | 1 | 1 | 1.4014435678046326 | 1.6213974474474484 | 0.8643430208989861 | 0 | 1 |
| MOVER_TREND_PULLBACK | 34 | 34 | 4.004838474584998 | 3.0 | 1.4064224195208013 | 29 | 5 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 1.1168563728854068 | 1.2702249008726336 | 0.877585131594464 | 0 | 4 |
| SR_FLIP_RETEST | 1 | 1 | 2.020341129619566 | 3.0 | 0.6734470432065219 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3.6594923735455467 | 2.9453015427770013 | 0 | 0 | 0 | 2 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 2.351331572751283 | 1.5354338349931618 | 0 | 0 | 0 | 1 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 5 | 2.2174588345875357 | 2.197112546495568 | 1 | 0 | 0 | 0 | 0 | 4 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 2.258016516628227 | 2.036306654306899 | 4 | 0 | 0 | 2 | 0 | 1 |
| MOVER_AVWAP_SCALP | 1 | 1.6892461733597004 | 2.1021653839539107 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 34 | 5.957582531713992 | 4.064694020682117 | 5 | 2 | 0 | 29 | 4 | 0 |
| QUIET_COMPRESSION_BREAK | 6 | 3.3222226844543736 | 1.6752845593281007 | 0 | 0 | 0 | 4 | 0 | 2 |
| SR_FLIP_RETEST | 1 | 5.411461162411727 | 5.411461162411727 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 33.3 | 66.7 | 33.3 | 0.0 | -0.3464 | 5292.265027046204 | 5292.265134096146 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0236 | 10503.294142961502 | 10503.294224023819 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 20.0 | 40.0 | 20.0 | 0.0 | 1.2845 | 5858.5806620121 | 5858.580682992935 |
| LIQUIDITY_SWEEP_REVERSAL | 7 | 7 | 0.0 | 85.7 | 0.0 | 0.0 | -1.0918 | 4051.369724035263 | 4051.3698081970215 |
| MOVER_AVWAP_SCALP | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.4014 | 8644.18623995781 | 8644.186293840408 |
| MOVER_TREND_PULLBACK | 34 | 34 | 32.4 | 41.2 | 32.4 | 0.0 | 0.1145 | 3155.1226720809937 | 3156.090062022209 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 50.0 | 33.3 | 50.0 | 0.0 | 0.9574 | 47634.73566710949 | 47635.96729362011 |
| SR_FLIP_RETEST | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 7487.517215013504 | 7487.5172798633575 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 324 | 3 | 197 | 0.0 | 0.0 | 7487.517215013504 | 7487.5172798633575 | 127 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 794 | 16 | 531 | 0.0 | 0.0 | None | None | 263 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-46`
- Gating Δ: `-20316`
- No-generation Δ: `-800201`
- Fast failures Δ: `0`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 2.5299, "current_avg_pnl": -0.3464, "current_win_rate": 33.3, "previous_avg_pnl": -2.8763, "previous_win_rate": 0.0, "win_rate_delta": 33.3}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -0.2025, "current_avg_pnl": -1.0236, "current_win_rate": 0.0, "previous_avg_pnl": -0.8211, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 1.5566, "current_avg_pnl": 1.2845, "current_win_rate": 20.0, "previous_avg_pnl": -0.2721, "previous_win_rate": 16.7, "win_rate_delta": 3.3}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -2.2329, "current_avg_pnl": -1.0918, "current_win_rate": 0.0, "previous_avg_pnl": 1.1411, "previous_win_rate": 16.7, "win_rate_delta": -16.7}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.0976, "current_avg_pnl": 0.1145, "current_win_rate": 32.4, "previous_avg_pnl": 0.2121, "previous_win_rate": 30.0, "win_rate_delta": 2.4}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.7283, "current_avg_pnl": 0.9574, "current_win_rate": 50.0, "previous_avg_pnl": 0.2291, "previous_win_rate": 50.0, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -4, "geometry_changed_delta": 0, "geometry_preserved_delta": -673, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 7330.27, "median_terminal_delta_sec": 7330.27, "sl_rate_delta": -100.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -6, "geometry_changed_delta": 0, "geometry_preserved_delta": -201, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **QUIET_COMPRESSION_BREAK**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
