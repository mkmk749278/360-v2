# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, EVAL::WHALE_MOMENTUM, EVAL::OPENING_RANGE_BREAKOUT
- Top promising signals/paths: DIVERGENCE_CONTINUATION, MEAN_REVERT, BREAKDOWN_SHORT
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `3` sec (warning=False)
- Latest performance record age: `1887` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 203 | 203 | 42 | 4 | active-healthy (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 6186 | 6186 | 4887 | 24 | active-healthy (none) |
| EVAL::BREAKDOWN_SHORT | 69774 | 69741 | 53 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 55961 | 55963 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 55759 | 53911 | 2045 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 55986 | 55725 | 305 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 55748 | 55659 | 104 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 46671 | 46677 | 2 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 56030 | 56054 | 4 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 56058 | 54524 | 2199 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 75934 | 80917 | 258 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 69794 | 57416 | 18476 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::OPENING_RANGE_BREAKOUT | 55556 | 55557 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 55966 | 55932 | 52 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 55745 | 55740 | 15 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 56725 | 56208 | 705 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 55544 | 55673 | 55 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 46453 | 44937 | 1675 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::TREND_PULLBACK | 46617 | 46447 | 206 | 0 | 0 | 0 | low-sample (h1_pullback_not_confirmed) |
| EVAL::VOLUME_SURGE_BREAKOUT | 69748 | 69756 | 16 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 46680 | 46688 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1577 | 1577 | 1243 | 8 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 400 | 400 | 152 | 3 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 13 | 13 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 8656 | 8656 | 8034 | 44 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 9 | 9 | 5 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 5258 | 5258 | 4331 | 4 | active-healthy (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 700 | 700 | 129 | 25 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 47459 | 47459 | 23185 | 911 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 139 | 139 | 139 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 31 | 31 | 25 | 2 | low-sample (none) |
| RANGE_FADE | 0 | 0 | 1788 | 1788 | 951 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 175 | 175 | 53 | 4 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 738 | 738 | 474 | 19 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 81 | 81 | 43 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=69741): breakout_not_found=37325, basic_filters_failed=23348, move_not_fresh=5116, breakout_stale=2069, retest_proximity_failed=1535, volume_spike_missing=339, missing_fvg_or_orderblock=7, move_exhausted=2
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=55963): cls_disabled_merged_into_lsr=55963
- **EVAL::DIVERGENCE_CONTINUATION** (total=53911): cvd_divergence_failed=22130, basic_filters_failed=17611, h1_trend_not_aligned=8418, ema_alignment_reject=4103, retest_proximity_failed=1394, missing_fvg_or_orderblock=255
- **EVAL::FAILED_AUCTION_RECLAIM** (total=55725): auction_not_detected=32815, basic_filters_failed=16662, regime_blocked=4259, reclaim_hold_failed=1154, tail_too_small=828, rsi_reject=7
- **EVAL::FUNDING_EXTREME** (total=55659): funding_not_extreme=35341, basic_filters_failed=17081, missing_funding_rate=1197, ema_alignment_reject=944, rsi_reject=854, momentum_reject=130, cvd_divergence_failed=100, missing_fvg_or_orderblock=12
- **EVAL::LIQUIDATION_REVERSAL** (total=46677): cascade_threshold_not_met=28798, basic_filters_failed=17462, rsi_reject=209, cvd_divergence_failed=193, missing_fvg_or_orderblock=10, volume_spike_missing=5
- **EVAL::MA_CROSS_TREND_SHIFT** (total=56054): no_ma_cross=38154, basic_filters_failed=17624, ma_cross_cooldown=216, ma_cross_htf_misaligned=60
- **EVAL::MEAN_REVERT** (total=54524): no_extension=39228, basic_filters_failed=15296
- **EVAL::MOVER_AVWAP_SCALP** (total=80917): no_avwap_tag=32799, basic_filters_failed=23475, no_mover_leg=15828, avwap_slope_against=5545, avwap_reclaim_no_volume=2137, no_avwap_reclaim=1125, anchor_too_recent=8
- **EVAL::MOVER_TREND_PULLBACK** (total=57416): basic_filters_failed=23414, no_reclaim=23188, mover_run_too_small=7276, no_pullback_tag=3538
- **EVAL::OPENING_RANGE_BREAKOUT** (total=55557): feature_disabled=55557
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=55932): regime_blocked=36730, breakout_not_found=12353, basic_filters_failed=5652, adx_reject=1131, ema_alignment_reject=66
- **EVAL::QUIET_COMPRESSION_BREAK** (total=55740): regime_blocked=23430, compression_not_detected=20569, basic_filters_failed=11003, breakout_not_detected=700, volume_confirmation_failed=38
- **EVAL::RANGE_FADE** (total=56208): no_range_edge=40908, basic_filters_failed=15300
- **EVAL::SR_FLIP_RETEST** (total=55673): flip_close_not_confirmed=32480, basic_filters_failed=16644, regime_blocked=4249, retest_out_of_zone=1062, long_break_volume_thin=542, h1_break_not_confirmed=313, reclaim_hold_failed=226, wick_quality_failed=54, long_acceptance_not_held=48, ema_alignment_reject=39, whipsaw_flip=16
- **EVAL::STANDARD** (total=44937): basic_filters_failed=11768, adx_reject=10310, momentum_reject=8282, ema_alignment_reject=4195, sweeps_not_detected=4071, macd_reject=3788, htf_poi_unanchored=2482, rsi_reject=31, invalid_sl_geometry=8, mtf_reject=2
- **EVAL::TREND_PULLBACK** (total=46447): h1_pullback_not_confirmed=12368, h1_trend_not_aligned=10212, basic_filters_failed=9024, ema_alignment_reject=6867, ema_not_tested_prev=3480, no_ema_reclaim_close=1940, body_conviction_fail=937, rsi_reject=586, prev_already_below_emas=579, no_prev_low_break=164, prev_already_above_emas=90, momentum_flat=71, ema21_not_tagged=52, no_prev_high_break=40, missing_fvg_or_orderblock=21, momentum_reject=16
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=69756): breakout_not_found=37670, basic_filters_failed=23346, move_not_fresh=4321, breakout_stale=2193, retest_proximity_failed=1929, volume_spike_missing=268, missing_fvg_or_orderblock=22, move_exhausted=7
- **EVAL::WHALE_MOMENTUM** (total=46688): momentum_reject=40976, recent_ticks_insufficient=3457, basic_filters_failed=2255

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=74): context_floor=51, execution:overextended=23
- **DIVERGENCE_CONTINUATION** (total=523): setup_compat:regime_VOLATILE_UNSUITABLE=474, setup_compat:regime_BREAKOUT_EXPANSION=49
- **FAILED_AUCTION_RECLAIM** (total=730): execution:overextended=457, setup_compat:regime_STRONG_TREND=246, setup_compat:regime_VOLATILE_UNSUITABLE=27
- **FUNDING_EXTREME_SIGNAL** (total=308): execution:trigger_not_confirmed=308
- **LIQUIDATION_REVERSAL** (total=13): execution:trigger_not_confirmed=13
- **LIQUIDITY_SWEEP_REVERSAL** (total=2940): setup_compat:regime_STRONG_TREND=1270, execution:overextended=1187, execution:trigger_not_confirmed=483
- **MA_CROSS_TREND_SHIFT** (total=8): execution:overextended=4, setup_compat:regime_VOLATILE_UNSUITABLE=2, execution:trigger_not_confirmed=1, setup_compat:regime_DIRTY_RANGE=1
- **MEAN_REVERT** (total=3113): setup_compat:regime_STRONG_TREND=1581, execution:overextended=991, setup_compat:regime_WEAK_TREND=535, entry_quality=6
- **MOVER_AVWAP_SCALP** (total=524): execution:overextended=346, execution:trigger_not_confirmed=113, entry_quality=65
- **MOVER_TREND_PULLBACK** (total=25085): execution:trigger_not_confirmed=13258, execution:overextended=8306, entry_quality=3521
- **RANGE_FADE** (total=1408): setup_compat:regime_STRONG_TREND=588, setup_compat:regime_WEAK_TREND=371, setup_compat:regime_VOLATILE_UNSUITABLE=293, execution:overextended=121, context_edge=20, setup_compat:regime_BREAKOUT_EXPANSION=15
- **TREND_PULLBACK_EMA** (total=724): setup_compat:regime_CLEAN_RANGE=385, setup_compat:regime_DIRTY_RANGE=238, setup_compat:regime_VOLATILE_UNSUITABLE=53, entry_quality=48
- **VOLUME_SURGE_BREAKOUT** (total=38): execution:overextended=38

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 184693 | 46.4% |
| TRENDING_UP | 92522 | 23.3% |
| TRENDING_DOWN | 70643 | 17.8% |
| VOLATILE | 33879 | 8.5% |
| QUIET | 16010 | 4.0% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **62**
- Average confidence gap to threshold: **11.61** (samples=62) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: TRXUSDT=33, ICPUSDT=12, XMRUSDT=5, 1000SHIBUSDT=5, UNIUSDT=3, SUIUSDT=2, SOLUSDT=2

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 2 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 104 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 119 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 190 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 283 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 8 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 29 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 8 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 5 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 6 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 201 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 8 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 135 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MEAN_REVERT | filtered | min_confidence | 8 |
| MEAN_REVERT | kept | min_confidence_pass | 5 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 199 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 23 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 117 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 2531 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 42 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 6570 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 4 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 2 |
| SR_FLIP_RETEST | filtered | min_confidence | 6 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 35 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 6 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 103 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 37 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 58.10 | 61.00 | 2.90 | 20.60 | 18.30 | 20.00 | 4.00 | 18.60 |
| BREAKDOWN_SHORT | kept | 104 | 75.30 | 65.00 | -10.30 | 19.20 | 17.74 | 20.00 | 4.75 | 3.11 |
| DIVERGENCE_CONTINUATION | filtered | 119 | 50.49 | 63.95 | 13.46 | 20.81 | 19.67 | 17.97 | 1.42 | 18.58 |
| DIVERGENCE_CONTINUATION | kept | 190 | 70.23 | 65.00 | -5.23 | 21.09 | 19.38 | 18.34 | 1.97 | 1.34 |
| FAILED_AUCTION_RECLAIM | filtered | 291 | 47.85 | 63.29 | 15.44 | 22.42 | 19.05 | 20.00 | 1.89 | 10.29 |
| FAILED_AUCTION_RECLAIM | kept | 29 | 71.58 | 65.00 | -6.58 | 19.87 | 17.35 | 20.00 | 4.34 | 1.24 |
| FUNDING_EXTREME_SIGNAL | filtered | 8 | 54.82 | 63.00 | 8.18 | 21.14 | 15.10 | 17.45 | 3.25 | 3.88 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 69.08 | 65.00 | -4.08 | 20.36 | 16.40 | 17.28 | 3.00 | 1.00 |
| LIQUIDATION_REVERSAL | filtered | 6 | 68.97 | 10.00 | -58.97 | 20.97 | 8.00 | 20.00 | 6.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 209 | 57.52 | 64.04 | 6.52 | 21.09 | 18.26 | 18.61 | 3.00 | 12.08 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 135 | 69.21 | 65.00 | -4.21 | 20.76 | 18.91 | 18.36 | 2.32 | 2.24 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 50.50 | 61.00 | 10.50 | 21.20 | 14.00 | 15.80 | 0.00 | 20.00 |
| MEAN_REVERT | filtered | 8 | 53.75 | 65.00 | 11.25 | 19.35 | 14.00 | 16.90 | 0.00 | 13.95 |
| MEAN_REVERT | kept | 5 | 72.70 | 65.00 | -7.70 | 20.66 | 14.24 | 16.22 | 0.00 | 0.12 |
| MOVER_AVWAP_SCALP | filtered | 222 | 58.96 | 59.15 | 0.19 | 20.47 | 15.62 | 15.80 | 4.48 | 10.34 |
| MOVER_AVWAP_SCALP | kept | 117 | 78.10 | 65.00 | -13.10 | 19.81 | 16.08 | 15.80 | 4.40 | 4.80 |
| MOVER_TREND_PULLBACK | filtered | 2573 | 56.07 | 64.04 | 7.97 | 20.62 | 18.51 | 15.80 | 3.94 | 13.28 |
| MOVER_TREND_PULLBACK | kept | 6570 | 76.70 | 65.00 | -11.70 | 20.26 | 18.46 | 15.80 | 4.33 | 2.27 |
| QUIET_COMPRESSION_BREAK | filtered | 4 | 48.90 | 65.00 | 16.10 | 20.27 | 20.00 | 20.00 | 0.00 | 10.80 |
| QUIET_COMPRESSION_BREAK | kept | 2 | 83.75 | 65.00 | -18.75 | 20.50 | 18.60 | 20.00 | 0.00 | -3.00 |
| SR_FLIP_RETEST | filtered | 6 | 59.70 | 65.00 | 5.30 | 20.05 | 20.00 | 15.20 | 2.17 | 12.40 |
| SR_FLIP_RETEST | kept | 35 | 67.41 | 65.00 | -2.41 | 21.61 | 20.00 | 17.11 | 1.94 | 2.39 |
| TREND_PULLBACK_EMA | filtered | 6 | 61.27 | 64.17 | 2.90 | 21.53 | 19.00 | 19.20 | 4.67 | 3.32 |
| TREND_PULLBACK_EMA | kept | 103 | 75.02 | 65.00 | -10.02 | 20.41 | 19.24 | 18.05 | 4.77 | 1.75 |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 49.46 | 63.62 | 14.16 | 20.20 | 19.18 | 20.00 | 4.12 | 12.20 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 70.00 | 65.00 | -5.00 | 16.90 | 16.80 | 20.00 | 4.50 | 3.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 58.10 | 17.00 | 14.00 | 12.00 | 17.00 | 5.00 | 7.70 | 4.00 |
| BREAKDOWN_SHORT | kept | 104 | 75.30 | 17.08 | 16.42 | 12.43 | 13.11 | 4.98 | 9.65 | 4.75 |
| DIVERGENCE_CONTINUATION | filtered | 119 | 50.49 | 23.39 | 10.61 | 5.67 | 13.70 | 5.78 | 8.51 | 1.42 |
| DIVERGENCE_CONTINUATION | kept | 190 | 70.23 | 22.81 | 14.11 | 6.19 | 13.29 | 5.66 | 8.56 | 1.97 |
| FAILED_AUCTION_RECLAIM | filtered | 291 | 47.85 | 20.88 | 16.69 | 6.44 | 13.69 | 7.40 | 5.27 | 1.89 |
| FAILED_AUCTION_RECLAIM | kept | 29 | 71.58 | 24.45 | 17.03 | 5.48 | 10.52 | 5.24 | 6.26 | 4.34 |
| FUNDING_EXTREME_SIGNAL | filtered | 8 | 54.82 | 25.00 | 8.00 | 4.50 | 11.75 | 6.38 | 7.33 | 3.25 |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 69.08 | 20.20 | 14.40 | 3.60 | 11.60 | 8.70 | 8.58 | 3.00 |
| LIQUIDATION_REVERSAL | filtered | 6 | 68.97 | 25.00 | 11.67 | 13.00 | 8.00 | 3.00 | 4.80 | 6.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 209 | 57.52 | 23.98 | 14.34 | 3.96 | 12.18 | 5.08 | 7.05 | 3.00 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 135 | 69.21 | 23.19 | 14.89 | 5.27 | 12.84 | 5.87 | 7.06 | 2.32 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 50.50 | 23.00 | 14.00 | 3.00 | 14.00 | 8.50 | 8.00 | 0.00 |
| MEAN_REVERT | filtered | 8 | 53.75 | 15.00 | 14.00 | 15.00 | 13.00 | 5.00 | 5.70 | 0.00 |
| MEAN_REVERT | kept | 5 | 72.70 | 23.40 | 16.00 | 9.60 | 12.60 | 5.00 | 6.22 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 222 | 58.96 | 18.93 | 18.08 | 11.04 | 14.74 | 6.35 | 5.74 | 4.48 |
| MOVER_AVWAP_SCALP | kept | 117 | 78.10 | 19.12 | 18.15 | 11.96 | 14.50 | 6.87 | 8.81 | 4.40 |
| MOVER_TREND_PULLBACK | filtered | 2573 | 56.07 | 18.30 | 18.00 | 7.87 | 12.64 | 6.05 | 8.42 | 3.94 |
| MOVER_TREND_PULLBACK | kept | 6570 | 76.70 | 19.54 | 18.02 | 7.76 | 13.86 | 6.48 | 9.45 | 4.33 |
| QUIET_COMPRESSION_BREAK | filtered | 4 | 48.90 | 17.00 | 18.00 | 12.00 | 14.00 | 9.00 | 4.70 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 2 | 83.75 | 21.00 | 16.00 | 15.00 | 14.00 | 8.25 | 9.50 | 0.00 |
| SR_FLIP_RETEST | filtered | 6 | 59.70 | 22.33 | 18.00 | 3.00 | 14.00 | 5.00 | 7.70 | 2.17 |
| SR_FLIP_RETEST | kept | 35 | 67.41 | 22.03 | 12.29 | 4.80 | 14.09 | 7.00 | 8.51 | 1.94 |
| TREND_PULLBACK_EMA | filtered | 6 | 61.27 | 12.00 | 18.00 | 7.50 | 15.50 | 6.42 | 9.50 | 4.67 |
| TREND_PULLBACK_EMA | kept | 103 | 75.02 | 16.30 | 18.00 | 7.60 | 14.73 | 6.91 | 9.27 | 4.77 |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 49.46 | 21.76 | 16.16 | 12.32 | 13.73 | 5.00 | 3.59 | 4.12 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 70.00 | 17.00 | 18.00 | 12.00 | 11.00 | 2.50 | 8.00 | 4.50 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 2 | 58.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 10.00 | 0.00 | 0.00 | **10.00** |
| BREAKDOWN_SHORT | kept | 104 | 75.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 | 0.00 | 0.00 | **0.25** |
| DIVERGENCE_CONTINUATION | filtered | 119 | 50.49 | 0.00 | 0.00 | 4.22 | 0.00 | 0.30 | 0.40 | 0.00 | 0.00 | **4.92** |
| DIVERGENCE_CONTINUATION | kept | 190 | 70.23 | 0.00 | 0.00 | 0.58 | 0.00 | 0.11 | 0.12 | 0.00 | 0.00 | **0.81** |
| FAILED_AUCTION_RECLAIM | filtered | 291 | 47.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.49 | 0.00 | 0.00 | 0.00 | **0.49** |
| FAILED_AUCTION_RECLAIM | kept | 29 | 71.58 | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 | 0.00 | 0.00 | 0.00 | **0.25** |
| FUNDING_EXTREME_SIGNAL | filtered | 8 | 54.82 | 0.00 | 0.00 | 2.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.00** |
| FUNDING_EXTREME_SIGNAL | kept | 5 | 69.08 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDATION_REVERSAL | filtered | 6 | 68.97 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 209 | 57.52 | 0.00 | 0.00 | 1.81 | 0.00 | 0.42 | 0.24 | 0.00 | 0.00 | **2.47** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 135 | 69.21 | 0.00 | 0.00 | 0.27 | 0.00 | 0.00 | 0.19 | 0.00 | 0.00 | **0.46** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 50.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 8 | 53.75 | 0.00 | 0.00 | 0.00 | 0.00 | 13.95 | 0.00 | 0.00 | 0.00 | **13.95** |
| MEAN_REVERT | kept | 5 | 72.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 222 | 58.96 | 0.08 | 0.00 | 1.12 | 0.00 | 1.88 | 0.30 | 0.00 | 1.75 | **5.13** |
| MOVER_AVWAP_SCALP | kept | 117 | 78.10 | 0.15 | 0.00 | 1.63 | 0.00 | 0.10 | 1.89 | 0.00 | 0.34 | **4.11** |
| MOVER_TREND_PULLBACK | filtered | 2573 | 56.07 | 0.16 | 0.00 | 1.58 | 0.00 | 0.73 | 0.78 | 0.00 | 0.01 | **3.26** |
| MOVER_TREND_PULLBACK | kept | 6570 | 76.70 | 0.03 | 0.00 | 0.53 | 0.00 | 0.10 | 0.53 | 0.00 | 0.01 | **1.20** |
| QUIET_COMPRESSION_BREAK | filtered | 4 | 48.90 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 10.80 | **10.80** |
| QUIET_COMPRESSION_BREAK | kept | 2 | 83.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | filtered | 6 | 59.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 35 | 67.41 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 6 | 61.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.67 | 0.00 | 0.00 | **1.67** |
| TREND_PULLBACK_EMA | kept | 103 | 75.02 | 0.00 | 0.00 | 0.54 | 0.00 | 0.00 | 0.31 | 0.00 | 0.00 | **0.85** |
| VOLUME_SURGE_BREAKOUT | filtered | 37 | 49.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 5.12 | **5.12** |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 70.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- _matrix is cold — it fills as suppressed/shadow candidates classify (~1h windows) and emitted signals resolve; judge only after a real data window has accumulated_

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._
- _no geometry pairs classified yet — pairs stamp at every post-scoring emission/suppression and classify after ~1h of real candles_

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._
- _no recipe/rescue arms classified yet — @DSV2/@GOV stamp on gate suppressions, @TUNED on tuned-setup candidates; arms classify after ~1h of real candles_

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._
- _no SAR pairs classified yet — pairs stamp at every post-scoring emission/suppression once `sar_exit_shadow_enabled` is on, and each needs a 48h forward window before both arms resolve_

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **5** · boot grace active: False
- **ALERT** `sar_alignment_crosscheck` — 1503/25707 disagreed (5.8%) (streak 60/6) (sustained 60 cycles)
- **ALERT** `dark_resolution` — 8 of 149 open dark rows are not being advanced (worst: MORPHOUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 229/120) (sustained 229 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.61R (bound 0.3) (streak 229/6) (sustained 229 cycles)
- **ALERT** `range_fade_emission` — 282 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3737, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 10/6) (sustained 10 cycles)
- **ALERT** `tuned_variants` — 143 non-stamps — atr_arm_uncomputable=143 (seen=9302 stamped=1747 skipped=7412) (streak 188/6) (sustained 188 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 41 fed / 0 quiet / 0 never delivered of 41 subscribed; 63947481 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 35 arms current, none stalled; covering 2088/2088 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 48m ago | 0 |
| atr_trail_live_arms | ok | 71 arms current, none stalled; covering 1092/1092 signals (100%) | 0 |
| auto_dispatch | ok | 64 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=64. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 234/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 44059.70 | 0 |
| candle_coverage | ok | 86/86 symbols with ≥20 15m candles, 86/86 updated within 45m [fresh=86; 70 Tier-1 futures + 16 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1810 dup bars, 0 undedupable; ws 0 out-of-order, 195 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 67 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +119 / upstream +23 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 2559/2578 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 2 promoted today, nothing refused | 0 |
| dark_resolution | violating | 8 of 149 open dark rows are not being advanced (worst: MORPHOUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 229/120) | 229 |
| dark_sar_arms | ok | no open arms; covering 2527/2546 signals (99%) | 0 |
| depth_feed | ok | 41/41 books fresh (stale 0, never 0, thin 0); 11559509 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 70 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.61R (bound 0.3) (streak 229/6) | 229 |
| emission_controller | ok | last cycle 379s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=393, MOVER_AVWAP_SCALP=269, MOVER_TREND_PULLBACK=4868, RANGE_FADE=271, TREND_PULLBACK_EMA=199), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=129, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 1/6) | 1 |
| firestore_read_budget | ok | 1,301 reads/day of 50,000 [engine 1,301, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4920 sealed bars over 41 symbols; 1537 incomplete, 3 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +12 / upstream +514 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 97599 frozen value(s) avoided; 309478 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.30R over n=6407 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +62 / upstream +514 | 0 |
| mover_admission_metadata | ok | 961 symbols known, 252 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 16 held, 16 with scan counts, 12 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2263 rows held, 4192745 evicted (sampled: execution:trigger_not_confirmed 284/1455944, execution:overextended 284/1275803, setup_compat:regime_STRONG_TREND 283/746825) | 0 |
| price_action_lane | ok | 494538 evaluated, 648 emitted; layer1 648 stamped / 0 blind; cooldown=52307, delta_opposed=54378, no_footprint=224160, no_opposing_target=1330, no_sweep=111964, rr_below_floor=49751 | 0 |
| promoted_pair_integrity | ok | 16/16 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 282 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.19R over n=3737, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 10/6) | 10 |
| range_fade_path | violating | upstream +514 but output +0 (streak 1/72) | 1 |
| sar_alignment_crosscheck | violating | 1503/25707 disagreed (5.8%) (streak 60/6) | 60 |
| sar_exit_shadow | ok | output +8 / upstream +514 | 0 |
| sar_hold_arm | ok | 1800 held arms settled, 200 unscored, 71 still walking (60 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 6/91 unfetchable (7%); top cause: located bar does not contain the stamp; symbols: BLESSUSDT, DOTUSDT, SOLUSDT, UAIUSDT, ZEREBROUSDT | 0 |
| sar_live_arms | ok | 71 arms current, none stalled; covering 1093/1093 signals (100%) | 0 |
| sar_refresh_budget | ok | 22 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 491 records await one (85 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 71.79s, worst 231.08s over 4990 lifetime cycles; lifetime 288 over 60s, 64 over 120s; recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 5.46s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 205585 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 6m ago | 0 |
| snapshot_writer | ok | last cycle 5s ago (63.61s to run, worst 149.45s), 1010 overrun(s) of 4895 cycles, TTL 900s; slowest desk=8.56s, signals=0.14s, activity=0.11s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=269, gate reads=0, withheld=269) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +142 / upstream +514 | 0 |
| structural_snap | ok | 6000/6000 measured, 34 blind, 0 levels moved (refusals: redetect_cooldown=1044) | 0 |
| structural_veto_lane | ok | 2303 stamped; 0 with no readable level book, 83 with clear air ahead, 1613 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +514 / upstream +23 | 0 |
| tuned_variants | violating | 143 non-stamps — atr_arm_uncomputable=143 (seen=9302 stamped=1747 skipped=7412) (streak 188/6) | 188 |
| unlock_shorts | ok | 12 open, 45 scheduled, calendar 5.5h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `2137314`
- `Path funnel` emissions: `41`
- `Regime distribution` emissions: `41`
- `QUIET_SCALP_BLOCK` events: `62`
- `confidence_gate` events: `10788`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **25**
- Total REST-fallback activations: **4**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 5 | 13004 | 34617 | 38169 | 0 |
| futures_aggtrade | 20 | 12031 | 25611 | 32331 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 4 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=262483] state[populated=262483] buckets[many=262483] sources[none] quality[none]
- funding_rate: presence[absent=55829, present=206654] state[empty=55829, populated=206654] buckets[few=206654, none=55829] sources[none] quality[none]
- liquidation_clusters: presence[absent=142920, present=119563] state[empty=142920, populated=119563] buckets[few=81769, none=142920, some=37794] sources[none] quality[none]
- oi_snapshot: presence[absent=55829, present=206654] state[empty=55829, populated=206654] buckets[few=175, many=205660, none=55829, some=819] sources[none] quality[none]
- order_book: presence[absent=109821, present=152662] state[populated=152662, unavailable=109821] buckets[few=152662, none=109821] sources[book_ticker=152662, unavailable=109821] quality[none=109821, top_of_book_only=152662]
- orderblocks: presence[absent=262483] state[empty=262483] buckets[none=262483] sources[measured_dark=262483] quality[none]
- recent_ticks: presence[present=262483] state[populated=262483] buckets[many=262483] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.537231922149658` sec
- Median create→first breach: `4635.868350028992` sec
- Median create→terminal: `4638.322100162506` sec
- Median first breach→terminal: `7.390975952148438e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 1.573938960770473 | 3.0 | 0.5246463202568243 | 0 | 3 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 1.3659475093892854 | 3.0 | 0.45531583646309515 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 2.5306795166126497 | 2.7657156587260836 | 0.9174251347514286 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 1.8327662974482906 | 2.87156342906182 | 0.6245492432433957 | 0 | 2 |
| MEAN_REVERT | 3 | 3 | 2.544173635742412 | 3.0 | 0.9010029018882508 | 0 | 3 |
| MOVER_TREND_PULLBACK | 37 | 37 | 4.010667817688175 | 3.0 | 1.3368892725627248 | 27 | 10 |
| QUIET_COMPRESSION_BREAK | 2 | 2 | 1.913188529877176 | 2.050135320651105 | 0.9251672346799242 | 0 | 2 |
| TREND_PULLBACK_EMA | 1 | 1 | 2.807205653689426 | 3.0 | 0.9357352178964753 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 5.460750853242318 | 4.349341784495377 | 0 | 0 | 0 | 1 | 1 | 2 |
| DIVERGENCE_CONTINUATION | 3 | 4.540540540540536 | 4.120879120879125 | 0 | 0 | 0 | 1 | 1 | 2 |
| FAILED_AUCTION_RECLAIM | 2 | 4.071457003220234 | 3.7960192749189616 | 1 | 0 | 0 | 1 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 4.463961131637447 | 3.7494069016540994 | 1 | 0 | 0 | 1 | 0 | 0 |
| MEAN_REVERT | 3 | 3.8866553555621133 | 3.816260453613618 | 1 | 1 | 0 | 2 | 1 | 0 |
| MOVER_TREND_PULLBACK | 37 | 7.800743359622866 | 4.00065234941658 | 6 | 2 | 0 | 30 | 2 | 1 |
| QUIET_COMPRESSION_BREAK | 2 | 3.9964959973820866 | 2.869782794815771 | 0 | 0 | 0 | 2 | 0 | 0 |
| TREND_PULLBACK_EMA | 1 | 4.187026602996329 | 4.210808480534118 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 66.7 | 0.0 | 66.7 | 0.0 | 2.6856 | 4195.282769203186 | 4195.282814025879 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 66.7 | 33.3 | 66.7 | 0.0 | 1.7448 | 7827.779736042023 | 7832.75884604454 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 0.0 | 50.0 | 0.0 | 0.0 | -1.3335 | 7736.82376396656 | 7736.823804974556 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12645.902895092964 | 12645.902943015099 |
| MEAN_REVERT | 3 | 3 | 100.0 | 0.0 | 100.0 | 0.0 | 3.8227 | 7806.098012924194 | 7811.381402015686 |
| MOVER_TREND_PULLBACK | 37 | 37 | 35.1 | 51.4 | 35.1 | 0.0 | -0.1612 | 3058.184638977051 | 3058.507616043091 |
| QUIET_COMPRESSION_BREAK | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 1.6212 | 19178.04414987564 | 19178.394174933434 |
| TREND_PULLBACK_EMA | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 4.2108 | 4635.868350028992 | 4638.322100162506 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 175 | 4 | 53 | 0.0 | 0.0 | None | None | 122 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 738 | 19 | 474 | 100.0 | 0.0 | 4635.868350028992 | 4638.322100162506 | 264 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-13`
- Gating Δ: `-759`
- No-generation Δ: `181383`
- Fast failures Δ: `-2`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 0.4513, "current_avg_pnl": 2.6856, "current_win_rate": 66.7, "previous_avg_pnl": 2.2343, "previous_win_rate": 75.0, "win_rate_delta": -8.3}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.7505, "current_avg_pnl": 1.7448, "current_win_rate": 66.7, "previous_avg_pnl": 0.9943, "previous_win_rate": 33.3, "win_rate_delta": 33.4}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.1064, "current_avg_pnl": -1.3335, "current_win_rate": 0.0, "previous_avg_pnl": -1.4399, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MEAN_REVERT": {"avg_pnl_delta": 3.8227, "current_avg_pnl": 3.8227, "current_win_rate": 100.0, "previous_avg_pnl": 0.0, "previous_win_rate": 0.0, "win_rate_delta": 100.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -1.5067, "current_avg_pnl": -0.1612, "current_win_rate": 35.1, "previous_avg_pnl": 1.3455, "previous_win_rate": 38.7, "win_rate_delta": -3.6}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -2, "geometry_changed_delta": 0, "geometry_preserved_delta": -50, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -65, "geometry_changed_delta": 0, "geometry_preserved_delta": -289, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 4635.87, "median_terminal_delta_sec": 4638.32, "sl_rate_delta": 0.0, "win_rate_delta": 100.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **DIVERGENCE_CONTINUATION**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
