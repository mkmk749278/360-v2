# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: LIQUIDITY_SWEEP_REVERSAL, MOVER_TREND_PULLBACK, QUIET_COMPRESSION_BREAK
- Top promising signals/paths: none
- Recommended next investigation target: **LIQUIDITY_SWEEP_REVERSAL**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `2` sec (warning=False)
- Latest performance record age: `1086` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 152 | 152 | 144 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 10183 | 10183 | 9234 | 12 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 70245 | 70258 | 32 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 71367 | 71368 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 70802 | 67807 | 3544 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 71406 | 70600 | 890 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 70721 | 70520 | 238 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 59717 | 59735 | 0 | 0 | 0 | 0 | non-generating (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 71499 | 71535 | 14 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 71553 | 69352 | 3206 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 74541 | 81120 | 884 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 70298 | 63836 | 10635 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 70373 | 70374 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 71378 | 71399 | 1 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 70762 | 70672 | 123 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 72566 | 70449 | 2951 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 70382 | 70529 | 188 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 59185 | 56744 | 2857 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 59608 | 59277 | 430 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 70192 | 70232 | 11 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 59740 | 59764 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2494 | 2494 | 2227 | 7 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 710 | 710 | 275 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 6 | 6 | 6 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 14079 | 14079 | 13464 | 33 | active-low-quality (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 22 | 22 | 3 | 4 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 7403 | 7403 | 5633 | 3 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 2083 | 2083 | 457 | 47 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 24860 | 24860 | 9858 | 456 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 1 | 1 | 0 | 1 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 671 | 671 | 357 | 47 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 6892 | 6892 | 6307 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 573 | 573 | 221 | 7 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1727 | 1727 | 1452 | 25 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 57 | 57 | 16 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=70258): breakout_not_found=30378, basic_filters_failed=23227, move_not_fresh=12571, breakout_stale=2798, retest_proximity_failed=1070, volume_spike_missing=209, move_exhausted=3, missing_fvg_or_orderblock=2
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=71368): cls_disabled_merged_into_lsr=71368
- **EVAL::DIVERGENCE_CONTINUATION** (total=67807): cvd_divergence_failed=27580, basic_filters_failed=20488, h1_trend_not_aligned=12997, ema_alignment_reject=5670, retest_proximity_failed=581, missing_fvg_or_orderblock=491
- **EVAL::FAILED_AUCTION_RECLAIM** (total=70600): auction_not_detected=42935, basic_filters_failed=20133, reclaim_hold_failed=3339, tail_too_small=2238, regime_blocked=1940, rsi_reject=15
- **EVAL::FUNDING_EXTREME** (total=70520): funding_not_extreme=46786, basic_filters_failed=20440, ema_alignment_reject=2059, rsi_reject=754, momentum_reject=201, cvd_divergence_failed=156, missing_funding_rate=94, missing_fvg_or_orderblock=30
- **EVAL::LIQUIDATION_REVERSAL** (total=59735): cascade_threshold_not_met=39230, basic_filters_failed=20140, cvd_divergence_failed=184, rsi_reject=174, missing_fvg_or_orderblock=4, volume_spike_missing=3
- **EVAL::MA_CROSS_TREND_SHIFT** (total=71535): no_ma_cross=49427, basic_filters_failed=20516, ma_cross_cooldown=963, ma_cross_htf_misaligned=629
- **EVAL::MEAN_REVERT** (total=69352): no_extension=55499, basic_filters_failed=13853
- **EVAL::MOVER_AVWAP_SCALP** (total=81120): no_avwap_tag=34272, basic_filters_failed=23521, no_mover_leg=16425, avwap_slope_against=4012, avwap_reclaim_no_volume=1551, no_avwap_reclaim=1294, anchor_too_recent=45
- **EVAL::MOVER_TREND_PULLBACK** (total=63836): mover_run_too_small=27338, basic_filters_failed=23380, no_reclaim=11248, no_pullback_tag=1870
- **EVAL::OPENING_RANGE_BREAKOUT** (total=70374): feature_disabled=70374
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=71399): regime_blocked=46448, breakout_not_found=17043, basic_filters_failed=5236, adx_reject=2617, ema_alignment_reject=55
- **EVAL::QUIET_COMPRESSION_BREAK** (total=70672): regime_blocked=26739, compression_not_detected=22231, basic_filters_failed=14884, breakout_not_detected=6333, volume_confirmation_failed=461, rsi_reject=19, missing_fvg_or_orderblock=5
- **EVAL::RANGE_FADE** (total=70449): no_range_edge=56590, basic_filters_failed=13859
- **EVAL::SR_FLIP_RETEST** (total=70529): flip_close_not_confirmed=42061, basic_filters_failed=20099, h1_break_not_confirmed=2377, regime_blocked=1935, retest_out_of_zone=1920, long_break_volume_thin=1270, reclaim_hold_failed=567, ema_alignment_reject=122, wick_quality_failed=64, whipsaw_flip=59, long_acceptance_not_held=30, missing_fvg_or_orderblock=25
- **EVAL::STANDARD** (total=56744): momentum_reject=19155, adx_reject=12860, basic_filters_failed=11112, sweeps_not_detected=5407, macd_reject=4062, ema_alignment_reject=3198, htf_poi_unanchored=859, invalid_sl_geometry=66, rsi_reject=22, mtf_reject=3
- **EVAL::TREND_PULLBACK** (total=59277): h1_trend_not_aligned=14661, h1_pullback_not_confirmed=12629, basic_filters_failed=11013, ema_alignment_reject=6442, ema_not_tested_prev=4535, no_ema_reclaim_close=3376, body_conviction_fail=2560, rsi_reject=2437, prev_already_below_emas=775, no_prev_low_break=469, momentum_flat=111, no_prev_high_break=102, prev_already_above_emas=99, ema21_not_tagged=28, momentum_reject=20, missing_fvg_or_orderblock=20
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=70232): breakout_not_found=39612, basic_filters_failed=23223, move_not_fresh=4892, breakout_stale=1832, retest_proximity_failed=533, volume_spike_missing=118, move_exhausted=18, missing_fvg_or_orderblock=4
- **EVAL::WHALE_MOMENTUM** (total=59764): momentum_reject=49763, recent_ticks_insufficient=7969, basic_filters_failed=2032

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=7): execution:overextended=7
- **DIVERGENCE_CONTINUATION** (total=181): setup_compat:regime_VOLATILE_UNSUITABLE=149, setup_compat:regime_BREAKOUT_EXPANSION=32
- **FAILED_AUCTION_RECLAIM** (total=512): setup_compat:regime_STRONG_TREND=313, execution:overextended=173, setup_compat:regime_VOLATILE_UNSUITABLE=26
- **FUNDING_EXTREME_SIGNAL** (total=572): execution:trigger_not_confirmed=572
- **LIQUIDATION_REVERSAL** (total=6): execution:trigger_not_confirmed=6
- **LIQUIDITY_SWEEP_REVERSAL** (total=2919): execution:trigger_not_confirmed=1258, setup_compat:regime_STRONG_TREND=884, execution:overextended=777
- **MA_CROSS_TREND_SHIFT** (total=13): setup_compat:regime_CLEAN_RANGE=5, setup_compat:regime_DIRTY_RANGE=5, execution:trigger_not_confirmed=2, execution:overextended=1
- **MEAN_REVERT** (total=4629): setup_compat:regime_WEAK_TREND=2401, setup_compat:regime_STRONG_TREND=1790, execution:overextended=421, entry_quality=17
- **MOVER_AVWAP_SCALP** (total=1135): execution:overextended=670, entry_quality=247, execution:trigger_not_confirmed=218
- **MOVER_TREND_PULLBACK** (total=11178): execution:trigger_not_confirmed=5860, execution:overextended=3051, entry_quality=2267
- **QUIET_COMPRESSION_BREAK** (total=16): execution:trigger_not_confirmed=16
- **RANGE_FADE** (total=3892): setup_compat:regime_STRONG_TREND=1723, setup_compat:regime_WEAK_TREND=1310, setup_compat:regime_VOLATILE_UNSUITABLE=471, execution:overextended=387, context_edge=1
- **TREND_PULLBACK_EMA** (total=1614): setup_compat:regime_CLEAN_RANGE=1142, setup_compat:regime_DIRTY_RANGE=317, entry_quality=85, setup_compat:regime_VOLATILE_UNSUITABLE=70
- **VOLUME_SURGE_BREAKOUT** (total=1): execution:overextended=1

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 138966 | 37.1% |
| QUIET | 92441 | 24.7% |
| TRENDING_DOWN | 82743 | 22.1% |
| TRENDING_UP | 44922 | 12.0% |
| VOLATILE | 15712 | 4.2% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **273**
- Average confidence gap to threshold: **8.14** (samples=273) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ADAUSDT=72, DOTUSDT=27, XRPUSDT=19, AAVEUSDT=14, LINKUSDT=13, TRUMPUSDT=13, ENAUSDT=12, SUIUSDT=11, 1000PEPEUSDT=11, HYPEUSDT=10

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 8 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 203 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 2 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 67 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 53 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 8 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 41 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 37 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 4 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 63 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 13 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 128 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 6 |
| MEAN_REVERT | filtered | min_confidence | 14 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 16 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 218 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 45 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 4 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 741 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1318 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 119 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 6631 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 1 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 60 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 57 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 129 |
| SR_FLIP_RETEST | filtered | min_confidence | 60 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 14 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 27 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 25 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 6 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 69 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 40 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 8 | 76.66 | 65.00 | -11.66 | 20.84 | 16.50 | 20.00 | 4.38 | 3.23 |
| DIVERGENCE_CONTINUATION | filtered | 205 | 55.90 | 64.76 | 8.86 | 20.27 | 19.62 | 17.29 | 0.49 | 12.07 |
| DIVERGENCE_CONTINUATION | kept | 67 | 70.08 | 65.00 | -5.08 | 20.66 | 19.70 | 17.20 | 1.69 | 1.24 |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 56.31 | 64.21 | 7.90 | 20.80 | 19.57 | 20.00 | 3.04 | 6.87 |
| FAILED_AUCTION_RECLAIM | kept | 41 | 67.95 | 65.00 | -2.95 | 20.60 | 19.07 | 20.00 | 4.28 | 3.27 |
| FUNDING_EXTREME_SIGNAL | filtered | 41 | 50.82 | 63.15 | 12.33 | 20.02 | 14.56 | 17.66 | 3.32 | 7.13 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 64.70 | 65.00 | 0.30 | 20.20 | 14.00 | 17.00 | 5.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 76 | 59.44 | 64.89 | 5.45 | 20.27 | 18.66 | 17.21 | 1.71 | 11.23 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 69.43 | 65.00 | -4.43 | 20.09 | 18.56 | 17.40 | 2.06 | 0.33 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 70.22 | 65.00 | -5.22 | 21.67 | 19.05 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 16 | 62.70 | 65.00 | 2.30 | 23.31 | 16.80 | 14.90 | 0.00 | 6.60 |
| MEAN_REVERT | kept | 16 | 77.96 | 65.00 | -12.96 | 23.39 | 14.79 | 16.43 | 0.00 | 0.38 |
| MOVER_AVWAP_SCALP | filtered | 267 | 55.83 | 64.04 | 8.21 | 21.06 | 16.59 | 15.80 | 4.27 | 13.62 |
| MOVER_AVWAP_SCALP | kept | 741 | 78.75 | 65.00 | -13.75 | 20.20 | 17.15 | 15.80 | 4.26 | 3.68 |
| MOVER_TREND_PULLBACK | filtered | 1437 | 58.21 | 64.68 | 6.47 | 19.88 | 18.78 | 15.80 | 4.05 | 15.98 |
| MOVER_TREND_PULLBACK | kept | 6631 | 76.64 | 65.00 | -11.64 | 20.39 | 18.79 | 15.80 | 4.28 | 1.06 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 81.50 | 65.00 | -16.50 | 21.20 | 20.00 | 20.00 | 4.50 | 0.00 |
| QUIET_COMPRESSION_BREAK | filtered | 117 | 57.64 | 64.83 | 7.19 | 21.42 | 19.08 | 20.00 | 0.00 | 4.53 |
| QUIET_COMPRESSION_BREAK | kept | 129 | 77.99 | 65.00 | -12.99 | 21.54 | 19.35 | 20.00 | 0.00 | 1.97 |
| SR_FLIP_RETEST | filtered | 74 | 58.25 | 64.68 | 6.43 | 22.06 | 20.00 | 15.66 | 1.85 | 13.04 |
| SR_FLIP_RETEST | kept | 27 | 68.34 | 65.00 | -3.34 | 21.19 | 20.00 | 15.57 | 1.93 | 2.19 |
| TREND_PULLBACK_EMA | filtered | 31 | 60.28 | 64.10 | 3.82 | 21.41 | 19.90 | 18.18 | 5.26 | 9.32 |
| TREND_PULLBACK_EMA | kept | 69 | 78.54 | 65.00 | -13.54 | 22.00 | 19.96 | 17.22 | 5.09 | 0.88 |
| VOLUME_SURGE_BREAKOUT | filtered | 40 | 57.00 | 62.70 | 5.70 | 19.77 | 18.00 | 20.00 | 4.66 | 8.47 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 89.00 | 65.00 | -24.00 | 16.40 | 14.80 | 20.00 | 6.00 | 3.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 8 | 76.66 | 17.00 | 17.00 | 14.62 | 13.62 | 3.44 | 9.84 | 4.38 |
| DIVERGENCE_CONTINUATION | filtered | 205 | 55.90 | 21.25 | 16.34 | 5.71 | 12.25 | 5.63 | 7.98 | 0.49 |
| DIVERGENCE_CONTINUATION | kept | 67 | 70.08 | 21.90 | 14.27 | 6.67 | 12.70 | 5.50 | 9.36 | 1.69 |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 56.31 | 23.79 | 15.97 | 5.75 | 11.80 | 5.52 | 5.91 | 3.04 |
| FAILED_AUCTION_RECLAIM | kept | 41 | 67.95 | 19.00 | 17.61 | 4.02 | 11.88 | 7.77 | 7.02 | 4.28 |
| FUNDING_EXTREME_SIGNAL | filtered | 41 | 50.82 | 24.22 | 14.10 | 4.61 | 11.66 | 7.63 | 3.78 | 3.32 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 64.70 | 25.00 | 18.00 | 9.00 | 12.00 | 10.00 | 0.70 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 76 | 59.44 | 22.76 | 14.11 | 5.49 | 13.21 | 5.45 | 7.99 | 1.71 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 69.43 | 22.48 | 14.58 | 5.04 | 12.70 | 5.93 | 7.01 | 2.06 |
| MA_CROSS_TREND_SHIFT | kept | 6 | 70.22 | 23.67 | 14.00 | 4.00 | 14.50 | 6.50 | 7.55 | 0.00 |
| MEAN_REVERT | filtered | 16 | 62.70 | 17.00 | 18.00 | 12.00 | 13.00 | 5.00 | 4.30 | 0.00 |
| MEAN_REVERT | kept | 16 | 77.96 | 24.50 | 14.50 | 14.06 | 13.00 | 5.00 | 7.28 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 267 | 55.83 | 20.18 | 18.05 | 11.60 | 13.59 | 5.85 | 5.06 | 4.27 |
| MOVER_AVWAP_SCALP | kept | 741 | 78.75 | 19.87 | 18.00 | 13.13 | 13.21 | 6.13 | 7.98 | 4.26 |
| MOVER_TREND_PULLBACK | filtered | 1437 | 58.21 | 17.84 | 18.01 | 7.78 | 12.52 | 6.42 | 8.78 | 4.05 |
| MOVER_TREND_PULLBACK | kept | 6631 | 76.64 | 19.33 | 18.00 | 8.07 | 12.55 | 6.82 | 8.79 | 4.28 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 81.50 | 17.00 | 18.00 | 15.00 | 14.00 | 5.00 | 8.00 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 117 | 57.64 | 19.46 | 16.05 | 11.95 | 14.03 | 6.97 | 5.46 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 129 | 77.99 | 21.22 | 17.32 | 13.28 | 14.00 | 6.72 | 7.87 | 0.00 |
| SR_FLIP_RETEST | filtered | 74 | 58.25 | 20.89 | 16.11 | 4.58 | 14.27 | 6.24 | 7.35 | 1.85 |
| SR_FLIP_RETEST | kept | 27 | 68.34 | 19.96 | 17.26 | 4.11 | 14.22 | 5.00 | 8.16 | 1.93 |
| TREND_PULLBACK_EMA | filtered | 31 | 60.28 | 16.29 | 18.00 | 7.79 | 14.68 | 5.32 | 9.03 | 5.26 |
| TREND_PULLBACK_EMA | kept | 69 | 78.54 | 18.99 | 18.00 | 7.59 | 14.33 | 7.71 | 8.19 | 5.09 |
| VOLUME_SURGE_BREAKOUT | filtered | 40 | 57.00 | 24.60 | 15.90 | 13.57 | 13.70 | 5.00 | 3.03 | 4.66 |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 89.00 | 25.00 | 20.00 | 12.00 | 14.00 | 5.00 | 10.00 | 6.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 8 | 76.66 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.00** |
| DIVERGENCE_CONTINUATION | filtered | 205 | 55.90 | 0.00 | 0.00 | 0.89 | 0.00 | 1.10 | 0.24 | 0.00 | 0.00 | **2.23** |
| DIVERGENCE_CONTINUATION | kept | 67 | 70.08 | 0.00 | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.57** |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 56.31 | 0.00 | 0.00 | 0.39 | 0.00 | 0.20 | 0.00 | 0.00 | 0.00 | **0.59** |
| FAILED_AUCTION_RECLAIM | kept | 41 | 67.95 | 0.00 | 0.00 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.20** |
| FUNDING_EXTREME_SIGNAL | filtered | 41 | 50.82 | 0.00 | 0.00 | 1.21 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.21** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 64.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 76 | 59.44 | 0.00 | 0.00 | 7.26 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **7.26** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 128 | 69.43 | 0.00 | 0.00 | 0.12 | 0.00 | 0.00 | 0.05 | 0.00 | 0.00 | **0.17** |
| MA_CROSS_TREND_SHIFT | kept | 6 | 70.22 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 16 | 62.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.60 | **6.60** |
| MEAN_REVERT | kept | 16 | 77.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.38 | **0.38** |
| MOVER_AVWAP_SCALP | filtered | 267 | 55.83 | 0.34 | 0.00 | 0.71 | 0.00 | 4.93 | 0.21 | 0.00 | 3.10 | **9.29** |
| MOVER_AVWAP_SCALP | kept | 741 | 78.75 | 0.02 | 0.00 | 0.03 | 0.00 | 2.83 | 0.07 | 0.00 | 0.06 | **3.01** |
| MOVER_TREND_PULLBACK | filtered | 1437 | 58.21 | 0.00 | 0.00 | 2.13 | 0.00 | 1.43 | 0.09 | 0.00 | 0.01 | **3.66** |
| MOVER_TREND_PULLBACK | kept | 6631 | 76.64 | 0.00 | 0.00 | 0.15 | 0.00 | 0.21 | 0.02 | 0.00 | 0.00 | **0.38** |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 81.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 117 | 57.64 | 1.38 | 0.00 | 0.86 | 0.00 | 0.00 | 0.62 | 0.00 | 1.42 | **4.28** |
| QUIET_COMPRESSION_BREAK | kept | 129 | 77.99 | 0.00 | 0.00 | 0.29 | 0.00 | 0.20 | 0.64 | 0.00 | 0.08 | **1.21** |
| SR_FLIP_RETEST | filtered | 74 | 58.25 | 0.00 | 0.00 | 2.49 | 0.00 | 0.00 | 0.00 | 0.00 | 1.22 | **3.71** |
| SR_FLIP_RETEST | kept | 27 | 68.34 | 0.00 | 0.00 | 0.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.65** |
| TREND_PULLBACK_EMA | filtered | 31 | 60.28 | 0.00 | 0.00 | 1.14 | 0.00 | 4.18 | 0.00 | 0.00 | 0.00 | **5.32** |
| TREND_PULLBACK_EMA | kept | 69 | 78.54 | 0.00 | 0.00 | 0.35 | 0.00 | 0.17 | 0.00 | 0.00 | 0.00 | **0.52** |
| VOLUME_SURGE_BREAKOUT | filtered | 40 | 57.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4.86 | **4.86** |
| VOLUME_SURGE_BREAKOUT | kept | 1 | 89.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **10773 held of 14084 seen** across 19 strategies; 246 cells past the sample floor; **62 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 6416 | 41/6375/0 | 46% | -0.09 | LONDON/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MAJOR (+1.23R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 1369 | 0/1369/0 | 50% | -0.21 | OVERLAP/QUIET/NORMAL/BTC_FALLING (+1.00R) | LONDON/MARKUP/CASCADE/BTC_NEUTRAL (-1.08R) |
| QUIET_COMPRESSION_BREAK | 502 | 26/476/0 | 57% | -0.00 | ASIA/RANGE/NORMAL/BTC_NEUTRAL (+0.39R) | LONDON/QUIET/NORMAL/BTC_FALLING (-0.58R) |
| DIVERGENCE_CONTINUATION | 488 | 2/486/0 | 73% | +0.38 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | ASIA/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-0.86R) |
| SHADOW_RANGE_FADE | 298 | 0/0/298 | 30% | -0.33 | LONDON/MARKDOWN/NORMAL/BTC_FALLING (-0.71R) | LONDON/MARKDOWN/NORMAL/BTC_FALLING (-0.71R) |
| SHADOW_FUNDING_FADE | 285 | 0/0/285 | 33% | -0.45 | ASIA/RANGE/NORMAL/BTC_NEUTRAL (+0.32R) | NY/QUIET/COMPRESSED/BTC_FALLING (-0.81R) |
| LIQUIDITY_SWEEP_REVERSAL | 282 | 12/270/0 | 46% | -0.11 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | ASIA/RANGE/NORMAL/BTC_NEUTRAL (-1.06R) |
| TREND_PULLBACK_EMA | 254 | 0/254/0 | 61% | +0.15 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | LONDON/MARKDOWN/NORMAL/BTC_FALLING (+0.86R) |
| SHADOW_MEAN_REVERT | 252 | 0/0/252 | 45% | -0.08 | — | — |
| SR_FLIP_RETEST | 172 | 0/172/0 | 51% | -0.19 | NY/RANGE/NORMAL/BTC_NEUTRAL (-0.62R) | NY/RANGE/NORMAL/BTC_NEUTRAL (-0.62R) |
| FAILED_AUCTION_RECLAIM | 144 | 4/140/0 | 24% | -0.49 | ASIA/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (-0.37R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| MEAN_REVERT | 100 | 2/98/0 | 78% | +0.55 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL (+0.80R) | OVERLAP/RANGE/EXPANDED/BTC_FALLING (+0.80R) |
| FUNDING_EXTREME_SIGNAL | 88 | 0/88/0 | 18% | -0.72 | — | — |
| VOLUME_SURGE_BREAKOUT | 80 | 0/80/0 | 42% | -0.58 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (+0.09R) | LONDON/VOLATILE_EXPANSION/CASCADE/BTC_FALLING (-1.14R) |
| BREAKDOWN_SHORT | 16 | 2/14/0 | 88% | -0.09 | — | — |
| SHADOW_CASCADE_REVERSAL | 15 | 0/0/15 | 67% | +0.08 | — | — |
| MA_CROSS_TREND_SHIFT | 8 | 4/4/0 | 50% | -0.50 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 2 | 2/0/0 | 100% | +1.45 | — | — |
| RANGE_FADE | 2 | 0/2/0 | 0% | -0.21 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `MOVER_TREND_PULLBACK @ LONDON/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MAJOR` +1.23R (n=43, STRONG)
- **Weakest cells**: `MOVER_TREND_PULLBACK @ OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR` -1.26R (n=15, NEGATIVE); `FAILED_AUCTION_RECLAIM @ ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN` -1.18R (n=23, NEGATIVE); `FAILED_AUCTION_RECLAIM @ ASIA/MARKUP/CASCADE/BTC_NEUTRAL` -1.18R (n=23, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| SR_FLIP_RETEST | 18 | 44% / -0.34R | 18 | 50% / -0.13R | +0.21 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 52 | 60% / -0.13R | 52 | 67% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 541 | 53% / -0.09R | 541 | 57% / -0.00R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 17 | 35% / -0.28R | 17 | 35% / -0.20R | +0.09 | **ATR** |
| DIVERGENCE_CONTINUATION | 40 | 57% / +0.10R | 40 | 68% / +0.04R | -0.06 | **FIXED** |
| MOVER_AVWAP_SCALP | 48 | 58% / -0.04R | 48 | 62% / -0.00R | +0.04 | **ATR** |
| QUIET_COMPRESSION_BREAK | 73 | 49% / -0.02R | 73 | 49% / -0.04R | -0.02 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 4 | 50% / -0.15R | 4 | 50% / -0.09R | — | **MEASURING** |
| TREND_PULLBACK_EMA | 14 | 50% / -0.13R | 14 | 50% / -0.09R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 8 | 38% / -0.43R | 8 | 38% / -0.30R | — | **MEASURING** |
| MEAN_REVERT | 7 | 86% / +0.71R | 7 | 86% / +0.92R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.55R | 3 | 33% / -0.09R | — | **MEASURING** |
| RANGE_FADE | 1 | 0% / -0.19R | 1 | 0% / -0.16R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 100% / +0.01R | 1 | 100% / +0.01R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 796 | 26% | -0.16R | 120 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 48 | 65% | +0.05R | 31 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 2 | 0% | -0.12R | 2 | MEASURING |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 462 | 35% / -0.11R | +0.70 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 41 | 41% / +0.01R | +0.66 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 63 | 46% / -0.04R | +0.43 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 18 | 50% / -0.02R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 50 | 56% / +0.00R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 13 | 8% / -1.12R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 14 | 21% / +0.45R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 3 | 0% / -1.18R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 4 | 50% / -0.08R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 2 | 0% / -0.23R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 68 | 38% / -0.11R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 11 | 45% / -0.04R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 8 | 62% / +0.18R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 1 | 100% / +0.21R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 1 | 100% / +0.49R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `mean_revert_emission` — 1816 detections since last emission (emitted_total=6) — and only 98 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 42/6) (sustained 42 cycles)
- **ALERT** `range_fade_emission` — 1429 detections since last emission (emitted_total=0) — and only 2 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 96/6) (sustained 96 cycles)
- **ALERT** `tuned_variants` — 337 non-stamps — atr_arm_uncomputable=337 (seen=5808 stamped=866 skipped=4605) (streak 254/6) (sustained 254 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 51 fed / 0 quiet / 0 never delivered of 51 subscribed; 63577662 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 13 arms current, none stalled; covering 2076/2076 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | analyst idle 275h (treated as stopped, not missed) | 0 |
| atr_trail_live_arms | ok | 26 arms current, none stalled; covering 1070/1070 signals (100%) | 0 |
| auto_dispatch | ok | 47 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=49. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 161/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 44747.20 | 0 |
| candle_coverage | ok | 81/81 symbols with ≥20 15m candles, 81/81 updated within 45m [fresh=81; 76 Tier-1 futures + 5 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 0 dup bars, 0 undedupable; ws 0 out-of-order, 523 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 38 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +56 / upstream +20 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1599/1618 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 4 promoted today, nothing refused | 0 |
| dark_resolution | violating | 3 of 129 open dark rows are not being advanced (worst: APRUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 15/120) | 15 |
| dark_sar_arms | ok | no open arms; covering 1595/1614 signals (99%) | 0 |
| depth_feed | ok | 51/51 books fresh (stale 0, never 0, thin 0); 18060277 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 76 rows | 0 |
| edge_reconciliation | ok | max divergence QUIET_COMPRESSION_BREAK -0.11R (< 0.3) | 0 |
| emission_controller | ok | last cycle 1s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=895, MOVER_AVWAP_SCALP=528, MOVER_TREND_PULLBACK=3894, RANGE_FADE=472, TREND_PULLBACK_EMA=211), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 10873 evaluated, 2900 suppressed, 2585 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,297 reads/day of 50,000 [engine 1,297, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 6058 sealed bars over 51 symbols; 1739 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +8 / upstream +438 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 66151 frozen value(s) avoided; 125187 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | violating | 1816 detections since last emission (emitted_total=6) — and only 98 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 42/6) | 42 |
| mean_revert_path | ok | output +37 / upstream +438 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 5 held, 5 with scan counts, 5 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 5 locked / 5 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2615 rows held, 4479873 evicted (sampled: execution:trigger_not_confirmed 355/1560207, execution:overextended 355/1357477, setup_compat:regime_STRONG_TREND 355/798718) | 0 |
| price_action_lane | ok | 417029 evaluated, 654 emitted; layer1 654 stamped / 0 blind; cooldown=60209, delta_opposed=32418, no_footprint=152194, no_opposing_target=1448, no_sweep=138944, rr_below_floor=31162 | 0 |
| promoted_pair_integrity | ok | 5/5 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 1429 detections since last emission (emitted_total=0) — and only 2 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 96/6) | 96 |
| range_fade_path | ok | output +69 / upstream +438 | 0 |
| sar_alignment_crosscheck | ok | 582/17697 disagreed (3.3%) | 0 |
| sar_exit_shadow | ok | output +8 / upstream +438 | 0 |
| sar_hold_arm | ok | 1751 held arms settled, 249 unscored, 25 still walking (22 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 9/80 unfetchable (11%); top cause: located bar does not contain the stamp; symbols: BTWUSDT, EDENUSDT, LITUSDT, NEARUSDT, USELESSUSDT +1 more | 0 |
| sar_live_arms | ok | 25 arms current, none stalled; covering 1069/1069 signals (100%) | 0 |
| sar_refresh_budget | ok | 2 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 481 records await one (71 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 22.73s, worst 236.45s over 5272 lifetime cycles; lifetime 158 over 60s, 24 over 120s; recent 1/0 warn/kill breaches in 20/20 cycles; heartbeat age 4.82s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 183573 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 25s ago (17.2s to run, worst 175.11s), 1310 overrun(s) of 4594 cycles, TTL 900s; slowest position_marks=6.88s, desk=6.62s, user_positions=3.76s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +146 / upstream +438 | 0 |
| structural_snap | ok | 6000/6000 measured, 38 blind, 0 levels moved (refusals: redetect_cooldown=687) | 0 |
| structural_veto_lane | ok | 1423 stamped; 0 with no readable level book, 27 with clear air ahead, 1124 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +438 / upstream +20 | 0 |
| tuned_variants | violating | 337 non-stamps — atr_arm_uncomputable=337 (seen=5808 stamped=866 skipped=4605) (streak 254/6) | 254 |
| unlock_shorts | ok | 14 open, 46 scheduled, calendar 5.5h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1841844`
- `Path funnel` emissions: `47`
- `Regime distribution` emissions: `47`
- `QUIET_SCALP_BLOCK` events: `273`
- `confidence_gate` events: `10231`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **4**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 33500 | 33500 | 33500 | 0 |
| futures_aggtrade | 1 | 8413 | 8413 | 8413 | 0 |
| futures_liq | 2 | 1632 | 1632 | 8773 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=280607] state[populated=280607] buckets[many=280607] sources[none] quality[none]
- funding_rate: presence[absent=21805, present=258802] state[empty=21805, populated=258802] buckets[few=258802, none=21805] sources[none] quality[none]
- liquidation_clusters: presence[absent=150982, present=129625] state[empty=150982, populated=129625] buckets[few=107891, none=150982, some=21734] sources[none] quality[none]
- oi_snapshot: presence[absent=21805, present=258802] state[empty=21805, populated=258802] buckets[few=504, many=255432, none=21805, some=2866] sources[none] quality[none]
- order_book: presence[absent=93897, present=186710] state[populated=186710, unavailable=93897] buckets[few=186710, none=93897] sources[book_ticker=186710, unavailable=93897] quality[none=93897, top_of_book_only=186710]
- orderblocks: presence[absent=280607] state[empty=280607] buckets[none=280607] sources[measured_dark=280607] quality[none]
- recent_ticks: presence[present=280607] state[populated=280607] buckets[many=280607] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.310806155204773` sec
- Median create→first breach: `5421.827259540558` sec
- Median create→terminal: `5421.827301979065` sec
- Median first breach→terminal: `7.104873657226562e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 2.3}, "under_180s": {"count": 2, "pct": 4.5}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 2.3}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 2.3}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.8000000000000044 | 0.8000000000000044 | 1.0 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 0.8037189064751228 | 0.9396794038982137 | 0.8562628908358996 | 0 | 2 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 6 | 1.2584901358421656 | 1.7911642245642092 | 0.812624850123903 | 0 | 4 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 2.1258067815629293 | 2.2390445760734163 | 0.9095431282502326 | 1 | 1 |
| MEAN_REVERT | 1 | 1 | 0.72683557511284 | 0.47262350633136907 | 1.5378743659085716 | 1 | 0 |
| MOVER_TREND_PULLBACK | 21 | 21 | 4.865010995130482 | 3.0 | 1.6216703317101606 | 15 | 5 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 2.728172421376744 | 3.0 | 0.9093908071255813 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.2142146420333269 | 1.3620270312335596 | 0.8819189722646499 | 0 | 10 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 1 | 1.199999999999994 | 1.199999999999994 | 0 | 0 | 0 | 0 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 2 | 1.7367206611802815 | 1.2055771655471679 | 0 | 0 | 0 | 2 | 0 | 0 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 2.6469811242273273 | 2.4533972531274184 | 2 | 0 | 0 | 2 | 0 | 2 |
| MA_CROSS_TREND_SHIFT | 2 | 26.35629328725438 | 2.9504396847249965 | 0 | 0 | 0 | 2 | 0 | 0 |
| MEAN_REVERT | 1 | 0.5846394628802174 | 1.0902533626692683 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 21 | 5.350263264479544 | 3.9682499999999976 | 4 | 2 | 2 | 17 | 1 | 0 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 5.212227842533544 | 4.092258632065096 | 0 | 0 | 0 | 1 | 0 | 0 |
| QUIET_COMPRESSION_BREAK | 10 | 3.5039189724098607 | 1.8213219630499893 | 0 | 0 | 0 | 10 | 1 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.5756 | 7487.270219087601 | 7488.055804014206 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -0.8037 | 2933.2551773786545 | 2933.2552540302277 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 6 | 33.3 | 50.0 | 33.3 | 0.0 | 0.1483 | 1296.6725885868073 | 1296.672625541687 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.1258 | 38973.01623547077 | 38973.01629757881 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.7268 | 11512.067471027374 | 11512.067493915558 |
| MOVER_TREND_PULLBACK | 21 | 21 | 19.0 | 38.1 | 19.0 | 0.0 | -0.0874 | 3419.966814994812 | 3419.9669342041016 |
| POST_DISPLACEMENT_CONTINUATION | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 4.0923 | 9855.160764932632 | 9855.90928196907 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 40.0 | 40.0 | 40.0 | 0.0 | 0.4851 | 17297.444918513298 | 17297.909452557564 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 573 | 7 | 221 | 0.0 | 0.0 | None | None | 352 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1727 | 25 | 1452 | 0.0 | 0.0 | None | None | 275 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `603`
- Gating Δ: `44477`
- No-generation Δ: `1146453`
- Fast failures Δ: `2`
- Quality changes: `{"LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 0.1483, "current_avg_pnl": 0.1483, "current_win_rate": 33.3, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 33.3}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.0638, "current_avg_pnl": -0.0874, "current_win_rate": 19.0, "previous_avg_pnl": -0.1512, "previous_win_rate": 33.3, "win_rate_delta": -14.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 1.0084, "current_avg_pnl": 0.4851, "current_win_rate": 40.0, "previous_avg_pnl": -0.5233, "previous_win_rate": 33.3, "win_rate_delta": 6.7}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 7, "geometry_changed_delta": 0, "geometry_preserved_delta": 278, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 23, "geometry_changed_delta": 0, "geometry_preserved_delta": 209, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **LIQUIDITY_SWEEP_REVERSAL**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **LIQUIDITY_SWEEP_REVERSAL**
