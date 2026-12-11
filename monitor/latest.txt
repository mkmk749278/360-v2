# Runtime Truth Report

## Executive summary
- Overall health/freshness: **halted_by_breaker**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `14` sec (warning=False)
- Latest performance record age: `271` sec
- ⛔ **HALTED BY LOSS CIRCUIT BREAKER** — reason: 3 consecutive SL hits (max=3); cooldown remaining: 840.7s. This is a deliberate protective pause (not a crash); the stale heartbeat and zero-signal window are expected while halted.

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 78 | 78 | 43 | 3 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 7063 | 7063 | 6676 | 15 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 51468 | 51478 | 21 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 50986 | 50988 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 50686 | 48749 | 2227 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 51006 | 50394 | 671 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 51029 | 50879 | 183 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 42599 | 42606 | 2 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 51068 | 51081 | 18 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 51103 | 49376 | 2372 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 55137 | 60028 | 682 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 51501 | 45991 | 9102 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 50814 | 50816 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 50992 | 51003 | 3 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 50663 | 50617 | 67 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 51752 | 50229 | 2086 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 50415 | 50497 | 130 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 41927 | 40144 | 1996 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 42144 | 41952 | 272 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 51441 | 51454 | 12 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 42613 | 42538 | 112 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1731 | 1731 | 1344 | 8 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 529 | 529 | 140 | 5 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 11 | 11 | 10 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 8448 | 8448 | 8195 | 24 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 35 | 35 | 22 | 4 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4905 | 4905 | 4288 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1281 | 1281 | 629 | 50 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 21045 | 21045 | 14410 | 271 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 5 | 5 | 4 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 365 | 365 | 239 | 11 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4990 | 4990 | 4833 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 262 | 262 | 200 | 0 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1233 | 1233 | 1122 | 17 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 48 | 48 | 5 | 4 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 4225 | 4225 | 527 | 1 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=51478): breakout_not_found=25375, basic_filters_failed=15233, move_not_fresh=8079, breakout_stale=2065, retest_proximity_failed=603, volume_spike_missing=96, move_exhausted=23, missing_fvg_or_orderblock=4
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=50988): cls_disabled_merged_into_lsr=50988
- **EVAL::DIVERGENCE_CONTINUATION** (total=48749): cvd_divergence_failed=19547, basic_filters_failed=13253, h1_trend_not_aligned=11654, ema_alignment_reject=3501, retest_proximity_failed=588, missing_fvg_or_orderblock=206
- **EVAL::FAILED_AUCTION_RECLAIM** (total=50394): auction_not_detected=32191, basic_filters_failed=13012, reclaim_hold_failed=2103, regime_blocked=1880, tail_too_small=1187, rsi_reject=21
- **EVAL::FUNDING_EXTREME** (total=50879): funding_not_extreme=32960, basic_filters_failed=12649, missing_funding_rate=2777, ema_alignment_reject=1616, rsi_reject=488, momentum_reject=204, cvd_divergence_failed=149, missing_fvg_or_orderblock=36
- **EVAL::LIQUIDATION_REVERSAL** (total=42606): cascade_threshold_not_met=29092, basic_filters_failed=13024, cvd_divergence_failed=275, rsi_reject=189, missing_fvg_or_orderblock=24, volume_spike_missing=2
- **EVAL::MA_CROSS_TREND_SHIFT** (total=51081): no_ma_cross=36753, basic_filters_failed=13270, ma_cross_cooldown=876, ma_cross_htf_misaligned=182
- **EVAL::MEAN_REVERT** (total=49376): no_extension=39994, basic_filters_failed=9382
- **EVAL::MOVER_AVWAP_SCALP** (total=60028): no_avwap_tag=27631, basic_filters_failed=15430, no_mover_leg=10885, avwap_slope_against=3537, avwap_reclaim_no_volume=1525, no_avwap_reclaim=1007, anchor_too_recent=13
- **EVAL::MOVER_TREND_PULLBACK** (total=45991): mover_run_too_small=19180, basic_filters_failed=15332, no_reclaim=9839, no_pullback_tag=1640
- **EVAL::OPENING_RANGE_BREAKOUT** (total=50816): feature_disabled=50816
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=51003): regime_blocked=28066, breakout_not_found=15639, basic_filters_failed=5194, adx_reject=2026, ema_alignment_reject=78
- **EVAL::QUIET_COMPRESSION_BREAK** (total=50617): regime_blocked=24711, compression_not_detected=15404, basic_filters_failed=7805, breakout_not_detected=2441, volume_confirmation_failed=240, rsi_reject=12, missing_fvg_or_orderblock=4
- **EVAL::RANGE_FADE** (total=50229): no_range_edge=40841, basic_filters_failed=9388
- **EVAL::SR_FLIP_RETEST** (total=50497): flip_close_not_confirmed=31496, basic_filters_failed=12992, regime_blocked=1862, long_break_volume_thin=1348, retest_out_of_zone=1137, h1_break_not_confirmed=1013, reclaim_hold_failed=368, ema_alignment_reject=110, wick_quality_failed=59, whipsaw_flip=55, long_acceptance_not_held=46, missing_fvg_or_orderblock=11
- **EVAL::STANDARD** (total=40144): momentum_reject=12816, adx_reject=9579, basic_filters_failed=6986, sweeps_not_detected=3952, ema_alignment_reject=3383, macd_reject=2845, htf_poi_unanchored=515, rsi_reject=48, invalid_sl_geometry=18, mtf_reject=2
- **EVAL::TREND_PULLBACK** (total=41952): h1_trend_not_aligned=12926, basic_filters_failed=7900, ema_alignment_reject=5890, h1_pullback_not_confirmed=5059, ema_not_tested_prev=3450, no_ema_reclaim_close=2665, body_conviction_fail=1492, rsi_reject=1490, prev_already_below_emas=386, no_prev_low_break=273, no_prev_high_break=149, prev_already_above_emas=121, momentum_flat=82, ema21_not_tagged=47, missing_fvg_or_orderblock=15, momentum_reject=7
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=51454): breakout_not_found=30051, basic_filters_failed=15230, move_not_fresh=3868, breakout_stale=1386, retest_proximity_failed=721, volume_spike_missing=167, move_exhausted=22, missing_fvg_or_orderblock=9
- **EVAL::WHALE_MOMENTUM** (total=42538): momentum_reject=32958, recent_ticks_insufficient=6739, basic_filters_failed=2841

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=38): execution:overextended=35, context_floor=3
- **DIVERGENCE_CONTINUATION** (total=191): setup_compat:regime_VOLATILE_UNSUITABLE=187, execution:overextended=3, setup_compat:regime_BREAKOUT_EXPANSION=1
- **FAILED_AUCTION_RECLAIM** (total=563): execution:overextended=328, setup_compat:regime_STRONG_TREND=181, setup_compat:regime_VOLATILE_UNSUITABLE=54
- **FUNDING_EXTREME_SIGNAL** (total=425): execution:trigger_not_confirmed=425
- **LIQUIDATION_REVERSAL** (total=11): execution:trigger_not_confirmed=11
- **LIQUIDITY_SWEEP_REVERSAL** (total=1970): execution:overextended=689, setup_compat:regime_STRONG_TREND=656, execution:trigger_not_confirmed=625
- **MA_CROSS_TREND_SHIFT** (total=20): setup_compat:regime_CLEAN_RANGE=9, setup_compat:regime_DIRTY_RANGE=5, execution:trigger_not_confirmed=4, execution:overextended=2
- **MEAN_REVERT** (total=3503): setup_compat:regime_STRONG_TREND=1604, setup_compat:regime_WEAK_TREND=1544, execution:overextended=353, entry_quality=2
- **MOVER_AVWAP_SCALP** (total=735): execution:overextended=521, execution:trigger_not_confirmed=108, entry_quality=106
- **MOVER_TREND_PULLBACK** (total=8312): execution:trigger_not_confirmed=3943, execution:overextended=3255, entry_quality=1114
- **POST_DISPLACEMENT_CONTINUATION** (total=4): execution:overextended=4
- **RANGE_FADE** (total=2621): setup_compat:regime_WEAK_TREND=1153, setup_compat:regime_STRONG_TREND=986, execution:overextended=239, setup_compat:regime_VOLATILE_UNSUITABLE=219, context_edge=16, setup_compat:regime_BREAKOUT_EXPANSION=8
- **TREND_PULLBACK_EMA** (total=1016): setup_compat:regime_CLEAN_RANGE=757, setup_compat:regime_DIRTY_RANGE=201, entry_quality=30, setup_compat:regime_VOLATILE_UNSUITABLE=28
- **VOLUME_SURGE_BREAKOUT** (total=20): execution:overextended=20
- **WHALE_MOMENTUM** (total=2764): execution:trigger_not_confirmed=2651, context_floor=113

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 99170 | 38.2% |
| TRENDING_DOWN | 68302 | 26.3% |
| QUIET | 40869 | 15.7% |
| TRENDING_UP | 39957 | 15.4% |
| VOLATILE | 11229 | 4.3% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **111**
- Average confidence gap to threshold: **13.69** (samples=111) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: ETHUSDT=27, BTCUSDT=14, SKYAIUSDT=13, NEARUSDT=12, TRXUSDT=11, DOTUSDT=9, TRUMPUSDT=7, BNBUSDT=6, LAUSDT=5, BTWUSDT=5

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 24 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 52 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 8 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 63 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 133 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 1 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 86 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 29 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 12 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 25 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 10 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 86 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 5 |
| MEAN_REVERT | filtered | min_confidence | 4 |
| MEAN_REVERT | kept | min_confidence_pass | 2 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 81 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 277 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 753 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 30 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2221 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 1 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 21 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 16 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 60 |
| SR_FLIP_RETEST | filtered | min_confidence | 11 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 8 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 36 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 19 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 16 |
| WHALE_MOMENTUM | filtered | min_confidence | 49 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 41 |
| WHALE_MOMENTUM | kept | min_confidence_pass | 1 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 24 | 74.30 | 65.00 | -9.30 | 19.25 | 15.42 | 20.00 | 4.83 | 3.27 |
| DIVERGENCE_CONTINUATION | filtered | 60 | 58.21 | 64.47 | 6.26 | 20.85 | 19.38 | 17.94 | 0.15 | 9.40 |
| DIVERGENCE_CONTINUATION | kept | 63 | 68.93 | 65.00 | -3.93 | 19.99 | 19.78 | 18.28 | 1.08 | 0.34 |
| FAILED_AUCTION_RECLAIM | filtered | 134 | 51.08 | 62.93 | 11.85 | 20.55 | 18.36 | 20.00 | 1.98 | 7.45 |
| FAILED_AUCTION_RECLAIM | kept | 86 | 68.58 | 65.00 | -3.58 | 21.77 | 17.97 | 20.00 | 3.72 | 1.98 |
| FUNDING_EXTREME_SIGNAL | filtered | 29 | 53.34 | 63.21 | 9.87 | 20.96 | 15.79 | 17.64 | 3.17 | 7.11 |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 66.10 | 65.00 | -1.10 | 20.27 | 15.20 | 17.00 | 3.17 | 2.33 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 57.26 | 65.00 | 7.74 | 20.39 | 19.03 | 16.54 | 0.89 | 12.89 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 86 | 69.65 | 65.00 | -4.65 | 21.81 | 18.93 | 17.31 | 2.63 | 0.80 |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.00 | 65.00 | -3.00 | 20.50 | 18.24 | 15.80 | 0.00 | 0.00 |
| MEAN_REVERT | filtered | 4 | 57.70 | 61.00 | 3.30 | 21.05 | 14.00 | 16.30 | 0.00 | 12.00 |
| MEAN_REVERT | kept | 2 | 71.45 | 65.00 | -6.45 | 20.70 | 14.60 | 15.05 | 0.00 | 2.40 |
| MOVER_AVWAP_SCALP | filtered | 81 | 55.31 | 63.69 | 8.38 | 19.77 | 15.22 | 15.80 | 3.73 | 10.73 |
| MOVER_AVWAP_SCALP | kept | 277 | 80.24 | 65.00 | -15.24 | 20.29 | 15.31 | 15.80 | 4.14 | 2.14 |
| MOVER_TREND_PULLBACK | filtered | 783 | 54.32 | 64.49 | 10.17 | 19.64 | 18.34 | 15.80 | 3.80 | 18.80 |
| MOVER_TREND_PULLBACK | kept | 2221 | 76.67 | 65.00 | -11.67 | 20.25 | 18.56 | 15.80 | 4.37 | 1.40 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 79.00 | 65.00 | -14.00 | 21.20 | 20.00 | 19.60 | 4.50 | 6.00 |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 53.44 | 65.00 | 11.56 | 21.10 | 19.28 | 20.00 | 0.00 | 10.57 |
| QUIET_COMPRESSION_BREAK | kept | 60 | 74.07 | 65.00 | -9.07 | 22.07 | 19.53 | 20.00 | 0.00 | -0.35 |
| SR_FLIP_RETEST | filtered | 11 | 57.69 | 62.09 | 4.40 | 22.99 | 20.00 | 17.82 | 3.23 | 13.25 |
| TREND_PULLBACK_EMA | filtered | 8 | 60.25 | 65.00 | 4.75 | 20.15 | 20.00 | 20.00 | 4.50 | 5.75 |
| TREND_PULLBACK_EMA | kept | 36 | 75.49 | 65.00 | -10.49 | 21.43 | 19.86 | 18.76 | 4.93 | 0.02 |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.00 | 65.00 | 15.00 | 18.89 | 16.03 | 20.00 | 4.97 | 18.45 |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 73.49 | 65.00 | -8.49 | 20.55 | 17.12 | 20.00 | 4.44 | 3.71 |
| WHALE_MOMENTUM | filtered | 90 | 50.02 | 63.86 | 13.84 | 23.51 | 15.65 | 17.00 | 0.00 | 12.06 |
| WHALE_MOMENTUM | kept | 1 | 66.00 | 65.00 | -1.00 | 21.00 | 20.00 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 24 | 74.30 | 19.67 | 17.67 | 12.12 | 11.00 | 4.90 | 7.39 | 4.83 |
| DIVERGENCE_CONTINUATION | filtered | 60 | 58.21 | 23.27 | 12.33 | 5.00 | 13.43 | 5.70 | 8.73 | 0.15 |
| DIVERGENCE_CONTINUATION | kept | 63 | 68.93 | 22.33 | 14.51 | 4.29 | 13.98 | 5.55 | 8.87 | 1.08 |
| FAILED_AUCTION_RECLAIM | filtered | 134 | 51.08 | 19.37 | 16.99 | 4.99 | 13.75 | 6.73 | 6.14 | 1.98 |
| FAILED_AUCTION_RECLAIM | kept | 86 | 68.58 | 21.56 | 16.51 | 3.42 | 12.24 | 6.88 | 6.41 | 3.72 |
| FUNDING_EXTREME_SIGNAL | filtered | 29 | 53.34 | 25.00 | 8.34 | 6.21 | 12.62 | 6.38 | 5.46 | 3.17 |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 66.10 | 24.33 | 9.83 | 5.25 | 11.17 | 6.92 | 7.77 | 3.17 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 57.26 | 24.31 | 15.14 | 4.46 | 13.26 | 5.10 | 6.97 | 0.89 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 86 | 69.65 | 24.33 | 14.33 | 5.06 | 11.53 | 5.94 | 6.67 | 2.63 |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.00 | 20.20 | 14.00 | 4.80 | 14.00 | 5.80 | 9.20 | 0.00 |
| MEAN_REVERT | filtered | 4 | 57.70 | 17.00 | 18.00 | 9.00 | 13.00 | 5.00 | 7.70 | 0.00 |
| MEAN_REVERT | kept | 2 | 71.45 | 25.00 | 15.00 | 10.50 | 13.00 | 5.00 | 5.35 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 81 | 55.31 | 17.64 | 18.47 | 12.26 | 14.31 | 6.08 | 4.86 | 3.73 |
| MOVER_AVWAP_SCALP | kept | 277 | 80.24 | 19.37 | 18.04 | 12.23 | 13.83 | 6.74 | 8.30 | 4.14 |
| MOVER_TREND_PULLBACK | filtered | 783 | 54.32 | 18.35 | 18.01 | 7.75 | 12.24 | 6.57 | 8.39 | 3.80 |
| MOVER_TREND_PULLBACK | kept | 2221 | 76.67 | 19.11 | 18.04 | 7.94 | 13.03 | 6.59 | 9.07 | 4.37 |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 79.00 | 17.00 | 18.00 | 15.00 | 14.00 | 8.50 | 8.00 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 53.44 | 18.08 | 16.27 | 10.78 | 14.00 | 8.20 | 6.80 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 60 | 74.07 | 17.93 | 16.53 | 10.95 | 14.00 | 8.19 | 6.96 | 0.00 |
| SR_FLIP_RETEST | filtered | 11 | 57.69 | 25.00 | 18.00 | 3.00 | 13.18 | 5.00 | 3.54 | 3.23 |
| TREND_PULLBACK_EMA | filtered | 8 | 60.25 | 5.75 | 18.00 | 7.50 | 14.00 | 10.00 | 10.00 | 4.50 |
| TREND_PULLBACK_EMA | kept | 36 | 75.49 | 17.06 | 18.00 | 7.50 | 13.69 | 6.43 | 9.07 | 4.93 |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.00 | 24.58 | 14.63 | 13.11 | 14.00 | 5.71 | 6.49 | 4.97 |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 73.49 | 18.56 | 15.75 | 12.56 | 13.25 | 5.00 | 7.64 | 4.44 |
| WHALE_MOMENTUM | filtered | 90 | 50.02 | 23.02 | 11.11 | 7.93 | 13.68 | 7.19 | 4.48 | 0.00 |
| WHALE_MOMENTUM | kept | 1 | 66.00 | 25.00 | 18.00 | 9.00 | 11.00 | 5.00 | 8.00 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 24 | 74.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | **0.40** |
| DIVERGENCE_CONTINUATION | filtered | 60 | 58.21 | 0.00 | 0.00 | 2.69 | 0.00 | 1.68 | 0.00 | 0.00 | 0.00 | **4.37** |
| DIVERGENCE_CONTINUATION | kept | 63 | 68.93 | 0.00 | 0.00 | 0.48 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.48** |
| FAILED_AUCTION_RECLAIM | filtered | 134 | 51.08 | 0.00 | 0.00 | 1.56 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.56** |
| FAILED_AUCTION_RECLAIM | kept | 86 | 68.58 | 0.00 | 0.00 | 1.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.40** |
| FUNDING_EXTREME_SIGNAL | filtered | 29 | 53.34 | 0.00 | 0.00 | 3.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.75** |
| FUNDING_EXTREME_SIGNAL | kept | 12 | 66.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 35 | 57.26 | 0.00 | 0.00 | 3.11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.11** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 86 | 69.65 | 0.00 | 0.00 | 0.65 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.65** |
| MA_CROSS_TREND_SHIFT | kept | 5 | 68.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 4 | 57.70 | 0.00 | 0.00 | 0.00 | 0.00 | 12.00 | 0.00 | 0.00 | 0.00 | **12.00** |
| MEAN_REVERT | kept | 2 | 71.45 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 81 | 55.31 | 0.00 | 0.00 | 4.13 | 0.00 | 0.15 | 0.25 | 0.00 | 0.31 | **4.84** |
| MOVER_AVWAP_SCALP | kept | 277 | 80.24 | 0.00 | 0.00 | 0.95 | 0.00 | 0.15 | 0.04 | 0.00 | 0.32 | **1.46** |
| MOVER_TREND_PULLBACK | filtered | 783 | 54.32 | 0.40 | 0.00 | 2.75 | 0.00 | 0.52 | 0.02 | 0.00 | 0.14 | **3.83** |
| MOVER_TREND_PULLBACK | kept | 2221 | 76.67 | 0.00 | 0.00 | 0.56 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | **0.57** |
| POST_DISPLACEMENT_CONTINUATION | kept | 1 | 79.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 37 | 53.44 | 0.00 | 0.00 | 0.00 | 0.00 | 1.16 | 0.00 | 0.00 | 3.79 | **4.95** |
| QUIET_COMPRESSION_BREAK | kept | 60 | 74.07 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | filtered | 11 | 57.69 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.00 | **6.00** |
| TREND_PULLBACK_EMA | filtered | 8 | 60.25 | 0.00 | 0.00 | 8.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.00** |
| TREND_PULLBACK_EMA | kept | 36 | 75.49 | 0.00 | 0.00 | 1.51 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.51** |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.00 | 0.00 | 0.00 | 2.95 | 0.00 | 0.00 | 0.00 | 0.00 | 0.57 | **3.52** |
| VOLUME_SURGE_BREAKOUT | kept | 16 | 73.49 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.90 | **0.90** |
| WHALE_MOMENTUM | filtered | 90 | 50.02 | 0.00 | 0.00 | 0.00 | 0.00 | 1.97 | 0.00 | 0.00 | 0.00 | **1.97** |
| WHALE_MOMENTUM | kept | 1 | 66.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `analyst_plan_cadence` — hourly plan missed: last plan 19.4h ago (streak 133/2) (sustained 133 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.75R (bound 0.3) (streak 211/6) (sustained 211 cycles)
- **ALERT** `range_fade_emission` — 225 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 7/6) (sustained 7 cycles)
- **ALERT** `tuned_variants` — 127 non-stamps — atr_arm_uncomputable=127 (seen=3409 stamped=630 skipped=2652) (streak 201/6) (sustained 201 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 41 fed / 0 quiet / 0 never delivered of 41 subscribed; 45181660 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 28 arms current, none stalled; covering 2094/2094 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | violating | hourly plan missed: last plan 19.4h ago (streak 133/2) | 133 |
| atr_trail_live_arms | violating | 1 live ATR-trail arms could not be advanced this cycle (0 no candles, 1 bars behind; 61 current): SKLUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 2/12) | 2 |
| auto_dispatch | ok | 71 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=72. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 170/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 46215.70 | 0 |
| candle_coverage | ok | 88/88 symbols with ≥20 15m candles, 88/88 updated within 45m [fresh=88; 74 Tier-1 futures + 14 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 941 dup bars, 0 undedupable; ws 0 out-of-order, 200 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 40 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +46 / upstream +13 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1373/1392 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 8 promoted today, nothing refused | 0 |
| dark_resolution | ok | 100 open rows, all advancing | 0 |
| dark_sar_arms | ok | no open arms; covering 1367/1386 signals (99%) | 0 |
| depth_feed | ok | 41/41 books fresh (stale 0, never 0, thin 0); 10367870 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 74 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.75R (bound 0.3) (streak 211/6) | 211 |
| emission_controller | ok | last cycle 1348s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=989, MOVER_AVWAP_SCALP=418, MOVER_TREND_PULLBACK=3988, RANGE_FADE=486, TREND_PULLBACK_EMA=119), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: cvd_aligned=69, mover_stack_15m=1. Held back in this window: cvd_aligned=31, mover_stack_15m=2. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 4/6) | 4 |
| firestore_read_budget | ok | 1,306 reads/day of 50,000 [engine 1,306, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4920 sealed bars over 41 symbols; 2137 incomplete, 5 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +16 / upstream +325 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 70610 frozen value(s) avoided; 219782 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6634 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +16 / upstream +325 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 14 held, 14 with scan counts, 12 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 6 locked / 6 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2493 rows held, 4303232 evicted (sampled: execution:trigger_not_confirmed 329/1492820, execution:overextended 327/1309392, setup_compat:regime_STRONG_TREND 329/768047) | 0 |
| price_action_lane | ok | 308687 evaluated, 795 emitted; layer1 795 stamped / 0 blind; cooldown=46095, delta_opposed=27318, no_footprint=124499, no_opposing_target=577, no_sweep=85655, rr_below_floor=23748 | 0 |
| promoted_pair_integrity | ok | 14/14 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 225 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.14R over n=3854, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 7/6) | 7 |
| range_fade_path | ok | output +34 / upstream +325 | 0 |
| sar_alignment_crosscheck | ok | 208/10210 disagreed (2.0%) | 0 |
| sar_exit_shadow | ok | output +14 / upstream +325 | 0 |
| sar_hold_arm | ok | 1815 held arms settled, 185 unscored, 56 still walking (45 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 11/75 unfetchable (15%); top cause: located bar does not contain the stamp; symbols: 1000CHEEMSUSDT, BTWUSDT, DOTUSDT, EDENUSDT, INJUSDT +4 more | 0 |
| sar_live_arms | violating | 1 live SAR arms could not be advanced this cycle (0 no candles, 1 bars behind; 55 current): SKLUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 6/12) | 6 |
| sar_refresh_budget | ok | 0 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 475 records await one (64 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 1/12) | 1 |
| scan_cycle | ok | last 32.11s, worst 281.89s over 3760 lifetime cycles; lifetime 379 over 60s, 112 over 120s (plus 1/0 during boot warm-up, not counted); recent 3/1 warn/kill breaches in 20/20 cycles; heartbeat age 72.62s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 133396 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 5m ago | 0 |
| snapshot_writer | ok | last cycle 8s ago (106.13s to run, worst 194.64s), 1473 overrun(s) of 4078 cycles, TTL 900s; slowest desk=28.33s, dark_promotion=14.01s, trail_governor=10.78s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=1, gate reads=0, withheld=1) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +81 / upstream +325 | 0 |
| structural_snap | ok | 6000/6000 measured, 46 blind, 0 levels moved (refusals: redetect_cooldown=719) | 0 |
| structural_veto_lane | ok | 1270 stamped; 0 with no readable level book, 70 with clear air ahead, 871 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +325 / upstream +13 | 0 |
| tuned_variants | violating | 127 non-stamps — atr_arm_uncomputable=127 (seen=3409 stamped=630 skipped=2652) (streak 201/6) | 201 |
| unlock_shorts | ok | 15 open, 45 scheduled, calendar 12.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1308025`
- `Path funnel` emissions: `31`
- `Regime distribution` emissions: `31`
- `QUIET_SCALP_BLOCK` events: `111`
- `confidence_gate` events: `4181`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **26**
- Total REST-fallback activations: **2**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 5 | 5349 | 5367 | 7705 | 0 |
| futures_aggtrade | 7 | 11610 | 39621 | 46422 | 0 |
| futures_depth | 6 | 10663 | 23421 | 43935 | 0 |
| futures_liq | 3 | 6657 | 6657 | 16199 | 0 |
| futures_mover | 5 | 6453 | 12675 | 23384 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 2 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=193463] state[populated=193463] buckets[many=193463] sources[none] quality[none]
- funding_rate: presence[absent=24086, present=169377] state[empty=24086, populated=169377] buckets[few=169377, none=24086] sources[none] quality[none]
- liquidation_clusters: presence[absent=103758, present=89705] state[empty=103758, populated=89705] buckets[few=72799, none=103758, some=16906] sources[none] quality[none]
- oi_snapshot: presence[absent=24088, present=169375] state[empty=24088, populated=169375] buckets[few=132, many=168360, none=24088, some=883] sources[none] quality[none]
- order_book: presence[absent=79883, present=113580] state[populated=113580, unavailable=79883] buckets[few=113580, none=79883] sources[book_ticker=113580, unavailable=79883] quality[none=79883, top_of_book_only=113580]
- orderblocks: presence[absent=193463] state[empty=193463] buckets[none=193463] sources[measured_dark=193463] quality[none]
- recent_ticks: presence[present=193463] state[populated=193463] buckets[many=193463] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `6.755143523216248` sec
- Median create→first breach: `4761.561052083969` sec
- Median create→terminal: `4761.561097145081` sec
- Median first breach→terminal: `6.699562072753906e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.2839350121597801 | 3.0 | 0.42797833738659335 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 0.8608206684799316 | 1.4254446061105432 | 0.6591312070998723 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 2.307502753538393 | 3.0 | 0.8673291659162963 | 0 | 6 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 2.218199290578449 | 3.0 | 0.7393997635261497 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 1.605504927008813 | 2.6498047772163527 | 0.6369151856027641 | 0 | 2 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 5.317844353656577 | 2.5700833575883557 | 2.1683664382779404 | 2 | 0 |
| MEAN_REVERT | 1 | 1 | 2.021987451559323 | 2.4758374155964513 | 0.8166883006217952 | 0 | 1 |
| MOVER_AVWAP_SCALP | 3 | 3 | 1.4934486621405867 | 1.8592554840848867 | 0.8032509114128833 | 1 | 2 |
| MOVER_TREND_PULLBACK | 33 | 33 | 3.8667731827457126 | 3.0 | 1.2889243942485709 | 25 | 8 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 1.4024777438530256 | 1.6310041923170024 | 0.8598860447198897 | 0 | 6 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 5.507474429583003 | 5.507474429583003 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 2 | 2.163255262447467 | 1.9677319364955923 | 0 | 0 | 0 | 1 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 6 | 4.691762008844828 | 3.7244563205088794 | 0 | 0 | 0 | 5 | 0 | 1 |
| FUNDING_EXTREME_SIGNAL | 1 | 3.3272989575577006 | 3.3272989575577006 | 0 | 0 | 0 | 0 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 5.6570599125811105 | 4.8618166924715265 | 1 | 0 | 0 | 1 | 0 | 0 |
| MA_CROSS_TREND_SHIFT | 2 | 30.250921496531586 | 4.643051843952369 | 0 | 0 | 0 | 2 | 0 | 0 |
| MEAN_REVERT | 1 | 3.3262594574644866 | 3.032976563941694 | 0 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 2.294261839390318 | 2.2401729898828595 | 2 | 0 | 0 | 1 | 0 | 0 |
| MOVER_TREND_PULLBACK | 33 | 7.332026972353331 | 4.015112238707184 | 9 | 3 | 1 | 24 | 4 | 0 |
| QUIET_COMPRESSION_BREAK | 9 | 4.293200820890494 | 2.4019826959308004 | 0 | 0 | 0 | 5 | 0 | 4 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 5.5075 | 21198.066444158554 | 21198.62685418129 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -1.3431 | 3653.7865384817123 | 3653.7865945100784 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 0.0 | 83.3 | 0.0 | 0.0 | -1.7467 | 7939.81965649128 | 7939.8196984529495 |
| FUNDING_EXTREME_SIGNAL | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 4.9424 | 1655.8093721866608 | 1661.7068331241608 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.5022 | 813.7887359857559 | 813.7888255119324 |
| MA_CROSS_TREND_SHIFT | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | -0.9355 | 25716.985404491425 | 25726.11543595791 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -2.022 | 3794.5135130882263 | 3794.513617038727 |
| MOVER_AVWAP_SCALP | 3 | 3 | 0.0 | 33.3 | 0.0 | 0.0 | -0.4978 | 8759.95665192604 | 8759.95669913292 |
| MOVER_TREND_PULLBACK | 33 | 33 | 33.3 | 39.4 | 33.3 | 0.0 | 0.6055 | 2729.895354986191 | 2733.1731050014496 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 22.2 | 44.4 | 22.2 | 0.0 | 0.032 | 27540.166554927826 | 27540.16663312912 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 262 | 0 | 200 | 0.0 | 0.0 | None | None | 62 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1233 | 17 | 1122 | 0.0 | 0.0 | None | None | 111 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `22`
- Gating Δ: `9064`
- No-generation Δ: `-5827`
- Fast failures Δ: `-1`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -1.6763, "current_avg_pnl": -1.7467, "current_win_rate": 0.0, "previous_avg_pnl": -0.0704, "previous_win_rate": 18.2, "win_rate_delta": -18.2}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -2.8091, "current_avg_pnl": -2.5022, "current_win_rate": 0.0, "previous_avg_pnl": 0.3069, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.2454, "current_avg_pnl": -0.4978, "current_win_rate": 0.0, "previous_avg_pnl": -0.7432, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.8352, "current_avg_pnl": 0.6055, "current_win_rate": 33.3, "previous_avg_pnl": -0.2297, "previous_win_rate": 29.4, "win_rate_delta": 3.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.388, "current_avg_pnl": 0.032, "current_win_rate": 22.2, "previous_avg_pnl": -0.356, "previous_win_rate": 14.3, "win_rate_delta": 7.9}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -6, "geometry_changed_delta": 0, "geometry_preserved_delta": -118, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -8, "geometry_changed_delta": 0, "geometry_preserved_delta": -37, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
