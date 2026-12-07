# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, LIQUIDITY_SWEEP_REVERSAL, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: MOVER_AVWAP_SCALP
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `6` sec (warning=False)
- Latest performance record age: `944` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 61 | 61 | 16 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 4213 | 4213 | 3623 | 11 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 48652 | 48665 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 42834 | 42835 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 42668 | 41715 | 1115 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::FAILED_AUCTION_RECLAIM | 42848 | 42369 | 513 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 42955 | 42862 | 109 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 34819 | 34826 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 42886 | 42900 | 3 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 42903 | 41468 | 1832 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 53648 | 58181 | 534 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 48678 | 41386 | 12233 | 0 | 0 | 0 | low-sample (no_reclaim) |
| EVAL::OPENING_RANGE_BREAKOUT | 42798 | 42798 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 42836 | 42846 | 1 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 42658 | 42632 | 34 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 43302 | 42249 | 1351 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 42486 | 42552 | 83 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 34361 | 33335 | 1172 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 34511 | 34392 | 156 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 48625 | 48620 | 27 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 34831 | 34837 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1432 | 1432 | 1071 | 19 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 442 | 442 | 158 | 3 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 7347 | 7347 | 6762 | 40 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 4 | 4 | 1 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4090 | 4090 | 1890 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1245 | 1245 | 413 | 47 | active-healthy (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 34175 | 34175 | 21194 | 435 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 2 | 2 | 0 | 2 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 107 | 107 | 54 | 9 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3322 | 3322 | 1034 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 216 | 216 | 77 | 2 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 738 | 738 | 570 | 25 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 132 | 132 | 36 | 4 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=48665): breakout_not_found=30782, basic_filters_failed=13314, move_not_fresh=2389, breakout_stale=1522, retest_proximity_failed=539, volume_spike_missing=116, move_exhausted=2, missing_fvg_or_orderblock=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=42835): cls_disabled_merged_into_lsr=42835
- **EVAL::DIVERGENCE_CONTINUATION** (total=41715): h1_trend_not_aligned=17240, basic_filters_failed=11302, cvd_divergence_failed=10710, ema_alignment_reject=1789, retest_proximity_failed=539, missing_fvg_or_orderblock=135
- **EVAL::FAILED_AUCTION_RECLAIM** (total=42369): auction_not_detected=26331, basic_filters_failed=11143, reclaim_hold_failed=1887, tail_too_small=1649, regime_blocked=1352, rsi_reject=7
- **EVAL::FUNDING_EXTREME** (total=42862): funding_not_extreme=28486, basic_filters_failed=10944, missing_funding_rate=1316, ema_alignment_reject=1181, rsi_reject=698, cvd_divergence_failed=131, momentum_reject=87, missing_fvg_or_orderblock=19
- **EVAL::LIQUIDATION_REVERSAL** (total=34826): cascade_threshold_not_met=23298, basic_filters_failed=11129, rsi_reject=190, cvd_divergence_failed=180, missing_fvg_or_orderblock=23, volume_spike_missing=6
- **EVAL::MA_CROSS_TREND_SHIFT** (total=42900): no_ma_cross=30917, basic_filters_failed=11316, ma_cross_htf_misaligned=470, ma_cross_cooldown=197
- **EVAL::MEAN_REVERT** (total=41468): no_extension=34136, basic_filters_failed=7332
- **EVAL::MOVER_AVWAP_SCALP** (total=58181): no_avwap_tag=27054, basic_filters_failed=13462, no_mover_leg=9677, avwap_slope_against=5147, avwap_reclaim_no_volume=1685, no_avwap_reclaim=1129, anchor_too_recent=27
- **EVAL::MOVER_TREND_PULLBACK** (total=41386): no_reclaim=14142, basic_filters_failed=13380, mover_run_too_small=11922, no_pullback_tag=1942
- **EVAL::OPENING_RANGE_BREAKOUT** (total=42798): feature_disabled=42798
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=42846): regime_blocked=21228, breakout_not_found=14039, basic_filters_failed=5647, adx_reject=1841, ema_alignment_reject=91
- **EVAL::QUIET_COMPRESSION_BREAK** (total=42632): regime_blocked=22879, compression_not_detected=12315, basic_filters_failed=5487, breakout_not_detected=1732, volume_confirmation_failed=185, rsi_reject=31, missing_fvg_or_orderblock=3
- **EVAL::RANGE_FADE** (total=42249): no_range_edge=34913, basic_filters_failed=7336
- **EVAL::SR_FLIP_RETEST** (total=42552): flip_close_not_confirmed=27311, basic_filters_failed=11123, regime_blocked=1337, retest_out_of_zone=1124, long_break_volume_thin=628, h1_break_not_confirmed=449, reclaim_hold_failed=407, ema_alignment_reject=59, wick_quality_failed=49, long_acceptance_not_held=48, missing_fvg_or_orderblock=11, whipsaw_flip=6
- **EVAL::STANDARD** (total=33335): momentum_reject=10622, adx_reject=7166, basic_filters_failed=5805, sweeps_not_detected=4007, ema_alignment_reject=2848, macd_reject=2029, htf_poi_unanchored=788, rsi_reject=45, invalid_sl_geometry=13, mtf_reject=12
- **EVAL::TREND_PULLBACK** (total=34392): h1_trend_not_aligned=18673, h1_pullback_not_confirmed=4477, basic_filters_failed=3629, ema_alignment_reject=3208, ema_not_tested_prev=1605, no_ema_reclaim_close=1217, body_conviction_fail=617, rsi_reject=453, prev_already_above_emas=174, prev_already_below_emas=107, no_prev_low_break=89, no_prev_high_break=62, momentum_flat=49, ema21_not_tagged=16, missing_fvg_or_orderblock=9, momentum_reject=7
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=48620): breakout_not_found=24420, basic_filters_failed=13313, move_not_fresh=7473, breakout_stale=2185, retest_proximity_failed=1030, volume_spike_missing=185, missing_fvg_or_orderblock=8, move_exhausted=6
- **EVAL::WHALE_MOMENTUM** (total=34837): momentum_reject=30412, recent_ticks_insufficient=2549, basic_filters_failed=1876

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=1): execution:overextended=1
- **DIVERGENCE_CONTINUATION** (total=277): setup_compat:regime_VOLATILE_UNSUITABLE=275, setup_compat:regime_BREAKOUT_EXPANSION=2
- **FAILED_AUCTION_RECLAIM** (total=657): setup_compat:regime_STRONG_TREND=371, execution:overextended=266, setup_compat:regime_VOLATILE_UNSUITABLE=20
- **FUNDING_EXTREME_SIGNAL** (total=398): execution:trigger_not_confirmed=398
- **LIQUIDATION_REVERSAL** (total=2): execution:trigger_not_confirmed=2
- **LIQUIDITY_SWEEP_REVERSAL** (total=2017): execution:overextended=851, setup_compat:regime_STRONG_TREND=764, execution:trigger_not_confirmed=402
- **MA_CROSS_TREND_SHIFT** (total=2): setup_compat:regime_CLEAN_RANGE=1, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=3156): setup_compat:regime_STRONG_TREND=1829, setup_compat:regime_WEAK_TREND=871, execution:overextended=455, entry_quality=1
- **MOVER_AVWAP_SCALP** (total=827): execution:overextended=488, execution:trigger_not_confirmed=170, entry_quality=169
- **MOVER_TREND_PULLBACK** (total=13872): execution:trigger_not_confirmed=6487, execution:overextended=5374, entry_quality=2011
- **RANGE_FADE** (total=2598): setup_compat:regime_STRONG_TREND=1277, setup_compat:regime_WEAK_TREND=959, setup_compat:regime_VOLATILE_UNSUITABLE=155, execution:overextended=131, context_edge=62, setup_compat:regime_BREAKOUT_EXPANSION=14
- **SR_FLIP_RETEST** (total=2): setup_compat:regime_VOLATILE_UNSUITABLE=2
- **TREND_PULLBACK_EMA** (total=488): setup_compat:regime_CLEAN_RANGE=265, setup_compat:regime_DIRTY_RANGE=141, entry_quality=50, setup_compat:regime_VOLATILE_UNSUITABLE=32
- **VOLUME_SURGE_BREAKOUT** (total=29): execution:overextended=29

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 107544 | 39.9% |
| TRENDING_UP | 87014 | 32.3% |
| TRENDING_DOWN | 37716 | 14.0% |
| QUIET | 24734 | 9.2% |
| VOLATILE | 12254 | 4.6% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **127**
- Average confidence gap to threshold: **7.16** (samples=127) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BTCUSDT=20, TRXUSDT=14, TAOUSDT=13, LTCUSDT=12, SOLUSDT=10, UNIUSDT=8, AVAAIUSDT=6, AAVEUSDT=6, ADAUSDT=4, ONDOUSDT=4

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 28 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 16 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 170 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 3 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 77 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 89 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 2 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 76 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 42 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 1 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 6 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 107 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 9 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 97 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 1 |
| MEAN_REVERT | filtered | min_confidence | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 16 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 136 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 2 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 338 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 2181 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 82 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 3951 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 2 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 24 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 19 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 10 |
| SR_FLIP_RETEST | filtered | min_confidence | 33 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 16 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 13 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 4 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 63 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 71 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 30 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 28 | 58.73 | 63.00 | 4.27 | 19.03 | 17.46 | 20.00 | 4.09 | 16.86 |
| BREAKDOWN_SHORT | kept | 16 | 70.27 | 65.00 | -5.27 | 19.61 | 17.78 | 20.00 | 3.50 | 1.19 |
| DIVERGENCE_CONTINUATION | filtered | 173 | 56.26 | 63.70 | 7.44 | 20.50 | 19.92 | 18.26 | 2.19 | 14.05 |
| DIVERGENCE_CONTINUATION | kept | 77 | 70.80 | 65.00 | -5.80 | 20.38 | 19.60 | 18.71 | 2.21 | 1.01 |
| FAILED_AUCTION_RECLAIM | filtered | 91 | 51.35 | 63.51 | 12.16 | 20.38 | 18.85 | 20.00 | 3.31 | 10.46 |
| FAILED_AUCTION_RECLAIM | kept | 76 | 67.97 | 65.00 | -2.97 | 19.78 | 18.25 | 20.00 | 3.50 | 2.09 |
| FUNDING_EXTREME_SIGNAL | filtered | 43 | 44.34 | 62.65 | 18.31 | 20.01 | 13.98 | 17.00 | 3.72 | 15.17 |
| FUNDING_EXTREME_SIGNAL | kept | 6 | 69.65 | 65.00 | -4.65 | 21.80 | 16.00 | 17.22 | 3.67 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 116 | 57.00 | 64.18 | 7.18 | 20.04 | 18.75 | 18.18 | 1.42 | 11.13 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 97 | 67.80 | 65.00 | -2.80 | 21.00 | 18.59 | 17.49 | 1.81 | 0.56 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 65.50 | 65.00 | -0.50 | 21.20 | 20.00 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 2 | 58.70 | 65.00 | 6.30 | 21.20 | 15.60 | 13.80 | 0.00 | 17.00 |
| MEAN_REVERT | kept | 16 | 72.91 | 65.00 | -7.91 | 21.61 | 15.74 | 13.79 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 138 | 57.83 | 64.24 | 6.41 | 20.58 | 16.64 | 15.80 | 3.90 | 7.16 |
| MOVER_AVWAP_SCALP | kept | 338 | 79.62 | 65.00 | -14.62 | 20.63 | 16.00 | 15.80 | 4.86 | 2.20 |
| MOVER_TREND_PULLBACK | filtered | 2263 | 55.50 | 64.24 | 8.74 | 20.45 | 18.72 | 15.80 | 4.24 | 7.38 |
| MOVER_TREND_PULLBACK | kept | 3951 | 76.06 | 65.00 | -11.06 | 19.92 | 18.67 | 15.80 | 4.35 | 1.38 |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 75.10 | 65.00 | -10.10 | 21.20 | 20.00 | 19.45 | 4.00 | 2.30 |
| QUIET_COMPRESSION_BREAK | filtered | 43 | 55.88 | 64.72 | 8.84 | 21.90 | 19.52 | 20.00 | 0.00 | 1.77 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.80 | 65.00 | -7.80 | 20.22 | 19.54 | 20.00 | 0.00 | 0.08 |
| SR_FLIP_RETEST | filtered | 33 | 53.88 | 64.64 | 10.76 | 20.58 | 20.00 | 15.43 | 1.86 | 15.86 |
| SR_FLIP_RETEST | kept | 16 | 72.01 | 65.00 | -7.01 | 20.62 | 20.00 | 17.47 | 2.06 | 0.19 |
| TREND_PULLBACK_EMA | filtered | 17 | 59.11 | 64.71 | 5.60 | 20.82 | 20.00 | 17.45 | 5.18 | 13.32 |
| TREND_PULLBACK_EMA | kept | 63 | 75.84 | 65.00 | -10.84 | 20.21 | 19.61 | 18.53 | 5.01 | 3.10 |
| VOLUME_SURGE_BREAKOUT | filtered | 71 | 54.54 | 64.55 | 10.01 | 20.76 | 18.21 | 20.00 | 3.90 | 5.54 |
| VOLUME_SURGE_BREAKOUT | kept | 30 | 68.38 | 65.00 | -3.38 | 20.05 | 17.16 | 20.00 | 4.97 | 3.75 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 28 | 58.73 | 17.00 | 17.29 | 12.00 | 12.50 | 5.00 | 7.71 | 4.09 |
| BREAKDOWN_SHORT | kept | 16 | 70.27 | 17.38 | 16.25 | 12.00 | 13.06 | 4.84 | 5.18 | 3.50 |
| DIVERGENCE_CONTINUATION | filtered | 173 | 56.26 | 21.30 | 17.36 | 3.61 | 11.83 | 5.66 | 8.36 | 2.19 |
| DIVERGENCE_CONTINUATION | kept | 77 | 70.80 | 20.74 | 15.14 | 6.78 | 13.18 | 5.47 | 8.83 | 2.21 |
| FAILED_AUCTION_RECLAIM | filtered | 91 | 51.35 | 21.55 | 15.45 | 4.62 | 12.19 | 6.13 | 6.00 | 3.31 |
| FAILED_AUCTION_RECLAIM | kept | 76 | 67.97 | 22.13 | 15.26 | 4.93 | 13.18 | 6.50 | 4.82 | 3.50 |
| FUNDING_EXTREME_SIGNAL | filtered | 43 | 44.34 | 22.58 | 12.19 | 5.09 | 12.77 | 6.76 | 5.13 | 3.72 |
| FUNDING_EXTREME_SIGNAL | kept | 6 | 69.65 | 25.00 | 11.67 | 3.00 | 11.17 | 9.50 | 5.65 | 3.67 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 116 | 57.00 | 22.47 | 14.90 | 5.09 | 13.66 | 5.47 | 5.14 | 1.42 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 97 | 67.80 | 24.42 | 14.70 | 4.30 | 13.14 | 5.63 | 4.41 | 1.81 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 65.50 | 25.00 | 14.00 | 3.00 | 11.00 | 2.50 | 10.00 | 0.00 |
| MEAN_REVERT | filtered | 2 | 58.70 | 17.00 | 18.00 | 15.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 16 | 72.91 | 19.00 | 14.00 | 14.62 | 12.94 | 5.00 | 7.34 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 138 | 57.83 | 18.23 | 18.06 | 11.26 | 13.93 | 7.32 | 4.69 | 3.90 |
| MOVER_AVWAP_SCALP | kept | 338 | 79.62 | 19.57 | 18.01 | 10.95 | 14.40 | 6.64 | 8.18 | 4.86 |
| MOVER_TREND_PULLBACK | filtered | 2263 | 55.50 | 18.36 | 18.04 | 7.91 | 12.33 | 5.82 | 7.35 | 4.24 |
| MOVER_TREND_PULLBACK | kept | 3951 | 76.06 | 19.87 | 18.03 | 7.76 | 12.94 | 6.57 | 8.65 | 4.35 |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 75.10 | 17.00 | 18.00 | 15.00 | 11.00 | 6.75 | 7.15 | 4.00 |
| QUIET_COMPRESSION_BREAK | filtered | 43 | 55.88 | 17.93 | 16.23 | 11.44 | 14.00 | 6.55 | 5.80 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.80 | 20.20 | 16.80 | 12.30 | 14.30 | 7.15 | 4.85 | 0.00 |
| SR_FLIP_RETEST | filtered | 33 | 53.88 | 20.09 | 18.00 | 4.00 | 14.24 | 5.00 | 6.64 | 1.86 |
| SR_FLIP_RETEST | kept | 16 | 72.01 | 21.00 | 17.38 | 5.06 | 14.00 | 5.00 | 8.45 | 2.06 |
| TREND_PULLBACK_EMA | filtered | 17 | 59.11 | 13.47 | 18.00 | 7.50 | 14.71 | 7.76 | 7.58 | 5.18 |
| TREND_PULLBACK_EMA | kept | 63 | 75.84 | 19.32 | 18.00 | 7.71 | 14.37 | 6.41 | 8.83 | 5.01 |
| VOLUME_SURGE_BREAKOUT | filtered | 71 | 54.54 | 18.69 | 15.86 | 12.13 | 13.10 | 4.75 | 5.59 | 3.90 |
| VOLUME_SURGE_BREAKOUT | kept | 30 | 68.38 | 19.67 | 17.73 | 13.20 | 13.07 | 5.00 | 8.00 | 4.97 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 28 | 58.73 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.16 | **1.16** |
| BREAKDOWN_SHORT | kept | 16 | 70.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 173 | 56.26 | 0.00 | 0.00 | 0.90 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.90** |
| DIVERGENCE_CONTINUATION | kept | 77 | 70.80 | 0.00 | 0.00 | 1.18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.18** |
| FAILED_AUCTION_RECLAIM | filtered | 91 | 51.35 | 0.00 | 0.00 | 0.18 | 0.00 | 0.00 | 0.07 | 0.00 | 0.00 | **0.25** |
| FAILED_AUCTION_RECLAIM | kept | 76 | 67.97 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 43 | 44.34 | 0.00 | 0.00 | 1.45 | 0.00 | 1.34 | 0.70 | 0.00 | 0.00 | **3.49** |
| FUNDING_EXTREME_SIGNAL | kept | 6 | 69.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 116 | 57.00 | 0.00 | 0.00 | 1.09 | 0.00 | 1.86 | 0.00 | 0.00 | 0.00 | **2.95** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 97 | 67.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 | 0.00 | 0.00 | 0.00 | **0.12** |
| MA_CROSS_TREND_SHIFT | kept | 1 | 65.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 2 | 58.70 | 0.00 | 0.00 | 0.00 | 0.00 | 12.00 | 5.00 | 0.00 | 0.00 | **17.00** |
| MEAN_REVERT | kept | 16 | 72.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 138 | 57.83 | 0.00 | 0.00 | 0.75 | 0.00 | 1.57 | 0.00 | 0.00 | 0.75 | **3.07** |
| MOVER_AVWAP_SCALP | kept | 338 | 79.62 | 0.00 | 0.00 | 0.86 | 0.00 | 0.54 | 0.03 | 0.00 | 0.10 | **1.53** |
| MOVER_TREND_PULLBACK | filtered | 2263 | 55.50 | 0.00 | 0.00 | 0.16 | 0.00 | 0.18 | 0.03 | 0.00 | 0.37 | **0.74** |
| MOVER_TREND_PULLBACK | kept | 3951 | 76.06 | 0.00 | 0.00 | 0.29 | 0.00 | 0.15 | 0.03 | 0.00 | 0.00 | **0.47** |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 75.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 43 | 55.88 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | 0.00 | 0.00 | 0.75 | **1.15** |
| QUIET_COMPRESSION_BREAK | kept | 10 | 72.80 | 0.00 | 0.00 | 0.00 | 0.00 | 1.29 | 0.00 | 0.00 | 0.00 | **1.29** |
| SR_FLIP_RETEST | filtered | 33 | 53.88 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 16 | 72.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 17 | 59.11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | kept | 63 | 75.84 | 0.00 | 0.00 | 0.89 | 0.00 | 0.19 | 0.00 | 0.00 | 0.00 | **1.08** |
| VOLUME_SURGE_BREAKOUT | filtered | 71 | 54.54 | 0.00 | 0.00 | 0.45 | 0.00 | 0.00 | 0.08 | 0.00 | 0.35 | **0.88** |
| VOLUME_SURGE_BREAKOUT | kept | 30 | 68.38 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **221975 held of 1181870 seen** across 21 strategies; 5006 cells past the sample floor; **2797 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51293 | 585/50708/0 | 46% | -0.11 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28449 | 209/28240/0 | 45% | -0.16 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18409 | 311/18098/0 | 46% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17223 | 320/16903/0 | 39% | -0.26 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16428 | 97/16331/0 | 40% | -0.28 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15204 | 195/15009/0 | 41% | -0.33 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10418 | 570/9848/0 | 47% | -0.09 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8833 | 0/0/8833 | 42% | -0.12 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.96R) | OVERLAP/QUIET/NORMAL/BTC_RISING (-0.97R) |
| SR_FLIP_RETEST | 8635 | 41/8594/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8477 | 0/0/8477 | 35% | -0.15 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.44R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8284 | 0/0/8284 | 35% | -0.40 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.03R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6505 | 92/6413/0 | 39% | -0.29 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5565 | 10/5555/0 | 34% | -0.39 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.08R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5228 | 0/5228/0 | 35% | -0.23 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4748 | 6/4742/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3824 | 6/3818/0 | 48% | +0.14 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2091 | 0/0/2091 | 50% | -0.12 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1237 | 126/1111/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 608 | 0/608/0 | 33% | -0.33 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 314 | 48/266/0 | 45% | -0.17 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 202 | 16/186/0 | 65% | +0.33 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 597 | 30% / -0.50R | 597 | 52% / -0.09R | +0.41 | **ATR** |
| LIQUIDATION_REVERSAL | 43 | 23% / -0.66R | 43 | 44% / -0.37R | +0.30 | **ATR** |
| TREND_PULLBACK_EMA | 1793 | 39% / -0.35R | 1793 | 51% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2560 | 46% / -0.32R | 2560 | 59% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 309 | 37% / -0.16R | 309 | 48% / -0.02R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1033 | 48% / -0.26R | 1033 | 53% / -0.12R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 101 | 49% / -0.11R | 101 | 53% / +0.01R | +0.11 | **ATR** |
| WHALE_MOMENTUM | 537 | 47% / -0.28R | 537 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3387 | 47% / -0.13R | 3387 | 53% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 113 | 43% / -0.11R | 113 | 49% / -0.02R | +0.09 | **ATR** |
| MOVER_TREND_PULLBACK | 9939 | 50% / -0.09R | 9939 | 56% / -0.00R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2046 | 41% / -0.21R | 2046 | 43% / -0.13R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2614 | 48% / -0.12R | 2614 | 53% / -0.05R | +0.07 | **ATR** |
| RANGE_FADE | 225 | 43% / +0.01R | 225 | 49% / +0.06R | +0.06 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1901 | 49% / -0.07R | 1901 | 49% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 613 | 46% / -0.16R | 613 | 45% / -0.17R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13021 | 29% | -0.19R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3387 | 51% | -0.02R | 252 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 195 | 48% | -0.03R | 86 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2276 | 34% / -0.14R | +0.93 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 2959 | 40% / -0.13R | +0.88 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4051 | 37% / -0.14R | +0.70 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12061 | 38% / -0.04R | +0.49 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 2996 | 36% / -0.11R | +0.17 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 193 | 34% / -0.27R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1841 | 37% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1735 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 465 | 34% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 733 | 32% / -0.33R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 499 | 48% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 180 | 44% / +0.10R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 163 | 44% / +0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 866 | 35% / -0.27R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 152 | 34% / +0.23R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 57 | 37% / -0.55R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 58 | 52% / +0.28R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.62R (bound 0.3) (streak 7/6) (sustained 7 cycles)
- **ALERT** `range_fade_emission` — 436 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3818, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 7/6) (sustained 7 cycles)
- **ALERT** `tuned_variants` — 36 non-stamps — atr_arm_uncomputable=36 (seen=299 stamped=52 skipped=211) (streak 6/6) (sustained 6 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 1862382 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 35 arms current, none stalled; covering 2039/2039 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 41m ago | 0 |
| atr_trail_live_arms | ok | 68 arms current, none stalled; covering 1043/1043 signals (100%) | 0 |
| auto_dispatch | ok | placed=0 rejected=0 skipped=2 over 2 fan-out(s) to a keyed roster; top reasons: venue:coindcx=2 (gaps: skip 2, empty-roster 0; threshold 5) | 0 |
| binance_ip_weight | ok | peak 288/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48379.50 | 0 |
| candle_coverage | ok | 92/92 symbols with ≥20 15m candles, 92/92 updated within 45m [fresh=92; 75 Tier-1 futures + 17 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 389 dup bars, 0 undedupable; ws 0 out-of-order, 109 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +101 / upstream +24 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1173/1192 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 1 promoted today, nothing refused | 0 |
| dark_resolution | violating | 10 of 146 open dark rows are not being advanced (worst: ACTUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 7/120) | 7 |
| dark_sar_arms | ok | no open arms; covering 1157/1176 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 401591 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 75 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.62R (bound 0.3) (streak 7/6) | 7 |
| emission_controller | ok | last cycle 447s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=318, MOVER_AVWAP_SCALP=428, MOVER_TREND_PULLBACK=4440, RANGE_FADE=582, TREND_PULLBACK_EMA=232), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=66, profile_reject=4. Held back in this window: cvd_aligned=54, mover_stack_15m=6, profile_reject=5. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 1/6) | 1 |
| firestore_read_budget | ok | 1,333 reads/day of 50,000 [engine 1,333, signing 0]; top site kill_switch.global_doc at 292/day (engine) | 0 |
| footprint_bars | ok | 3520 sealed bars over 40 symbols; 0 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +25 / upstream +588 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 1772 frozen value(s) avoided; 24165 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6413 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +12 / upstream +588 | 0 |
| mover_admission_metadata | ok | 961 symbols known, 252 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 17 held, 17 with scan counts, 15 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 7 locked / 7 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2274 rows held, 4216356 evicted (sampled: execution:trigger_not_confirmed 289/1463908, execution:overextended 289/1283861, setup_compat:regime_STRONG_TREND 289/751389) | 0 |
| price_action_lane | ok | 26059 evaluated, 47 emitted; layer1 47 stamped / 0 blind; cooldown=3422, delta_opposed=2230, no_footprint=11255, no_sweep=6867, rr_below_floor=2238 | 0 |
| promoted_pair_integrity | ok | 17/17 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 436 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3818, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 7/6) | 7 |
| range_fade_path | ok | output +81 / upstream +588 | 0 |
| sar_alignment_crosscheck | ok | 3/972 disagreed (0.3%) | 0 |
| sar_exit_shadow | ok | output +28 / upstream +588 | 0 |
| sar_hold_arm | ok | 1803 held arms settled, 197 unscored, 67 still walking (58 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 4/98 unfetchable (4%); top cause: located bar does not contain the stamp; symbols: ADAUSDT, JCTUSDT, LINKUSDT, ONDOUSDT | 0 |
| sar_live_arms | ok | 67 arms current, none stalled; covering 1041/1041 signals (100%) | 0 |
| sar_refresh_budget | ok | 5 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 9 resolved, 85 still mid-window | 0 |
| scan_cycle | ok | last 74.69s, worst 126.77s over 299 lifetime cycles; lifetime 14 over 60s, 2 over 120s (plus 1/1 during boot warm-up, not counted); recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 18.25s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 10297 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 61s ago (1.26s to run, worst 123.28s), 52 overrun(s) of 258 cycles, TTL 900s; slowest desk=13.64s, trail_governor=12.78s, position_marks=12.29s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +1 / upstream +1 | 0 |
| strategy_edge | ok | output +122 / upstream +588 | 0 |
| structural_snap | ok | 6000/6000 measured, 34 blind, 0 levels moved (refusals: redetect_cooldown=13) | 0 |
| structural_veto_lane | ok | 74 stamped; 0 with no readable level book, 2 with clear air ahead, 43 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +588 / upstream +24 | 0 |
| tuned_variants | violating | 36 non-stamps — atr_arm_uncomputable=36 (seen=299 stamped=52 skipped=211) (streak 6/6) | 6 |
| unlock_shorts | ok | 14 open, 43 scheduled, calendar 10.4h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1511361`
- `Path funnel` emissions: `29`
- `Regime distribution` emissions: `29`
- `QUIET_SCALP_BLOCK` events: `127`
- `confidence_gate` events: `7717`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **35**
- Total REST-fallback activations: **8**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 11 | 13660 | 44024 | 66442 | 0 |
| futures_aggtrade | 20 | 16180 | 34133 | 48545 | 0 |
| futures_depth | 4 | 14251 | 26543 | 40325 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 8 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=195252] state[populated=195252] buckets[many=195198, some=54] sources[none] quality[none]
- funding_rate: presence[absent=34821, present=160431] state[empty=34821, populated=160431] buckets[few=160431, none=34821] sources[none] quality[none]
- liquidation_clusters: presence[absent=111961, present=83291] state[empty=111961, populated=83291] buckets[few=65127, none=111961, some=18164] sources[none] quality[none]
- oi_snapshot: presence[absent=34359, present=160893] state[empty=34359, populated=160893] buckets[few=231, many=159599, none=34359, some=1063] sources[none] quality[none]
- order_book: presence[absent=88881, present=106371] state[populated=106371, unavailable=88881] buckets[few=106371, none=88881] sources[book_ticker=106371, unavailable=88881] quality[none=88881, top_of_book_only=106371]
- orderblocks: presence[absent=195252] state[empty=195252] buckets[none=195252] sources[measured_dark=195252] quality[none]
- recent_ticks: presence[present=195252] state[populated=195252] buckets[many=195252] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `6.339424014091492` sec
- Median create→first breach: `5667.595058917999` sec
- Median create→terminal: `5667.595154881477` sec
- Median first breach→terminal: `7.653236389160156e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.9}, "under_180s": {"count": 1, "pct": 1.9}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 2.2948487945492655 | 2.545659244433324 | 0.9014752463698691 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 2.008865933981773 | 2.21232496565278 | 0.9080338400416805 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 1.5995859526911684 | 2.61641080871278 | 0.8735981401430766 | 0 | 6 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 5.367691222641854 | 3.0 | 1.7892304075472847 | 1 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 1.682992682831586 | 1.7024607240715053 | 0.9601917925393372 | 0 | 3 |
| MOVER_AVWAP_SCALP | 5 | 5 | 1.730170057381658 | 1.85485409116918 | 0.8959873189393925 | 0 | 4 |
| MOVER_TREND_PULLBACK | 27 | 27 | 2.8868441750056273 | 2.9886000000000004 | 1.0138426941740637 | 14 | 12 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 2.63029607293515 | 3.0 | 0.8767653576450499 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 4 | 4 | 1.4782664409880342 | 1.6578426512031137 | 0.8912021888396403 | 0 | 4 |
| TREND_PULLBACK_EMA | 2 | 2 | 2.6672621435231783 | 3.0 | 0.8890873811743928 | 0 | 2 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 4.350104821802944 | 3.442273235499661 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 1 | 2.907763396390189 | 3.013299060529474 | 1 | 0 | 0 | 0 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 6 | 3.088416937892181 | 3.199216542132144 | 1 | 0 | 0 | 3 | 0 | 2 |
| FUNDING_EXTREME_SIGNAL | 1 | 5.821995722801108 | 8.051536833962782 | 1 | 0 | 0 | 0 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 2.569306167081476 | 2.603498955994265 | 3 | 0 | 0 | 0 | 0 | 1 |
| MOVER_AVWAP_SCALP | 5 | 1.7301743449887985 | 2.4537917723631417 | 5 | 5 | 2 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 27 | 3.788001483129398 | 3.9674700000000023 | 12 | 8 | 7 | 14 | 1 | 1 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 4.585179448268811 | 3.945542394137507 | 0 | 0 | 0 | 1 | 0 | 0 |
| QUIET_COMPRESSION_BREAK | 4 | 2.8648700413673303 | 2.5662982318907757 | 0 | 0 | 0 | 2 | 0 | 2 |
| TREND_PULLBACK_EMA | 2 | 4.856854036483175 | 4.939729724576453 | 1 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 30260.737532138824 | 30260.737581014633 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.0089 | 2472.3899970054626 | 2472.3905069828033 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 0.0 | 50.0 | 0.0 | 0.0 | -1.0421 | 8401.500334858894 | 8401.50040435791 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -5.3677 | 3801.2771129608154 | 3801.277370929718 |
| LIQUIDITY_SWEEP_REVERSAL | 4 | 4 | 50.0 | 50.0 | 50.0 | 0.0 | 0.2465 | 6945.009052038193 | 6945.8512670993805 |
| MOVER_AVWAP_SCALP | 5 | 5 | 100.0 | 0.0 | 100.0 | 0.0 | 2.6706 | 5317.568699836731 | 5320.32638001442 |
| MOVER_TREND_PULLBACK | 27 | 27 | 44.4 | 29.6 | 44.4 | 0.0 | 0.7989 | 5320.925390005112 | 5324.150694847107 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.6303 | 3480.6100599765778 | 3480.610092163086 |
| QUIET_COMPRESSION_BREAK | 4 | 4 | 0.0 | 50.0 | 0.0 | 0.0 | -0.8393 | 16072.348289012909 | 16072.348338007927 |
| TREND_PULLBACK_EMA | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.875 | 2700.15014398098 | 2700.1501665115356 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 216 | 2 | 77 | 0.0 | 0.0 | None | None | 139 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 738 | 25 | 570 | 0.0 | 100.0 | 2700.15014398098 | 2700.1501665115356 | 168 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-436`
- Gating Δ: `-6390`
- No-generation Δ: `-266064`
- Fast failures Δ: `1`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -2.6856, "current_avg_pnl": 0.0, "current_win_rate": 0.0, "previous_avg_pnl": 2.6856, "previous_win_rate": 66.7, "win_rate_delta": -66.7}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -3.7537, "current_avg_pnl": -2.0089, "current_win_rate": 0.0, "previous_avg_pnl": 1.7448, "previous_win_rate": 66.7, "win_rate_delta": -66.7}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 1.0746, "current_avg_pnl": -1.0421, "current_win_rate": 0.0, "previous_avg_pnl": -2.1167, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 0.2465, "current_avg_pnl": 0.2465, "current_win_rate": 50.0, "previous_avg_pnl": 0.0, "previous_win_rate": 0.0, "win_rate_delta": 50.0}, "MEAN_REVERT": {"avg_pnl_delta": -3.8227, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": 3.8227, "previous_win_rate": 100.0, "win_rate_delta": -100.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 2.6706, "current_avg_pnl": 2.6706, "current_win_rate": 100.0, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 100.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.9407, "current_avg_pnl": 0.7989, "current_win_rate": 44.4, "previous_avg_pnl": -0.1418, "previous_win_rate": 34.2, "win_rate_delta": 10.2}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -2.4605, "current_avg_pnl": -0.8393, "current_win_rate": 0.0, "previous_avg_pnl": 1.6212, "previous_win_rate": 50.0, "win_rate_delta": -50.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -2, "geometry_changed_delta": 0, "geometry_preserved_delta": 17, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 4, "geometry_changed_delta": 0, "geometry_preserved_delta": -98, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -1935.72, "median_terminal_delta_sec": -1938.17, "sl_rate_delta": 100.0, "win_rate_delta": -100.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **MOVER_AVWAP_SCALP**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
