# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: LIQUIDITY_SWEEP_REVERSAL
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `10` sec (warning=False)
- Latest performance record age: `726` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 90 | 90 | 84 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5610 | 5610 | 5220 | 9 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 45818 | 45808 | 46 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 46313 | 46313 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 46054 | 44433 | 1863 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 46348 | 45882 | 515 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 46039 | 45903 | 153 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 38570 | 38577 | 3 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 46405 | 46419 | 11 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 46433 | 44937 | 2229 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 49317 | 53312 | 751 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 45860 | 40999 | 8278 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 45791 | 45791 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 46315 | 46341 | 1 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 46034 | 46011 | 38 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 47167 | 45783 | 1811 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 45768 | 45838 | 168 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 38278 | 36837 | 1646 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 38488 | 38333 | 214 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 45789 | 45794 | 22 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 38580 | 38589 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1762 | 1762 | 1423 | 12 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 430 | 430 | 135 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 12 | 12 | 10 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 7999 | 7999 | 7777 | 24 | active-healthy (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 17 | 17 | 11 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 5159 | 5159 | 4812 | 3 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1327 | 1327 | 637 | 49 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 19800 | 19800 | 12619 | 310 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 10 | 10 | 10 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 128 | 128 | 98 | 12 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4109 | 4109 | 3837 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 631 | 631 | 490 | 5 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1068 | 1068 | 925 | 14 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 54 | 54 | 10 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=45808): breakout_not_found=23707, basic_filters_failed=12270, move_not_fresh=6998, breakout_stale=2060, retest_proximity_failed=667, volume_spike_missing=88, move_exhausted=16, missing_fvg_or_orderblock=2
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=46314): cls_disabled_merged_into_lsr=46314
- **EVAL::DIVERGENCE_CONTINUATION** (total=44434): cvd_divergence_failed=16954, h1_trend_not_aligned=11674, basic_filters_failed=11415, ema_alignment_reject=3431, retest_proximity_failed=774, missing_fvg_or_orderblock=186
- **EVAL::FAILED_AUCTION_RECLAIM** (total=45883): auction_not_detected=28649, basic_filters_failed=11156, reclaim_hold_failed=2422, regime_blocked=1812, tail_too_small=1811, rsi_reject=33
- **EVAL::FUNDING_EXTREME** (total=45904): funding_not_extreme=30474, basic_filters_failed=10890, missing_funding_rate=1994, ema_alignment_reject=1494, rsi_reject=741, momentum_reject=154, cvd_divergence_failed=124, missing_fvg_or_orderblock=33
- **EVAL::LIQUIDATION_REVERSAL** (total=38577): cascade_threshold_not_met=26761, basic_filters_failed=11231, cvd_divergence_failed=320, rsi_reject=247, missing_fvg_or_orderblock=14, volume_spike_missing=4
- **EVAL::MA_CROSS_TREND_SHIFT** (total=46420): no_ma_cross=34101, basic_filters_failed=11433, ma_cross_cooldown=596, ma_cross_htf_misaligned=290
- **EVAL::MEAN_REVERT** (total=44938): no_extension=36659, basic_filters_failed=8279
- **EVAL::MOVER_AVWAP_SCALP** (total=53313): no_avwap_tag=22185, no_mover_leg=12632, basic_filters_failed=12419, avwap_slope_against=3669, avwap_reclaim_no_volume=1331, no_avwap_reclaim=1041, anchor_too_recent=36
- **EVAL::MOVER_TREND_PULLBACK** (total=40999): mover_run_too_small=17429, basic_filters_failed=12353, no_reclaim=9657, no_pullback_tag=1560
- **EVAL::OPENING_RANGE_BREAKOUT** (total=45792): feature_disabled=45792
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=46342): regime_blocked=23959, breakout_not_found=15617, basic_filters_failed=4297, adx_reject=2377, ema_alignment_reject=92
- **EVAL::QUIET_COMPRESSION_BREAK** (total=46012): regime_blocked=24044, compression_not_detected=13491, basic_filters_failed=6850, breakout_not_detected=1481, volume_confirmation_failed=143, missing_fvg_or_orderblock=3
- **EVAL::RANGE_FADE** (total=45784): no_range_edge=37500, basic_filters_failed=8284
- **EVAL::SR_FLIP_RETEST** (total=45839): flip_close_not_confirmed=28659, basic_filters_failed=11132, regime_blocked=1794, retest_out_of_zone=1650, h1_break_not_confirmed=1105, long_break_volume_thin=712, reclaim_hold_failed=498, long_acceptance_not_held=111, ema_alignment_reject=99, whipsaw_flip=36, wick_quality_failed=33, missing_fvg_or_orderblock=10
- **EVAL::STANDARD** (total=36837): momentum_reject=11788, adx_reject=9104, basic_filters_failed=6019, sweeps_not_detected=3939, ema_alignment_reject=3092, macd_reject=2194, htf_poi_unanchored=595, rsi_reject=71, invalid_sl_geometry=24, mtf_reject=11
- **EVAL::TREND_PULLBACK** (total=38333): h1_trend_not_aligned=13568, ema_alignment_reject=6050, basic_filters_failed=5695, h1_pullback_not_confirmed=5052, ema_not_tested_prev=2842, no_ema_reclaim_close=2043, body_conviction_fail=1155, rsi_reject=1064, prev_already_below_emas=292, no_prev_low_break=239, no_prev_high_break=120, prev_already_above_emas=115, momentum_flat=45, ema21_not_tagged=26, momentum_reject=15, missing_fvg_or_orderblock=12
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=45794): breakout_not_found=26875, basic_filters_failed=12266, move_not_fresh=4212, breakout_stale=1418, retest_proximity_failed=890, volume_spike_missing=107, missing_fvg_or_orderblock=23, move_exhausted=3
- **EVAL::WHALE_MOMENTUM** (total=38589): momentum_reject=32183, recent_ticks_insufficient=3329, basic_filters_failed=3077

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=4): execution:overextended=4
- **DIVERGENCE_CONTINUATION** (total=328): setup_compat:regime_VOLATILE_UNSUITABLE=316, setup_compat:regime_BREAKOUT_EXPANSION=12
- **FAILED_AUCTION_RECLAIM** (total=628): setup_compat:regime_STRONG_TREND=388, execution:overextended=239, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **FUNDING_EXTREME_SIGNAL** (total=334): execution:trigger_not_confirmed=334
- **LIQUIDATION_REVERSAL** (total=12): execution:trigger_not_confirmed=12
- **LIQUIDITY_SWEEP_REVERSAL** (total=2430): setup_compat:regime_STRONG_TREND=929, execution:overextended=892, execution:trigger_not_confirmed=609
- **MA_CROSS_TREND_SHIFT** (total=16): setup_compat:regime_DIRTY_RANGE=6, setup_compat:regime_CLEAN_RANGE=4, execution:trigger_not_confirmed=3, execution:overextended=2, setup_compat:regime_VOLATILE_UNSUITABLE=1
- **MEAN_REVERT** (total=4002): setup_compat:regime_WEAK_TREND=2020, setup_compat:regime_STRONG_TREND=1401, execution:overextended=567, entry_quality=14
- **MOVER_AVWAP_SCALP** (total=796): execution:overextended=498, execution:trigger_not_confirmed=257, entry_quality=41
- **MOVER_TREND_PULLBACK** (total=9115): execution:trigger_not_confirmed=4272, execution:overextended=3615, entry_quality=1228
- **RANGE_FADE** (total=3281): setup_compat:regime_STRONG_TREND=1272, setup_compat:regime_WEAK_TREND=1226, execution:overextended=501, setup_compat:regime_VOLATILE_UNSUITABLE=274, context_edge=5, setup_compat:regime_BREAKOUT_EXPANSION=3
- **TREND_PULLBACK_EMA** (total=874): setup_compat:regime_CLEAN_RANGE=612, setup_compat:regime_DIRTY_RANGE=202, setup_compat:regime_VOLATILE_UNSUITABLE=44, entry_quality=16
- **VOLUME_SURGE_BREAKOUT** (total=16): execution:overextended=16

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 81633 | 33.8% |
| TRENDING_DOWN | 56408 | 23.3% |
| TRENDING_UP | 52525 | 21.7% |
| QUIET | 38736 | 16.0% |
| VOLATILE | 12462 | 5.2% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **28**
- Average confidence gap to threshold: **14.05** (samples=28) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ASTERUSDT=7, BTCUSDT=5, NEARUSDT=4, BCHUSDT=4, ADAUSDT=2, INITUSDT=2, LTCUSDT=2, TRUMPUSDT=1, UNIUSDT=1

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 3 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 130 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 59 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 92 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 15 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 55 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 25 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDATION_REVERSAL | filtered | execution_component_floor | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 34 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 4 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 42 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 1 |
| MEAN_REVERT | filtered | min_confidence | 29 |
| MEAN_REVERT | kept | min_confidence_pass | 10 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 259 |
| MOVER_AVWAP_SCALP | filtered | execution_component_floor | 22 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 172 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 732 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 1 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2323 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 8 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 4 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 12 |
| SR_FLIP_RETEST | filtered | min_confidence | 28 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 2 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 20 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 10 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 2 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 71 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 29 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 15 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 66.53 | 65.00 | -1.53 | 19.73 | 16.50 | 20.00 | 4.17 | 9.67 |
| DIVERGENCE_CONTINUATION | filtered | 130 | 58.39 | 63.21 | 4.82 | 20.17 | 19.92 | 17.40 | 0.75 | 10.74 |
| DIVERGENCE_CONTINUATION | kept | 59 | 69.46 | 65.00 | -4.46 | 20.77 | 19.65 | 17.88 | 1.63 | 3.10 |
| FAILED_AUCTION_RECLAIM | filtered | 107 | 51.18 | 64.38 | 13.20 | 20.76 | 19.03 | 20.00 | 2.31 | 17.91 |
| FAILED_AUCTION_RECLAIM | kept | 55 | 71.21 | 65.00 | -6.21 | 20.81 | 18.61 | 20.00 | 2.00 | 0.71 |
| FUNDING_EXTREME_SIGNAL | filtered | 25 | 49.35 | 63.88 | 14.53 | 18.05 | 14.77 | 17.45 | 3.32 | 6.61 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 68.20 | 65.00 | -3.20 | 17.30 | 14.00 | 17.00 | 5.00 | 4.80 |
| LIQUIDATION_REVERSAL | filtered | 1 | 50.00 | 10.00 | -40.00 | 20.60 | 8.00 | 15.30 | 4.00 | 0.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 38 | 58.53 | 63.84 | 5.31 | 20.18 | 18.50 | 18.58 | 2.47 | 9.61 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 42 | 68.77 | 65.00 | -3.77 | 20.60 | 18.57 | 17.90 | 2.02 | 2.02 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 73.50 | 65.00 | -8.50 | 23.60 | 15.10 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 29 | 59.13 | 65.00 | 5.87 | 19.77 | 14.00 | 14.38 | 0.00 | 15.33 |
| MEAN_REVERT | kept | 10 | 70.12 | 65.00 | -5.12 | 22.70 | 16.10 | 16.79 | 0.00 | 1.00 |
| MOVER_AVWAP_SCALP | filtered | 281 | 55.79 | 58.82 | 3.03 | 20.26 | 15.59 | 15.80 | 4.52 | 17.58 |
| MOVER_AVWAP_SCALP | kept | 172 | 80.77 | 65.00 | -15.77 | 20.95 | 16.25 | 15.80 | 4.69 | 3.73 |
| MOVER_TREND_PULLBACK | filtered | 733 | 57.08 | 64.14 | 7.06 | 19.43 | 18.48 | 15.80 | 4.22 | 17.62 |
| MOVER_TREND_PULLBACK | kept | 2323 | 76.66 | 65.00 | -11.66 | 20.16 | 18.39 | 15.80 | 4.27 | 1.23 |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 55.88 | 63.67 | 7.79 | 20.51 | 19.18 | 20.00 | 0.00 | 16.27 |
| QUIET_COMPRESSION_BREAK | kept | 12 | 73.44 | 65.00 | -8.44 | 21.44 | 19.81 | 20.00 | 0.00 | 1.25 |
| SR_FLIP_RETEST | filtered | 30 | 56.72 | 65.00 | 8.28 | 20.49 | 20.00 | 15.28 | 1.27 | 15.06 |
| SR_FLIP_RETEST | kept | 20 | 70.91 | 65.00 | -5.91 | 20.96 | 20.00 | 15.20 | 2.27 | 4.40 |
| TREND_PULLBACK_EMA | filtered | 12 | 46.42 | 64.67 | 18.25 | 20.19 | 19.00 | 18.18 | 4.75 | 25.18 |
| TREND_PULLBACK_EMA | kept | 71 | 76.22 | 65.00 | -11.22 | 22.04 | 19.83 | 18.35 | 4.77 | -0.17 |
| VOLUME_SURGE_BREAKOUT | filtered | 29 | 48.77 | 62.79 | 14.02 | 20.46 | 16.75 | 20.00 | 3.53 | 9.36 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.81 | 65.00 | -13.81 | 19.46 | 16.98 | 20.00 | 4.90 | 3.23 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 66.53 | 21.67 | 15.33 | 12.00 | 14.00 | 5.00 | 4.03 | 4.17 |
| DIVERGENCE_CONTINUATION | filtered | 130 | 58.39 | 21.06 | 17.92 | 3.90 | 12.15 | 5.05 | 8.29 | 0.75 |
| DIVERGENCE_CONTINUATION | kept | 59 | 69.46 | 22.42 | 16.47 | 6.56 | 12.51 | 5.36 | 8.03 | 1.63 |
| FAILED_AUCTION_RECLAIM | filtered | 107 | 51.18 | 21.43 | 16.54 | 7.09 | 12.83 | 5.32 | 5.80 | 2.31 |
| FAILED_AUCTION_RECLAIM | kept | 55 | 71.21 | 20.53 | 15.53 | 5.67 | 14.64 | 6.82 | 6.73 | 2.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 25 | 49.35 | 22.76 | 12.16 | 4.92 | 13.20 | 8.26 | 4.54 | 3.32 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 68.20 | 25.00 | 8.00 | 12.00 | 12.00 | 5.00 | 6.00 | 5.00 |
| LIQUIDATION_REVERSAL | filtered | 1 | 50.00 | 25.00 | 8.00 | 15.00 | 8.00 | 5.00 | 0.00 | 4.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 38 | 58.53 | 19.74 | 15.16 | 5.92 | 11.76 | 5.97 | 7.11 | 2.47 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 42 | 68.77 | 23.43 | 14.95 | 5.71 | 12.43 | 5.83 | 6.56 | 2.02 |
| MA_CROSS_TREND_SHIFT | kept | 1 | 73.50 | 17.00 | 14.00 | 12.00 | 14.00 | 8.50 | 8.00 | 0.00 |
| MEAN_REVERT | filtered | 29 | 59.13 | 24.17 | 16.76 | 9.00 | 13.00 | 5.00 | 6.53 | 0.00 |
| MEAN_REVERT | kept | 10 | 70.12 | 17.40 | 17.60 | 13.50 | 12.90 | 5.00 | 6.52 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 281 | 55.79 | 19.85 | 18.05 | 11.62 | 13.85 | 6.30 | 5.70 | 4.52 |
| MOVER_AVWAP_SCALP | kept | 172 | 80.77 | 20.43 | 18.06 | 11.95 | 14.40 | 6.99 | 8.42 | 4.69 |
| MOVER_TREND_PULLBACK | filtered | 733 | 57.08 | 18.15 | 18.02 | 8.14 | 12.58 | 6.25 | 8.89 | 4.22 |
| MOVER_TREND_PULLBACK | kept | 2323 | 76.66 | 19.40 | 18.07 | 7.67 | 12.92 | 6.52 | 9.24 | 4.27 |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 55.88 | 17.00 | 15.33 | 12.50 | 14.00 | 4.33 | 9.02 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 12 | 73.44 | 19.00 | 17.67 | 11.75 | 14.50 | 6.54 | 5.99 | 0.00 |
| SR_FLIP_RETEST | filtered | 30 | 56.72 | 18.07 | 17.33 | 7.10 | 13.00 | 6.67 | 8.35 | 1.27 |
| SR_FLIP_RETEST | kept | 20 | 70.91 | 23.80 | 16.50 | 5.85 | 12.20 | 6.12 | 8.56 | 2.27 |
| TREND_PULLBACK_EMA | filtered | 12 | 46.42 | 9.50 | 18.00 | 7.50 | 16.00 | 8.29 | 7.56 | 4.75 |
| TREND_PULLBACK_EMA | kept | 71 | 76.22 | 16.42 | 18.00 | 7.94 | 14.63 | 6.54 | 8.96 | 4.77 |
| VOLUME_SURGE_BREAKOUT | filtered | 29 | 48.77 | 17.28 | 14.83 | 12.72 | 12.86 | 5.00 | 5.89 | 3.53 |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.81 | 19.13 | 18.00 | 12.80 | 12.40 | 5.80 | 9.20 | 4.90 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 3 | 66.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4.00 | **4.00** |
| DIVERGENCE_CONTINUATION | filtered | 130 | 58.39 | 0.00 | 0.00 | 0.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.70** |
| DIVERGENCE_CONTINUATION | kept | 59 | 69.46 | 0.00 | 0.00 | 1.19 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.19** |
| FAILED_AUCTION_RECLAIM | filtered | 107 | 51.18 | 0.00 | 0.00 | 0.94 | 0.00 | 2.09 | 0.00 | 0.00 | 0.00 | **3.03** |
| FAILED_AUCTION_RECLAIM | kept | 55 | 71.21 | 0.00 | 0.00 | 0.09 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.09** |
| FUNDING_EXTREME_SIGNAL | filtered | 25 | 49.35 | 0.00 | 0.00 | 4.61 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.61** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 68.20 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| LIQUIDATION_REVERSAL | filtered | 1 | 50.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 38 | 58.53 | 0.00 | 0.00 | 4.97 | 0.00 | 0.32 | 0.00 | 0.00 | 0.00 | **5.29** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 42 | 68.77 | 0.00 | 0.00 | 1.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.10** |
| MA_CROSS_TREND_SHIFT | kept | 1 | 73.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 29 | 59.13 | 0.00 | 0.00 | 4.69 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.69** |
| MEAN_REVERT | kept | 10 | 70.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 281 | 55.79 | 0.05 | 0.00 | 0.03 | 0.00 | 4.13 | 0.11 | 0.00 | 1.99 | **6.31** |
| MOVER_AVWAP_SCALP | kept | 172 | 80.77 | 0.00 | 0.00 | 0.67 | 0.00 | 0.74 | 0.00 | 0.00 | 0.22 | **1.63** |
| MOVER_TREND_PULLBACK | filtered | 733 | 57.08 | 0.94 | 0.00 | 2.42 | 0.00 | 1.15 | 0.01 | 0.00 | 0.02 | **4.54** |
| MOVER_TREND_PULLBACK | kept | 2323 | 76.66 | 0.04 | 0.00 | 0.59 | 0.00 | 0.09 | 0.00 | 0.00 | 0.00 | **0.72** |
| QUIET_COMPRESSION_BREAK | filtered | 12 | 55.88 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| QUIET_COMPRESSION_BREAK | kept | 12 | 73.44 | 0.00 | 0.00 | 0.00 | 0.00 | 0.36 | 0.00 | 0.00 | 0.00 | **0.36** |
| SR_FLIP_RETEST | filtered | 30 | 56.72 | 0.00 | 0.00 | 0.00 | 0.00 | 2.40 | 0.00 | 0.00 | 0.00 | **2.40** |
| SR_FLIP_RETEST | kept | 20 | 70.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| TREND_PULLBACK_EMA | filtered | 12 | 46.42 | 0.00 | 0.00 | 7.87 | 0.00 | 3.60 | 0.00 | 0.00 | 0.00 | **11.47** |
| TREND_PULLBACK_EMA | kept | 71 | 76.22 | 0.00 | 0.00 | 0.86 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.86** |
| VOLUME_SURGE_BREAKOUT | filtered | 29 | 48.77 | 0.00 | 0.00 | 0.99 | 0.00 | 0.00 | 0.00 | 0.00 | 1.45 | **2.44** |
| VOLUME_SURGE_BREAKOUT | kept | 15 | 78.81 | 0.00 | 0.00 | 0.64 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.64** |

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
- Outcomes recorded: **224113 held of 1204112 seen** across 21 strategies; 5057 cells past the sample floor; **2830 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51464 | 656/50808/0 | 46% | -0.10 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28685 | 229/28456/0 | 45% | -0.17 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18786 | 318/18468/0 | 46% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17421 | 356/17065/0 | 39% | -0.26 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16496 | 97/16399/0 | 40% | -0.27 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15480 | 210/15270/0 | 41% | -0.33 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10514 | 609/9905/0 | 47% | -0.08 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8868 | 0/0/8868 | 42% | -0.12 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.96R) | NY/QUIET/NORMAL/BTC_NEUTRAL (-0.89R) |
| SR_FLIP_RETEST | 8720 | 41/8679/0 | 48% | -0.27 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8542 | 0/0/8542 | 36% | -0.14 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.44R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8350 | 0/0/8350 | 35% | -0.39 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.03R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6592 | 94/6498/0 | 38% | -0.30 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5726 | 10/5716/0 | 33% | -0.41 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.09R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5308 | 0/5308/0 | 35% | -0.22 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 4748 | 6/4742/0 | 48% | -0.25 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3860 | 6/3854/0 | 48% | +0.14 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2115 | 0/0/2115 | 50% | -0.12 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1298 | 132/1166/0 | 36% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 610 | 0/610/0 | 32% | -0.33 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 328 | 52/276/0 | 44% | -0.18 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 202 | 16/186/0 | 65% | +0.33 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 611 | 29% / -0.50R | 611 | 52% / -0.09R | +0.42 | **ATR** |
| LIQUIDATION_REVERSAL | 44 | 23% / -0.68R | 44 | 43% / -0.38R | +0.29 | **ATR** |
| TREND_PULLBACK_EMA | 1817 | 40% / -0.34R | 1817 | 51% / -0.08R | +0.26 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2630 | 46% / -0.31R | 2630 | 59% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 317 | 37% / -0.17R | 317 | 48% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1053 | 48% / -0.26R | 1053 | 53% / -0.12R | +0.14 | **ATR** |
| MA_CROSS_TREND_SHIFT | 107 | 48% / -0.12R | 107 | 53% / +0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 537 | 47% / -0.28R | 537 | 50% / -0.17R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3442 | 48% / -0.13R | 3442 | 54% / -0.03R | +0.10 | **ATR** |
| BREAKDOWN_SHORT | 115 | 43% / -0.11R | 115 | 49% / -0.01R | +0.09 | **ATR** |
| MOVER_TREND_PULLBACK | 10020 | 50% / -0.09R | 10020 | 55% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2091 | 42% / -0.21R | 2091 | 43% / -0.13R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 2658 | 48% / -0.12R | 2658 | 53% / -0.05R | +0.07 | **ATR** |
| RANGE_FADE | 230 | 43% / +0.00R | 230 | 50% / +0.06R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1928 | 49% / -0.07R | 1928 | 49% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 624 | 46% / -0.18R | 624 | 45% / -0.18R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13073 | 28% | -0.20R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3442 | 52% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 200 | 48% | -0.03R | 87 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2302 | 34% / -0.13R | +0.93 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3042 | 40% / -0.11R | +0.89 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4127 | 37% / -0.13R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12144 | 38% / -0.03R | +0.51 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3052 | 36% / -0.12R | +0.16 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 193 | 34% / -0.27R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1867 | 37% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1779 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 479 | 34% / -0.11R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 756 | 32% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 509 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 189 | 44% / +0.13R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 168 | 44% / +0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 889 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 159 | 33% / +0.20R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 58 | 36% / -0.56R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 58 | 52% / +0.28R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.71R (bound 0.3) (streak 172/6) (sustained 172 cycles)
- **ALERT** `range_fade_emission` — 2083 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 82/6) (sustained 82 cycles)
- **ALERT** `tuned_variants` — 102 non-stamps — atr_arm_uncomputable=102 (seen=3158 stamped=605 skipped=2451) (streak 161/6) (sustained 161 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 26195803 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 33 arms current, none stalled; covering 2110/2110 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | ok | last plan 37m ago | 0 |
| atr_trail_live_arms | violating | 1 live ATR-trail arms could not be advanced this cycle (0 no candles, 1 bars behind; 67 current): . Their stops are frozen, so the mechanism is not being measured on those trades. (streak 3/12) | 3 |
| auto_dispatch | ok | 65 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=65. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 245/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48534.00 | 0 |
| candle_coverage | ok | 81/81 symbols with ≥20 15m candles, 81/81 updated within 45m [fresh=81; 73 Tier-1 futures + 8 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 455 dup bars, 0 undedupable; ws 0 out-of-order, 98 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +50 / upstream +18 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1394/1413 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 4 promoted today, nothing refused | 0 |
| dark_resolution | violating | 6 of 140 open dark rows are not being advanced (worst: SAPIENUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 70/120) | 70 |
| dark_sar_arms | ok | no open arms; covering 1387/1406 signals (99%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 6179217 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.71R (bound 0.3) (streak 172/6) | 172 |
| emission_controller | ok | last cycle 461s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=297, MOVER_AVWAP_SCALP=398, MOVER_TREND_PULLBACK=4552, RANGE_FADE=626, TREND_PULLBACK_EMA=127), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=37, mover_stack_15m=33. Held back in this window: cvd_aligned=56, mover_stack_15m=27, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 3/6) | 3 |
| firestore_read_budget | ok | 1,320 reads/day of 50,000 [engine 1,320, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 40 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +5 / upstream +198 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 67621 frozen value(s) avoided; 300550 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.31R over n=6498 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | violating | upstream +198 but output +0 (streak 2/72) | 2 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 8 held, 8 with scan counts, 6 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 7 locked / 7 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2310 rows held, 4259339 evicted (sampled: execution:trigger_not_confirmed 298/1477244, execution:overextended 298/1297170, setup_compat:regime_STRONG_TREND 298/758906) | 0 |
| price_action_lane | ok | 240915 evaluated, 588 emitted; layer1 588 stamped / 0 blind; cooldown=34415, delta_opposed=28778, no_footprint=96681, no_opposing_target=415, no_sweep=53192, rr_below_floor=26846 | 0 |
| promoted_pair_integrity | ok | 8/8 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 2083 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 82/6) | 82 |
| range_fade_path | ok | output +7 / upstream +198 | 0 |
| sar_alignment_crosscheck | ok | 273/10059 disagreed (2.7%) | 0 |
| sar_exit_shadow | ok | output +4 / upstream +198 | 0 |
| sar_hold_arm | ok | 1821 held arms settled, 181 unscored, 65 still walking (53 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 11/71 unfetchable (15%); top cause: gap or duplicate bar in the 15m window; symbols: LITUSDT, STARUSDT | 0 |
| sar_live_arms | violating | 1 live SAR arms could not be advanced this cycle (0 no candles, 1 bars behind; 66 current): . Their stops are frozen, so the mechanism is not being measured on those trades. (streak 3/12) | 3 |
| sar_refresh_budget | ok | 0 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 2 resolved, 58 still mid-window | 0 |
| scan_cycle | ok | last 55.25s, worst 347.13s over 2910 lifetime cycles; lifetime 304 over 60s, 70 over 120s (plus 2/0 during boot warm-up, not counted); recent 2/0 warn/kill breaches in 20/20 cycles; heartbeat age 3.93s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 92070 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 25s ago (65.07s to run, worst 150.8s), 1182 overrun(s) of 3445 cycles, TTL 900s; slowest desk=49.01s, signals=13.8s, position_marks=4.02s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +122 / upstream +198 | 0 |
| structural_snap | ok | 6000/6000 measured, 43 blind, 0 levels moved (refusals: redetect_cooldown=552) | 0 |
| structural_veto_lane | ok | 1058 stamped; 0 with no readable level book, 9 with clear air ahead, 776 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +198 / upstream +18 | 0 |
| tuned_variants | violating | 102 non-stamps — atr_arm_uncomputable=102 (seen=3158 stamped=605 skipped=2451) (streak 161/6) | 161 |
| unlock_shorts | ok | 14 open, 45 scheduled, calendar 1.2h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1217262`
- `Path funnel` emissions: `29`
- `Regime distribution` emissions: `29`
- `QUIET_SCALP_BLOCK` events: `28`
- `confidence_gate` events: `4211`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **1**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_aggtrade | 1 | 5517 | 5517 | 5517 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=178387] state[populated=178387] buckets[few=2, many=178291, some=94] sources[none] quality[none]
- funding_rate: presence[absent=20737, present=157650] state[empty=20737, populated=157650] buckets[few=157650, none=20737] sources[none] quality[none]
- liquidation_clusters: presence[absent=99924, present=78463] state[empty=99924, populated=78463] buckets[few=62009, none=99924, some=16454] sources[none] quality[none]
- oi_snapshot: presence[absent=20296, present=158091] state[empty=20296, populated=158091] buckets[many=158091, none=20296] sources[none] quality[none]
- order_book: presence[absent=74600, present=103787] state[populated=103787, unavailable=74600] buckets[few=103787, none=74600] sources[book_ticker=103787, unavailable=74600] quality[none=74600, top_of_book_only=103787]
- orderblocks: presence[absent=178387] state[empty=178387] buckets[none=178387] sources[measured_dark=178387] quality[none]
- recent_ticks: presence[present=178387] state[populated=178387] buckets[many=178387] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.432718992233276` sec
- Median create→first breach: `4058.8090920448303` sec
- Median create→terminal: `4058.809114933014` sec
- Median first breach→terminal: `7.891654968261719e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 3, "pct": 3.9}, "under_180s": {"count": 3, "pct": 3.9}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.3}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.7104757914658864 | 3.0 | 0.5701585971552955 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 1.005962193155354 | 1.2054372916132332 | 0.8345205513005804 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 9 | 9 | 1.027089655917026 | 1.2168431069346988 | 0.8862077369059773 | 0 | 9 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 6 | 1.3091518960107837 | 1.5024189179792105 | 0.8898764893274275 | 1 | 5 |
| MEAN_REVERT | 1 | 1 | 0.8374693905570054 | 0.9475005083103758 | 0.8838722335362303 | 0 | 1 |
| MOVER_AVWAP_SCALP | 6 | 6 | 1.659858546734062 | 1.9312769733970283 | 0.9856527786290308 | 2 | 3 |
| MOVER_TREND_PULLBACK | 42 | 42 | 3.5386551744785453 | 3.0 | 1.2135843830500743 | 29 | 11 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 0.9661835748792246 | 1.0362694300518127 | 0.9248210657045516 | 0 | 8 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 5.367008681925809 | 5.367008681925809 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 3 | 1.6437959147106207 | 1.5089455294749987 | 0 | 0 | 0 | 2 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 9 | 1.6982509962152175 | 1.7264979670054987 | 3 | 0 | 0 | 3 | 0 | 3 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 2.2924321520577315 | 1.9637619576849787 | 1 | 0 | 0 | 2 | 0 | 3 |
| MEAN_REVERT | 1 | 1.132635111967236 | 1.2562040854870515 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 6 | 1.8632668403581216 | 2.5154390214129494 | 4 | 1 | 1 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 42 | 6.24865274055726 | 3.95743693548386 | 6 | 3 | 1 | 35 | 8 | 1 |
| QUIET_COMPRESSION_BREAK | 9 | 2.177363407449229 | 1.5153162950879115 | 0 | 0 | 0 | 7 | 1 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 5.367 | 8263.779251098633 | 8265.706727981567 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.0 | 100.0 | 0.0 | 0.0 | -1.486 | 11099.339004039764 | 11099.339064121246 |
| FAILED_AUCTION_RECLAIM | 9 | 9 | 22.2 | 77.8 | 22.2 | 0.0 | -0.6803 | 11616.102808952332 | 11616.102908849716 |
| LIQUIDITY_SWEEP_REVERSAL | 6 | 6 | 50.0 | 33.3 | 50.0 | 0.0 | 0.0454 | 4680.149626493454 | 4680.399901390076 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.8375 | 10625.775856018066 | 10625.775877952576 |
| MOVER_AVWAP_SCALP | 6 | 6 | 0.0 | 50.0 | 0.0 | 0.0 | -1.4602 | 3273.3526034355164 | 3273.3526643514633 |
| MOVER_TREND_PULLBACK | 42 | 42 | 33.3 | 45.2 | 33.3 | 0.0 | 0.293 | 3003.4512494802475 | 3003.4513314962387 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 22.2 | 55.6 | 22.2 | 0.0 | -0.3371 | 12586.786310911179 | 12587.81833600998 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 631 | 5 | 490 | 0.0 | 0.0 | None | None | 141 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1068 | 14 | 925 | 0.0 | 0.0 | None | None | 143 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-54`
- Gating Δ: `6744`
- No-generation Δ: `-57786`
- Fast failures Δ: `2`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -1.7039, "current_avg_pnl": -1.486, "current_win_rate": 0.0, "previous_avg_pnl": 0.2179, "previous_win_rate": 50.0, "win_rate_delta": -50.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -0.1966, "current_avg_pnl": -0.6803, "current_win_rate": 22.2, "previous_avg_pnl": -0.4837, "previous_win_rate": 25.0, "win_rate_delta": -2.8}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": 0.0543, "current_avg_pnl": 0.0454, "current_win_rate": 50.0, "previous_avg_pnl": -0.0089, "previous_win_rate": 33.3, "win_rate_delta": 16.7}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.8812, "current_avg_pnl": -1.4602, "current_win_rate": 0.0, "previous_avg_pnl": 0.421, "previous_win_rate": 20.0, "win_rate_delta": -20.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.7244, "current_avg_pnl": 0.293, "current_win_rate": 33.3, "previous_avg_pnl": 1.0174, "previous_win_rate": 43.6, "win_rate_delta": -10.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.5109, "current_avg_pnl": -0.3371, "current_win_rate": 22.2, "previous_avg_pnl": 0.1738, "previous_win_rate": 16.7, "win_rate_delta": 5.5}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 1, "geometry_changed_delta": 0, "geometry_preserved_delta": 20, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -9, "geometry_changed_delta": 0, "geometry_preserved_delta": -164, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **LIQUIDITY_SWEEP_REVERSAL**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
