# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, TREND_PULLBACK_EMA, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `2` sec (warning=False)
- Latest performance record age: `2639` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 30 | 30 | 20 | 4 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 8009 | 8009 | 7606 | 14 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 61335 | 61369 | 7 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 68014 | 68014 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 67514 | 65299 | 2701 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 68059 | 67160 | 996 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 67443 | 67364 | 106 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 57152 | 57171 | 5 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 68163 | 68214 | 8 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 68229 | 65905 | 3241 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 64862 | 71068 | 734 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 61386 | 58398 | 6391 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 67067 | 67067 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 68019 | 68038 | 16 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 67475 | 67369 | 138 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 69152 | 68100 | 1484 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 67070 | 67353 | 86 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 56738 | 54761 | 2248 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 57018 | 56738 | 406 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 61291 | 61320 | 9 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 57182 | 57212 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2272 | 2272 | 1574 | 15 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 274 | 274 | 101 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 20 | 20 | 20 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 9774 | 9774 | 9591 | 16 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 11 | 11 | 6 | 3 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 6668 | 6668 | 5392 | 4 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1738 | 1738 | 756 | 35 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 15565 | 15565 | 9177 | 168 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 36 | 36 | 33 | 3 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 454 | 454 | 303 | 34 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3269 | 3269 | 2805 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 245 | 245 | 196 | 1 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1954 | 1954 | 1719 | 31 | active-low-quality (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 29 | 29 | 2 | 5 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=61369): breakout_not_found=34961, basic_filters_failed=18717, move_not_fresh=4827, breakout_stale=2134, retest_proximity_failed=576, volume_spike_missing=115, move_exhausted=17, missing_fvg_or_orderblock=14, rsi_reject=8
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=68014): cls_disabled_merged_into_lsr=68014
- **EVAL::DIVERGENCE_CONTINUATION** (total=65299): cvd_divergence_failed=23823, basic_filters_failed=18210, h1_trend_not_aligned=17445, ema_alignment_reject=4895, retest_proximity_failed=584, missing_fvg_or_orderblock=342
- **EVAL::FAILED_AUCTION_RECLAIM** (total=67160): auction_not_detected=41681, basic_filters_failed=17965, reclaim_hold_failed=2696, tail_too_small=2436, regime_blocked=2381, rsi_reject=1
- **EVAL::FUNDING_EXTREME** (total=67364): funding_not_extreme=45933, basic_filters_failed=16639, missing_funding_rate=3295, ema_alignment_reject=1073, rsi_reject=283, cvd_divergence_failed=95, momentum_reject=43, missing_fvg_or_orderblock=3
- **EVAL::LIQUIDATION_REVERSAL** (total=57171): cascade_threshold_not_met=38972, basic_filters_failed=17884, rsi_reject=153, cvd_divergence_failed=151, missing_fvg_or_orderblock=9, volume_spike_missing=2
- **EVAL::MA_CROSS_TREND_SHIFT** (total=68214): no_ma_cross=48649, basic_filters_failed=18231, ma_cross_cooldown=711, ma_cross_htf_misaligned=623
- **EVAL::MEAN_REVERT** (total=65905): no_extension=55051, basic_filters_failed=10854
- **EVAL::MOVER_AVWAP_SCALP** (total=71068): no_avwap_tag=20534, no_mover_leg=20263, basic_filters_failed=18997, avwap_slope_against=8382, avwap_reclaim_no_volume=1805, no_avwap_reclaim=1066, anchor_too_recent=21
- **EVAL::MOVER_TREND_PULLBACK** (total=58398): mover_run_too_small=31420, basic_filters_failed=18868, no_reclaim=7105, no_pullback_tag=1005
- **EVAL::OPENING_RANGE_BREAKOUT** (total=67067): feature_disabled=67067
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=68038): regime_blocked=39802, breakout_not_found=18395, basic_filters_failed=6333, adx_reject=3436, ema_alignment_reject=72
- **EVAL::QUIET_COMPRESSION_BREAK** (total=67369): regime_blocked=30417, compression_not_detected=18426, basic_filters_failed=11620, breakout_not_detected=6416, volume_confirmation_failed=487, missing_fvg_or_orderblock=2, rsi_reject=1
- **EVAL::RANGE_FADE** (total=68100): no_range_edge=57238, basic_filters_failed=10862
- **EVAL::SR_FLIP_RETEST** (total=67353): flip_close_not_confirmed=42296, basic_filters_failed=17937, regime_blocked=2352, long_break_volume_thin=1933, retest_out_of_zone=1256, h1_break_not_confirmed=797, reclaim_hold_failed=494, long_acceptance_not_held=177, ema_alignment_reject=61, wick_quality_failed=41, missing_fvg_or_orderblock=5, whipsaw_flip=4
- **EVAL::STANDARD** (total=54761): momentum_reject=19016, adx_reject=16832, basic_filters_failed=6567, sweeps_not_detected=5396, macd_reject=3439, ema_alignment_reject=2974, htf_poi_unanchored=463, rsi_reject=42, invalid_sl_geometry=32
- **EVAL::TREND_PULLBACK** (total=56738): h1_trend_not_aligned=20537, basic_filters_failed=9963, ema_alignment_reject=9174, h1_pullback_not_confirmed=4618, no_ema_reclaim_close=3610, ema_not_tested_prev=3111, body_conviction_fail=2471, rsi_reject=1756, prev_already_above_emas=411, prev_already_below_emas=342, no_prev_high_break=325, no_prev_low_break=205, momentum_flat=83, ema21_not_tagged=56, momentum_reject=38, missing_fvg_or_orderblock=38
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=61320): breakout_not_found=31495, basic_filters_failed=18713, move_not_fresh=7886, breakout_stale=2648, retest_proximity_failed=488, volume_spike_missing=86, move_exhausted=3, missing_fvg_or_orderblock=1
- **EVAL::WHALE_MOMENTUM** (total=57212): momentum_reject=47614, recent_ticks_insufficient=7775, basic_filters_failed=1823

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=7): execution:overextended=7
- **DIVERGENCE_CONTINUATION** (total=277): setup_compat:regime_VOLATILE_UNSUITABLE=270, setup_compat:regime_BREAKOUT_EXPANSION=7
- **FAILED_AUCTION_RECLAIM** (total=1020): setup_compat:regime_STRONG_TREND=645, execution:overextended=375
- **FUNDING_EXTREME_SIGNAL** (total=211): execution:trigger_not_confirmed=211
- **LIQUIDATION_REVERSAL** (total=20): execution:trigger_not_confirmed=20
- **LIQUIDITY_SWEEP_REVERSAL** (total=2800): setup_compat:regime_STRONG_TREND=994, execution:trigger_not_confirmed=981, execution:overextended=825
- **MA_CROSS_TREND_SHIFT** (total=9): execution:trigger_not_confirmed=3, setup_compat:regime_VOLATILE_UNSUITABLE=2, execution:overextended=2, setup_compat:regime_CLEAN_RANGE=1, setup_compat:regime_DIRTY_RANGE=1
- **MEAN_REVERT** (total=5321): setup_compat:regime_WEAK_TREND=2561, setup_compat:regime_STRONG_TREND=2315, execution:overextended=389, entry_quality=56
- **MOVER_AVWAP_SCALP** (total=981): execution:overextended=559, execution:trigger_not_confirmed=268, entry_quality=154
- **MOVER_TREND_PULLBACK** (total=7918): execution:trigger_not_confirmed=4350, execution:overextended=2523, entry_quality=1045
- **RANGE_FADE** (total=2479): setup_compat:regime_STRONG_TREND=1020, setup_compat:regime_WEAK_TREND=730, setup_compat:regime_VOLATILE_UNSUITABLE=387, execution:overextended=327, setup_compat:regime_BREAKOUT_EXPANSION=15
- **TREND_PULLBACK_EMA** (total=1691): setup_compat:regime_CLEAN_RANGE=1190, setup_compat:regime_DIRTY_RANGE=311, setup_compat:regime_VOLATILE_UNSUITABLE=134, entry_quality=56

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 93795 | 28.2% |
| QUIET | 93044 | 28.0% |
| TRENDING_UP | 74295 | 22.4% |
| TRENDING_DOWN | 52341 | 15.8% |
| VOLATILE | 18615 | 5.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **113**
- Average confidence gap to threshold: **11.32** (samples=113) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: AAVEUSDT=24, BTCUSDT=13, QNTUSDT=7, LINKUSDT=6, NEARUSDT=6, 1000PEPEUSDT=6, ETHFIUSDT=6, SOLUSDT=5, AVAXUSDT=5, APTUSDT=5

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 4 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 78 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 7 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 84 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 167 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 24 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 166 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 27 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 2 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 26 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 9 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 35 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 3 |
| MEAN_REVERT | filtered | min_confidence | 34 |
| MEAN_REVERT | kept | min_confidence_pass | 17 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 183 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 4 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 293 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 485 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 8 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2060 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 3 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 55 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 14 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 140 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 6 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 1 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 14 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 117 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 10 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 12 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 82.10 | 65.00 | -17.10 | 18.90 | 16.62 | 20.00 | 5.12 | 1.50 |
| DIVERGENCE_CONTINUATION | filtered | 85 | 57.68 | 64.39 | 6.71 | 19.70 | 19.79 | 18.23 | -0.26 | 7.49 |
| DIVERGENCE_CONTINUATION | kept | 84 | 68.65 | 65.00 | -3.65 | 20.64 | 19.67 | 17.79 | 1.40 | 1.74 |
| FAILED_AUCTION_RECLAIM | filtered | 191 | 51.06 | 64.52 | 13.46 | 19.90 | 19.14 | 20.00 | 2.49 | 10.34 |
| FAILED_AUCTION_RECLAIM | kept | 166 | 69.11 | 65.00 | -4.11 | 19.42 | 19.57 | 20.00 | 2.20 | 1.07 |
| FUNDING_EXTREME_SIGNAL | filtered | 27 | 53.50 | 64.11 | 10.61 | 20.04 | 15.78 | 17.26 | 3.33 | 3.29 |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 62.20 | 65.00 | 2.80 | 21.20 | 20.00 | 17.00 | 2.00 | 4.80 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 55.07 | 63.74 | 8.67 | 20.64 | 19.17 | 18.79 | 1.46 | 14.10 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 35 | 70.58 | 65.00 | -5.58 | 20.61 | 19.78 | 18.37 | 1.71 | 0.71 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.43 | 65.00 | -3.43 | 20.53 | 16.60 | 15.80 | 0.00 | -1.00 |
| MEAN_REVERT | filtered | 34 | 56.72 | 61.50 | 4.78 | 19.16 | 14.05 | 16.45 | 0.00 | 11.63 |
| MEAN_REVERT | kept | 17 | 70.44 | 65.00 | -5.44 | 20.33 | 16.07 | 15.20 | 0.00 | 3.19 |
| MOVER_AVWAP_SCALP | filtered | 187 | 59.68 | 64.51 | 4.83 | 20.75 | 17.11 | 15.80 | 4.23 | 8.62 |
| MOVER_AVWAP_SCALP | kept | 293 | 80.16 | 65.00 | -15.16 | 19.86 | 16.01 | 15.80 | 4.41 | 3.29 |
| MOVER_TREND_PULLBACK | filtered | 493 | 58.22 | 64.94 | 6.72 | 20.42 | 19.25 | 15.80 | 4.22 | 4.88 |
| MOVER_TREND_PULLBACK | kept | 2060 | 77.18 | 65.00 | -12.18 | 20.40 | 18.55 | 15.80 | 4.54 | 1.74 |
| POST_DISPLACEMENT_CONTINUATION | kept | 3 | 73.43 | 65.00 | -8.43 | 20.67 | 20.00 | 17.00 | 3.83 | 1.33 |
| QUIET_COMPRESSION_BREAK | filtered | 69 | 52.67 | 64.94 | 12.27 | 21.71 | 19.54 | 20.00 | 0.00 | 8.83 |
| QUIET_COMPRESSION_BREAK | kept | 140 | 77.29 | 65.00 | -12.29 | 21.83 | 19.46 | 20.00 | 0.00 | 0.50 |
| SR_FLIP_RETEST | filtered | 6 | 62.30 | 65.00 | 2.70 | 19.20 | 20.00 | 15.20 | 2.50 | 3.00 |
| SR_FLIP_RETEST | kept | 1 | 73.70 | 65.00 | -8.70 | 20.70 | 20.00 | 15.20 | 2.50 | 10.50 |
| TREND_PULLBACK_EMA | filtered | 14 | 63.52 | 65.00 | 1.48 | 24.15 | 20.00 | 15.73 | 5.82 | 4.64 |
| TREND_PULLBACK_EMA | kept | 117 | 76.92 | 65.00 | -11.92 | 20.70 | 19.83 | 18.08 | 4.67 | 0.32 |
| VOLUME_SURGE_BREAKOUT | filtered | 10 | 44.49 | 61.80 | 17.31 | 21.08 | 17.76 | 20.00 | 3.15 | 7.74 |
| VOLUME_SURGE_BREAKOUT | kept | 12 | 72.39 | 65.00 | -7.39 | 20.68 | 18.21 | 20.00 | 4.62 | 5.24 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 82.10 | 21.00 | 17.00 | 13.50 | 13.25 | 4.38 | 9.35 | 5.12 |
| DIVERGENCE_CONTINUATION | filtered | 85 | 57.68 | 20.67 | 14.12 | 7.45 | 13.39 | 6.79 | 7.07 | -0.26 |
| DIVERGENCE_CONTINUATION | kept | 84 | 68.65 | 22.71 | 11.57 | 7.21 | 13.86 | 4.74 | 8.99 | 1.40 |
| FAILED_AUCTION_RECLAIM | filtered | 191 | 51.06 | 22.40 | 14.40 | 6.63 | 12.99 | 5.64 | 6.18 | 2.49 |
| FAILED_AUCTION_RECLAIM | kept | 166 | 69.11 | 19.89 | 14.75 | 7.32 | 13.34 | 5.68 | 7.01 | 2.20 |
| FUNDING_EXTREME_SIGNAL | filtered | 27 | 53.50 | 23.22 | 15.63 | 3.78 | 11.93 | 6.76 | 3.80 | 3.33 |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 62.20 | 25.00 | 8.00 | 3.00 | 14.00 | 5.00 | 10.00 | 2.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 55.07 | 19.57 | 14.57 | 9.94 | 13.17 | 5.00 | 5.46 | 1.46 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 35 | 70.58 | 23.97 | 14.00 | 6.60 | 13.37 | 5.66 | 5.99 | 1.71 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.43 | 19.67 | 14.00 | 5.00 | 14.00 | 7.33 | 8.43 | 0.00 |
| MEAN_REVERT | filtered | 34 | 56.72 | 17.00 | 15.76 | 11.82 | 13.00 | 5.00 | 5.76 | 0.00 |
| MEAN_REVERT | kept | 17 | 70.44 | 23.59 | 14.24 | 10.76 | 13.06 | 5.00 | 6.98 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 187 | 59.68 | 18.23 | 18.00 | 10.73 | 13.87 | 4.72 | 4.65 | 4.23 |
| MOVER_AVWAP_SCALP | kept | 293 | 80.16 | 20.02 | 18.03 | 11.46 | 13.85 | 7.43 | 8.48 | 4.41 |
| MOVER_TREND_PULLBACK | filtered | 493 | 58.22 | 19.13 | 18.07 | 7.53 | 13.01 | 6.53 | 7.75 | 4.22 |
| MOVER_TREND_PULLBACK | kept | 2060 | 77.18 | 19.83 | 18.02 | 8.09 | 13.59 | 6.66 | 8.76 | 4.54 |
| POST_DISPLACEMENT_CONTINUATION | kept | 3 | 73.43 | 16.33 | 18.00 | 14.00 | 14.00 | 7.83 | 5.77 | 3.83 |
| QUIET_COMPRESSION_BREAK | filtered | 69 | 52.67 | 18.28 | 17.19 | 11.91 | 14.17 | 7.35 | 4.44 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 140 | 77.29 | 21.29 | 17.37 | 10.80 | 14.13 | 6.67 | 8.22 | 0.00 |
| SR_FLIP_RETEST | filtered | 6 | 62.30 | 25.00 | 8.00 | 3.00 | 14.00 | 8.50 | 4.30 | 2.50 |
| SR_FLIP_RETEST | kept | 1 | 73.70 | 25.00 | 18.00 | 3.00 | 17.00 | 10.00 | 8.70 | 2.50 |
| TREND_PULLBACK_EMA | filtered | 14 | 63.52 | 3.07 | 18.00 | 7.50 | 16.79 | 9.64 | 8.41 | 5.82 |
| TREND_PULLBACK_EMA | kept | 117 | 76.92 | 16.96 | 18.00 | 8.03 | 14.22 | 6.86 | 8.86 | 4.67 |
| VOLUME_SURGE_BREAKOUT | filtered | 10 | 44.49 | 17.00 | 15.20 | 12.00 | 11.00 | 5.00 | 3.88 | 3.15 |
| VOLUME_SURGE_BREAKOUT | kept | 12 | 72.39 | 19.00 | 16.50 | 12.25 | 13.25 | 5.00 | 8.26 | 4.62 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 4 | 82.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 85 | 57.68 | 0.00 | 0.00 | 1.69 | 0.00 | 0.42 | 0.00 | 0.00 | 0.00 | **2.11** |
| DIVERGENCE_CONTINUATION | kept | 84 | 68.65 | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.06** |
| FAILED_AUCTION_RECLAIM | filtered | 191 | 51.06 | 0.00 | 0.00 | 0.68 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.68** |
| FAILED_AUCTION_RECLAIM | kept | 166 | 69.11 | 0.00 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.03** |
| FUNDING_EXTREME_SIGNAL | filtered | 27 | 53.50 | 0.00 | 0.00 | 1.66 | 0.00 | 0.89 | 0.00 | 0.00 | 0.00 | **2.55** |
| FUNDING_EXTREME_SIGNAL | kept | 2 | 62.20 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 55.07 | 0.00 | 0.00 | 0.00 | 0.00 | 11.18 | 0.00 | 0.00 | 0.00 | **11.18** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 35 | 70.58 | 0.00 | 0.00 | 0.00 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | **0.34** |
| MA_CROSS_TREND_SHIFT | kept | 3 | 68.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 34 | 56.72 | 0.00 | 0.00 | 0.00 | 0.00 | 4.94 | 0.00 | 0.00 | 2.01 | **6.95** |
| MEAN_REVERT | kept | 17 | 70.44 | 0.00 | 0.00 | 0.00 | 0.00 | 2.54 | 0.00 | 0.00 | 0.21 | **2.75** |
| MOVER_AVWAP_SCALP | filtered | 187 | 59.68 | 0.00 | 0.00 | 0.44 | 0.00 | 3.25 | 0.00 | 0.00 | 2.08 | **5.77** |
| MOVER_AVWAP_SCALP | kept | 293 | 80.16 | 0.05 | 0.00 | 0.46 | 0.00 | 1.82 | 0.00 | 0.00 | 0.13 | **2.46** |
| MOVER_TREND_PULLBACK | filtered | 493 | 58.22 | 0.00 | 0.00 | 3.29 | 0.00 | 0.13 | 0.00 | 0.00 | 0.00 | **3.42** |
| MOVER_TREND_PULLBACK | kept | 2060 | 77.18 | 0.00 | 0.00 | 1.03 | 0.00 | 0.44 | 0.00 | 0.00 | 0.00 | **1.47** |
| POST_DISPLACEMENT_CONTINUATION | kept | 3 | 73.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 69 | 52.67 | 0.00 | 0.00 | 0.23 | 0.00 | 0.00 | 0.00 | 0.00 | 4.63 | **4.86** |
| QUIET_COMPRESSION_BREAK | kept | 140 | 77.29 | 0.00 | 0.00 | 0.00 | 0.00 | 0.15 | 0.00 | 0.00 | 0.15 | **0.30** |
| SR_FLIP_RETEST | filtered | 6 | 62.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 1 | 73.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 14 | 63.52 | 0.00 | 0.00 | 7.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **7.43** |
| TREND_PULLBACK_EMA | kept | 117 | 76.92 | 0.00 | 0.00 | 0.14 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.14** |
| VOLUME_SURGE_BREAKOUT | filtered | 10 | 44.49 | 0.00 | 0.00 | 1.44 | 0.00 | 0.00 | 0.00 | 0.00 | 4.20 | **5.64** |
| VOLUME_SURGE_BREAKOUT | kept | 12 | 72.39 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.60** |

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
- Outcomes recorded: **23313 held of 33564 seen** across 19 strategies; 519 cells past the sample floor; **157 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 12773 | 129/12644/0 | 39% | -0.27 | OVERLAP/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.10R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 3032 | 18/3014/0 | 50% | -0.04 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+1.23R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.31R) |
| DIVERGENCE_CONTINUATION | 1100 | 4/1096/0 | 59% | +0.10 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| QUIET_COMPRESSION_BREAK | 820 | 54/766/0 | 55% | +0.03 | NY/QUIET/NORMAL/BTC_NEUTRAL/MIDCAP (+0.90R) | LONDON/QUIET/NORMAL/BTC_FALLING (-0.60R) |
| SHADOW_FUNDING_FADE | 771 | 0/0/771 | 29% | -0.51 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL (-0.15R) | ASIA/MARKUP/NORMAL/BTC_NEUTRAL (-1.04R) |
| SHADOW_RANGE_FADE | 729 | 0/0/729 | 32% | -0.24 | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.14R) | NY/MARKUP/CASCADE/BTC_RISING (-1.10R) |
| FAILED_AUCTION_RECLAIM | 727 | 34/693/0 | 31% | -0.38 | NY/QUIET/NORMAL/BTC_NEUTRAL/MIDCAP (+0.59R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| SHADOW_MEAN_REVERT | 694 | 0/0/694 | 40% | -0.17 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.08R) | NY/MARKUP/CASCADE/BTC_RISING (-0.94R) |
| TREND_PULLBACK_EMA | 674 | 6/668/0 | 45% | -0.21 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL (-1.16R) |
| LIQUIDITY_SWEEP_REVERSAL | 646 | 18/628/0 | 48% | -0.17 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.51R) |
| SR_FLIP_RETEST | 485 | 2/483/0 | 58% | -0.12 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.23R) |
| MEAN_REVERT | 272 | 8/264/0 | 42% | -0.23 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL (+0.80R) | LONDON/RANGE/NORMAL/BTC_RISING (-1.00R) |
| VOLUME_SURGE_BREAKOUT | 264 | 0/264/0 | 27% | -0.71 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | NY/MARKUP/EXPANDED/BTC_NEUTRAL (-1.15R) |
| FUNDING_EXTREME_SIGNAL | 200 | 0/200/0 | 22% | -0.71 | — | — |
| SHADOW_CASCADE_REVERSAL | 46 | 0/0/46 | 72% | +0.12 | — | — |
| RANGE_FADE | 34 | 0/34/0 | 24% | +0.27 | — | — |
| BREAKDOWN_SHORT | 22 | 6/16/0 | 82% | +0.25 | — | — |
| MA_CROSS_TREND_SHIFT | 14 | 4/10/0 | 43% | -0.42 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 10 | 4/6/0 | 60% | +0.35 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.51R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.40R (n=16, NEGATIVE); `MOVER_AVWAP_SCALP @ OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP` -1.31R (n=28, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 48 | 38% / -0.47R | 48 | 52% / -0.14R | +0.33 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 18 | 39% / -0.44R | 18 | 44% / -0.23R | +0.21 | **ATR** |
| SR_FLIP_RETEST | 40 | 45% / -0.32R | 40 | 52% / -0.11R | +0.21 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 115 | 50% / -0.25R | 115 | 58% / -0.11R | +0.15 | **ATR** |
| FAILED_AUCTION_RECLAIM | 73 | 33% / -0.29R | 73 | 36% / -0.15R | +0.14 | **ATR** |
| MOVER_TREND_PULLBACK | 998 | 48% / -0.17R | 998 | 53% / -0.05R | +0.12 | **ATR** |
| MOVER_AVWAP_SCALP | 129 | 60% / +0.15R | 129 | 64% / +0.09R | -0.06 | **FIXED** |
| MEAN_REVERT | 23 | 48% / -0.13R | 23 | 48% / -0.07R | +0.06 | **ATR** |
| DIVERGENCE_CONTINUATION | 85 | 55% / +0.04R | 85 | 64% / +0.05R | +0.01 | **ATR** |
| QUIET_COMPRESSION_BREAK | 132 | 51% / +0.00R | 132 | 51% / -0.01R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 6 | 50% / -0.14R | 6 | 50% / -0.06R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 12 | 8% / -0.84R | 12 | 8% / -0.29R | — | **MEASURING** |
| RANGE_FADE | 4 | 25% / +0.54R | 4 | 25% / +0.27R | — | **MEASURING** |
| BREAKDOWN_SHORT | 3 | 67% / -0.11R | 3 | 67% / -0.07R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 4 | 50% / +0.02R | 4 | 50% / -0.05R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 1699 | 25% | -0.24R | 194 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 129 | 64% | +0.11R | 57 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 8 | 0% | -0.36R | 8 | MEASURING |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 1110 | 31% / -0.29R | +0.51 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 150 | 44% / -0.02R | +0.45 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 84 | 33% / -0.22R | +0.43 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 52 | 33% / -0.27R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 95 | 59% / +0.07R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 26 | 15% / -1.11R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 49 | 24% / +0.02R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 13 | 15% / -0.74R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 7 | 43% / -0.11R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 4 | 25% / -0.16R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 113 | 36% / -0.12R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 25 | 36% / -0.14R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 23 | 35% / -0.37R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 5 | 60% / +0.07R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 1 | 100% / +0.49R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **0** · boot grace active: True

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 145816 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | boot grace (1 AI governor paired arms could not be advanced this cycle (0 no candles, 1 bars behind; 27 current): ETHFIUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | boot grace (2 live ATR-trail arms could not be advanced this cycle (0 no candles, 2 bars behind; 54 current): ETHFIUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| auto_dispatch | ok | placed=0 rejected=0 skipped=0 over 0 fan-out(s) to a keyed roster (gaps: skip 0, empty-roster 0; threshold 5) | 0 |
| binance_ip_weight | ok | peak 129/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 47839.20 | 0 |
| candle_coverage | ok | 78/78 symbols with ≥20 15m candles, 78/78 updated within 45m [fresh=78; 75 Tier-1 futures + 3 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1256 dup bars, 0 undedupable; ws 0 out-of-order, 183 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +44 / upstream +42 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1083/1102 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | ok | boot grace (1 of 74 open dark rows are not being advanced (worst: GWEIUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 1/120)) | 0 |
| dark_sar_arms | ok | no open arms; covering 1078/1097 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 51112 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | ok | max divergence FAILED_AUCTION_RECLAIM -0.29R (< 0.3) | 0 |
| emission_controller | ok | last cycle 344s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=2461, MOVER_AVWAP_SCALP=407, MOVER_TREND_PULLBACK=2567, RANGE_FADE=471, TREND_PULLBACK_EMA=94), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | boot grace (entry-quality gate is over its blast-radius cap (70/81 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=11. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 1/6)) | 0 |
| firestore_read_budget | ok | uptime under 15 min — rate not yet meaningful | 0 |
| footprint_bars | ok | 440 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +7 / upstream +719 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 47 frozen value(s) avoided; 0 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.20R over n=264 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +199 / upstream +719 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 3 held, 3 with scan counts, 3 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 15 locked / 15 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2696 rows held, 4535931 evicted (sampled: execution:trigger_not_confirmed 400/1575844, execution:overextended 400/1371720, setup_compat:regime_STRONG_TREND 400/814755) | 0 |
| price_action_lane | ok | 7184 evaluated, 4 emitted; layer1 4 stamped / 0 blind; cooldown=997, delta_opposed=816, no_footprint=2595, no_sweep=2113, rr_below_floor=659 | 0 |
| promoted_pair_integrity | ok | 3/3 promoted pairs present in universe | 0 |
| range_fade_emission | ok | backlog 51 detections since last progress | 0 |
| range_fade_path | ok | output +51 / upstream +719 | 0 |
| sar_alignment_crosscheck | ok | 4/101 disagreed (4.0%) | 0 |
| sar_exit_shadow | ok | output +10 / upstream +719 | 0 |
| sar_hold_arm | ok | 1760 held arms settled, 240 unscored, 54 still walking (50 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 8/61 unfetchable (13%); top cause: gap or duplicate bar in the 15m window; symbols: ARBUSDT, DOGEUSDT, MONUSDT, NOTUSDT, STRKUSDT +2 more | 0 |
| sar_live_arms | ok | boot grace (2 live SAR arms could not be advanced this cycle (0 no candles, 2 bars behind; 52 current): ETHFIUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 1/12)) | 0 |
| sar_refresh_budget | ok | 18 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | boot grace (0 verdicts produced while 461 records await one (53 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12)) | 0 |
| scan_cycle | ok | last 34.1s, worst 38.37s over 98 lifetime cycles; lifetime 0 over 60s, 0 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 0.4s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 2391 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 0m ago | 0 |
| snapshot_writer | ok | last cycle 3s ago (23.14s to run, worst 26.93s), 3 overrun(s) of 42 cycles, TTL 900s; slowest tickers=1.51s, signals=0.68s, activity=0.24s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +61 / upstream +719 | 0 |
| structural_snap | ok | 6000/6000 measured, 41 blind, 0 levels moved (refusals: redetect_cooldown=67) | 0 |
| structural_veto_lane | ok | 75 stamped; 0 with no readable level book, 0 with clear air ahead, 13 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +719 / upstream +42 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | ok | seen=87 stamped=6 skipped=80, residue 1 (atr_arm_uncomputable=1) | 0 |
| unlock_shorts | ok | 13 open, 45 scheduled, calendar 13.0h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1571119`
- `Path funnel` emissions: `42`
- `Regime distribution` emissions: `42`
- `QUIET_SCALP_BLOCK` events: `113`
- `confidence_gate` events: `4088`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **9**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 4166 | 4166 | 4166 | 0 |
| futures_depth | 2 | 10637 | 10637 | 18418 | 0 |
| futures_liq | 6 | 6418 | 7986 | 13664 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=244966] state[populated=244966] buckets[many=244966] sources[none] quality[none]
- funding_rate: presence[absent=14801, present=230165] state[empty=14801, populated=230165] buckets[few=230165, none=14801] sources[none] quality[none]
- liquidation_clusters: presence[absent=160312, present=84654] state[empty=160312, populated=84654] buckets[few=68032, none=160312, some=16622] sources[none] quality[none]
- oi_snapshot: presence[absent=12949, present=232017] state[empty=12949, populated=232017] buckets[few=125, many=228994, none=12949, some=2898] sources[none] quality[none]
- order_book: presence[absent=82597, present=162369] state[populated=162369, unavailable=82597] buckets[few=162369, none=82597] sources[book_ticker=162369, unavailable=82597] quality[none=82597, top_of_book_only=162369]
- orderblocks: presence[absent=244966] state[empty=244966] buckets[none=244966] sources[measured_dark=244966] quality[none]
- recent_ticks: presence[present=244966] state[populated=244966] buckets[many=244966] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.3426198959350586` sec
- Median create→first breach: `6624.715482950211` sec
- Median create→terminal: `6624.715549111366` sec
- Median first breach→terminal: `8.058547973632812e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.8814211329562902 | 2.0554984583761566 | 0.915311381183235 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 1.0213475945823123 | 1.2097282311925062 | 0.8442785480632331 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 1.137393793610839 | 1.2575144000492675 | 0.8991351266669843 | 0 | 8 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 1.927118212669683 | 2.1582442500809833 | 0.8929101572249629 | 0 | 1 |
| MOVER_AVWAP_SCALP | 6 | 6 | 1.828917844487681 | 2.150105193746044 | 0.9454886508199238 | 3 | 3 |
| MOVER_TREND_PULLBACK | 21 | 21 | 3.53617209966622 | 3.0 | 1.241914319768559 | 15 | 6 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 1.2687308422384596 | 1.4041836375521686 | 0.9267430070443375 | 0 | 8 |
| TREND_PULLBACK_EMA | 3 | 3 | 1.7846007248187732 | 1.989768023119582 | 0.8922359014343909 | 0 | 3 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 3.3575724930424697 | 2.8221316994344168 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 1 | 1.5320199941193777 | 1.5320199941193777 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 8 | 1.7160578805432474 | 1.7103815478622324 | 3 | 0 | 0 | 3 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 4.326923076923086 | 2.890675904977384 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 6 | 2.3810088036541046 | 2.7635162775282804 | 6 | 1 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 21 | 5.046874782342211 | 4.006470000000003 | 1 | 0 | 0 | 20 | 1 | 0 |
| QUIET_COMPRESSION_BREAK | 9 | 2.881669805398616 | 2.005211711711719 | 0 | 0 | 0 | 7 | 2 | 2 |
| TREND_PULLBACK_EMA | 3 | 5.6164383561643865 | 2.676901087228192 | 0 | 0 | 0 | 3 | 1 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.8814 | 4782.829753875732 | 4782.82979798317 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 6395.758584976196 | 6395.758680105209 |
| FAILED_AUCTION_RECLAIM | 8 | 8 | 12.5 | 87.5 | 12.5 | 0.0 | -0.3354 | 7767.2727209329605 | 7767.272781968117 |
| LIQUIDITY_SWEEP_REVERSAL | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.9271 | 3289.174628973007 | 3289.174703836441 |
| MOVER_AVWAP_SCALP | 6 | 6 | 16.7 | 33.3 | 16.7 | 0.0 | -0.3456 | 11382.709750413895 | 11382.709843993187 |
| MOVER_TREND_PULLBACK | 21 | 21 | 9.5 | 57.1 | 9.5 | 0.0 | -1.2076 | 2297.9388098716736 | 2297.938900947571 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 44.4 | 44.4 | 44.4 | 0.0 | 0.4735 | 13492.10599899292 | 13494.05889415741 |
| TREND_PULLBACK_EMA | 3 | 3 | 33.3 | 33.3 | 33.3 | 0.0 | 0.5388 | 4444.016185998917 | 4444.0162580013275 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 245 | 1 | 196 | 0.0 | 0.0 | None | None | 49 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1954 | 31 | 1719 | 33.3 | 33.3 | 4444.016185998917 | 4444.0162580013275 | 235 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-179`
- Gating Δ: `-15739`
- No-generation Δ: `-377894`
- Fast failures Δ: `0`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.0776, "current_avg_pnl": -0.3354, "current_win_rate": 12.5, "previous_avg_pnl": -0.413, "previous_win_rate": 14.3, "win_rate_delta": -1.8}, "MEAN_REVERT": {"avg_pnl_delta": 1.2218, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": -1.2218, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -2.137, "current_avg_pnl": -0.3456, "current_win_rate": 16.7, "previous_avg_pnl": 1.7914, "previous_win_rate": 66.7, "win_rate_delta": -50.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -2.648, "current_avg_pnl": -1.2076, "current_win_rate": 9.5, "previous_avg_pnl": 1.4404, "previous_win_rate": 42.4, "win_rate_delta": -32.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.0251, "current_avg_pnl": 0.4735, "current_win_rate": 44.4, "previous_avg_pnl": 0.4484, "previous_win_rate": 33.3, "win_rate_delta": 11.1}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": 0.5388, "current_avg_pnl": 0.5388, "current_win_rate": 33.3, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 33.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -8, "geometry_changed_delta": 0, "geometry_preserved_delta": -381, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -12353.76, "median_terminal_delta_sec": -12353.76, "sl_rate_delta": -100.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 5, "geometry_changed_delta": 0, "geometry_preserved_delta": -47, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 4444.02, "median_terminal_delta_sec": 4444.02, "sl_rate_delta": 33.3, "win_rate_delta": 33.3}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
