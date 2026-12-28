# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, MOVER_AVWAP_SCALP, QUIET_COMPRESSION_BREAK
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `1182` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 155 | 155 | 116 | 2 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 7239 | 7239 | 6588 | 17 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 51608 | 51619 | 33 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 58389 | 58389 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 57819 | 55864 | 2499 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 58445 | 57469 | 1119 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 57716 | 57540 | 226 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 47279 | 47295 | 0 | 0 | 0 | 0 | dependency-missing (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 58599 | 58645 | 11 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 58671 | 56591 | 3005 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 55652 | 61318 | 877 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 51658 | 48320 | 7246 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 57288 | 57288 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 58393 | 58431 | 2 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 57776 | 57590 | 221 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 59603 | 57983 | 2278 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 57296 | 57590 | 109 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 46784 | 45080 | 2057 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 47145 | 46812 | 460 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 51558 | 51583 | 22 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 47296 | 47339 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 3543 | 3543 | 3164 | 5 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 671 | 671 | 136 | 3 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 9 | 9 | 4 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 10621 | 10621 | 10496 | 7 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 24 | 24 | 8 | 7 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 6203 | 6203 | 5659 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1627 | 1627 | 1119 | 29 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 17528 | 17528 | 10983 | 219 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 916 | 916 | 533 | 35 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4601 | 4601 | 4452 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 391 | 391 | 296 | 6 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1727 | 1727 | 1530 | 25 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 96 | 96 | 50 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=51619): breakout_not_found=27470, basic_filters_failed=12807, move_not_fresh=8831, breakout_stale=2068, retest_proximity_failed=367, volume_spike_missing=75, missing_fvg_or_orderblock=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=58390): cls_disabled_merged_into_lsr=58390
- **EVAL::DIVERGENCE_CONTINUATION** (total=55865): cvd_divergence_failed=24860, h1_trend_not_aligned=13753, basic_filters_failed=12316, ema_alignment_reject=4134, retest_proximity_failed=392, missing_fvg_or_orderblock=277, missing_cvd=133
- **EVAL::FAILED_AUCTION_RECLAIM** (total=57470): auction_not_detected=38872, basic_filters_failed=12147, reclaim_hold_failed=3432, tail_too_small=2099, regime_blocked=838, rsi_reject=82
- **EVAL::FUNDING_EXTREME** (total=57541): funding_not_extreme=41142, basic_filters_failed=11374, missing_funding_rate=2964, ema_alignment_reject=1145, rsi_reject=549, momentum_reject=214, cvd_divergence_failed=135, missing_fvg_or_orderblock=18
- **EVAL::LIQUIDATION_REVERSAL** (total=47295): cascade_threshold_not_met=35124, basic_filters_failed=11894, cvd_divergence_failed=133, rsi_reject=126, missing_fvg_or_orderblock=11, missing_cvd=5, volume_spike_missing=2
- **EVAL::MA_CROSS_TREND_SHIFT** (total=58646): no_ma_cross=44751, basic_filters_failed=12343, ma_cross_cooldown=993, ma_cross_htf_misaligned=559
- **EVAL::MEAN_REVERT** (total=56592): no_extension=48483, basic_filters_failed=8109
- **EVAL::MOVER_AVWAP_SCALP** (total=61319): no_avwap_tag=24412, no_mover_leg=18307, basic_filters_failed=13172, avwap_slope_against=3312, avwap_reclaim_no_volume=1219, no_avwap_reclaim=887, anchor_too_recent=10
- **EVAL::MOVER_TREND_PULLBACK** (total=48320): mover_run_too_small=27981, basic_filters_failed=13012, no_reclaim=6145, no_pullback_tag=1182
- **EVAL::OPENING_RANGE_BREAKOUT** (total=57289): feature_disabled=57289
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=58432): regime_blocked=34786, breakout_not_found=18322, basic_filters_failed=2761, adx_reject=2483, ema_alignment_reject=80
- **EVAL::QUIET_COMPRESSION_BREAK** (total=57591): regime_blocked=24263, compression_not_detected=18053, basic_filters_failed=9366, breakout_not_detected=5475, volume_confirmation_failed=409, rsi_reject=15, missing_fvg_or_orderblock=10
- **EVAL::RANGE_FADE** (total=57984): no_range_edge=49874, basic_filters_failed=8110
- **EVAL::SR_FLIP_RETEST** (total=57591): flip_close_not_confirmed=39554, basic_filters_failed=12106, h1_break_not_confirmed=1645, long_break_volume_thin=1637, retest_out_of_zone=1285, regime_blocked=827, reclaim_hold_failed=319, ema_alignment_reject=78, wick_quality_failed=45, whipsaw_flip=42, long_acceptance_not_held=30, missing_fvg_or_orderblock=23
- **EVAL::STANDARD** (total=45080): momentum_reject=17309, adx_reject=10017, basic_filters_failed=5939, sweeps_not_detected=5475, macd_reject=3139, ema_alignment_reject=2544, htf_poi_unanchored=592, rsi_reject=37, invalid_sl_geometry=19, mtf_reject=9
- **EVAL::TREND_PULLBACK** (total=46812): h1_trend_not_aligned=14625, ema_alignment_reject=7785, basic_filters_failed=6361, h1_pullback_not_confirmed=4693, ema_not_tested_prev=3560, no_ema_reclaim_close=3552, body_conviction_fail=2493, rsi_reject=2327, prev_already_below_emas=487, no_prev_low_break=273, prev_already_above_emas=236, no_prev_high_break=214, momentum_flat=75, ema21_not_tagged=65, missing_fvg_or_orderblock=45, momentum_reject=21
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=51583): breakout_not_found=32239, basic_filters_failed=12803, move_not_fresh=4541, breakout_stale=1554, retest_proximity_failed=350, volume_spike_missing=94, missing_fvg_or_orderblock=2
- **EVAL::WHALE_MOMENTUM** (total=47339): momentum_reject=34631, recent_ticks_insufficient=10593, basic_filters_failed=2115

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=1): execution:overextended=1
- **DIVERGENCE_CONTINUATION** (total=25): setup_compat:regime_VOLATILE_UNSUITABLE=25
- **FAILED_AUCTION_RECLAIM** (total=1184): setup_compat:regime_STRONG_TREND=867, execution:overextended=317
- **FUNDING_EXTREME_SIGNAL** (total=562): execution:trigger_not_confirmed=562
- **LIQUIDATION_REVERSAL** (total=9): execution:trigger_not_confirmed=9
- **LIQUIDITY_SWEEP_REVERSAL** (total=2960): execution:trigger_not_confirmed=991, execution:overextended=989, setup_compat:regime_STRONG_TREND=980
- **MA_CROSS_TREND_SHIFT** (total=15): setup_compat:regime_DIRTY_RANGE=9, setup_compat:regime_CLEAN_RANGE=5, execution:trigger_not_confirmed=1
- **MEAN_REVERT** (total=3636): setup_compat:regime_STRONG_TREND=1746, setup_compat:regime_WEAK_TREND=1606, execution:overextended=256, entry_quality=28
- **MOVER_AVWAP_SCALP** (total=839): execution:overextended=688, entry_quality=78, execution:trigger_not_confirmed=73
- **MOVER_TREND_PULLBACK** (total=7496): execution:trigger_not_confirmed=3341, execution:overextended=3137, entry_quality=1018
- **QUIET_COMPRESSION_BREAK** (total=4): execution:trigger_not_confirmed=4
- **RANGE_FADE** (total=3046): setup_compat:regime_STRONG_TREND=1441, setup_compat:regime_WEAK_TREND=1177, setup_compat:regime_VOLATILE_UNSUITABLE=331, execution:overextended=97
- **TREND_PULLBACK_EMA** (total=1281): setup_compat:regime_CLEAN_RANGE=821, setup_compat:regime_DIRTY_RANGE=412, entry_quality=30, setup_compat:regime_VOLATILE_UNSUITABLE=18
- **VOLUME_SURGE_BREAKOUT** (total=24): execution:overextended=24

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 109554 | 38.9% |
| QUIET | 64209 | 22.8% |
| TRENDING_DOWN | 61786 | 21.9% |
| TRENDING_UP | 40909 | 14.5% |
| VOLATILE | 5343 | 1.9% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **214**
- Average confidence gap to threshold: **14.07** (samples=214) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: 1000PEPEUSDT=25, HYPEUSDT=17, ENAUSDT=15, LINKUSDT=14, IDUSDT=14, MEUSDT=14, SUPERUSDT=11, TRUMPUSDT=9, SUIUSDT=9, BTCUSDT=8

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 10 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 24 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 127 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 8 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 48 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 154 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 25 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 20 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 30 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 6 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 53 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 5 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 4 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 37 |
| MA_CROSS_TREND_SHIFT | filtered | quiet_scalp_min_confidence | 2 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 8 |
| MEAN_REVERT | filtered | min_confidence | 10 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 3 |
| MEAN_REVERT | kept | min_confidence_pass | 4 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 114 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 7 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 151 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 809 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 40 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 1911 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 103 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 87 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 84 |
| SR_FLIP_RETEST | filtered | min_confidence | 18 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 16 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 26 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 16 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 67 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 31 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 4 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 58.30 | 61.00 | 2.70 | 20.50 | 17.60 | 20.00 | 3.00 | 9.00 |
| BREAKDOWN_SHORT | kept | 24 | 77.05 | 65.00 | -12.05 | 19.33 | 17.59 | 20.00 | 4.50 | 4.25 |
| DIVERGENCE_CONTINUATION | filtered | 135 | 56.12 | 64.37 | 8.25 | 20.31 | 19.78 | 18.27 | 1.50 | 12.25 |
| DIVERGENCE_CONTINUATION | kept | 48 | 69.31 | 65.00 | -4.31 | 20.11 | 19.84 | 17.69 | 1.15 | -1.66 |
| FAILED_AUCTION_RECLAIM | filtered | 179 | 49.83 | 64.40 | 14.57 | 21.92 | 19.05 | 20.00 | 2.27 | 8.45 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.67 | 65.00 | -4.67 | 21.93 | 18.37 | 20.00 | 2.75 | 4.50 |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 48.62 | 64.00 | 15.38 | 20.69 | 14.90 | 17.11 | 3.92 | 7.15 |
| FUNDING_EXTREME_SIGNAL | kept | 53 | 66.25 | 65.00 | -1.25 | 19.33 | 14.63 | 16.73 | 3.98 | 6.19 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 9 | 57.23 | 62.78 | 5.55 | 21.37 | 18.68 | 17.33 | 0.89 | 10.26 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 37 | 69.51 | 65.00 | -4.51 | 19.87 | 18.18 | 17.83 | 2.16 | 0.48 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 63.30 | 65.00 | 1.70 | 23.75 | 20.00 | 15.80 | 0.00 | 3.45 |
| MA_CROSS_TREND_SHIFT | kept | 8 | 72.46 | 65.00 | -7.46 | 20.25 | 18.35 | 15.80 | 0.00 | 0.60 |
| MEAN_REVERT | filtered | 13 | 55.97 | 63.46 | 7.49 | 19.86 | 18.28 | 15.35 | 0.00 | 3.81 |
| MEAN_REVERT | kept | 4 | 69.92 | 65.00 | -4.92 | 23.52 | 18.00 | 14.88 | 0.00 | 2.92 |
| MOVER_AVWAP_SCALP | filtered | 121 | 54.29 | 64.36 | 10.07 | 20.42 | 17.12 | 15.80 | 4.40 | 10.54 |
| MOVER_AVWAP_SCALP | kept | 151 | 78.40 | 65.00 | -13.40 | 20.31 | 16.26 | 15.80 | 4.57 | 2.02 |
| MOVER_TREND_PULLBACK | filtered | 849 | 59.27 | 64.46 | 5.19 | 19.70 | 19.01 | 15.80 | 3.59 | 10.93 |
| MOVER_TREND_PULLBACK | kept | 1911 | 76.14 | 65.00 | -11.14 | 20.22 | 18.61 | 15.80 | 4.39 | 2.07 |
| QUIET_COMPRESSION_BREAK | filtered | 190 | 51.67 | 64.77 | 13.10 | 21.25 | 19.50 | 20.00 | 0.00 | 8.59 |
| QUIET_COMPRESSION_BREAK | kept | 84 | 75.37 | 65.00 | -10.37 | 22.12 | 19.57 | 20.00 | 0.00 | 0.60 |
| SR_FLIP_RETEST | filtered | 18 | 57.17 | 62.56 | 5.39 | 21.79 | 20.00 | 17.04 | 1.44 | 10.61 |
| SR_FLIP_RETEST | kept | 16 | 69.89 | 65.00 | -4.89 | 21.38 | 20.00 | 15.81 | 2.66 | 4.94 |
| TREND_PULLBACK_EMA | filtered | 42 | 57.35 | 65.00 | 7.65 | 21.01 | 19.83 | 17.35 | 4.44 | 4.57 |
| TREND_PULLBACK_EMA | kept | 67 | 77.41 | 65.00 | -12.41 | 20.84 | 19.48 | 17.99 | 4.79 | 0.27 |
| VOLUME_SURGE_BREAKOUT | filtered | 31 | 48.66 | 62.68 | 14.02 | 19.16 | 15.43 | 20.00 | 3.08 | 7.35 |
| VOLUME_SURGE_BREAKOUT | kept | 4 | 76.42 | 65.00 | -11.42 | 21.20 | 17.25 | 20.00 | 5.50 | 3.50 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 58.30 | 17.00 | 14.00 | 12.00 | 14.00 | 5.00 | 2.30 | 3.00 |
| BREAKDOWN_SHORT | kept | 24 | 77.05 | 17.33 | 17.83 | 13.25 | 14.62 | 6.00 | 7.76 | 4.50 |
| DIVERGENCE_CONTINUATION | filtered | 135 | 56.12 | 21.44 | 14.89 | 4.42 | 12.81 | 5.53 | 8.43 | 1.50 |
| DIVERGENCE_CONTINUATION | kept | 48 | 69.31 | 22.50 | 11.96 | 6.38 | 13.54 | 5.52 | 8.86 | 1.15 |
| FAILED_AUCTION_RECLAIM | filtered | 179 | 49.83 | 18.78 | 16.30 | 6.23 | 13.89 | 6.10 | 5.71 | 2.27 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.67 | 23.80 | 14.80 | 5.10 | 13.25 | 5.30 | 9.17 | 2.75 |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 48.62 | 23.89 | 8.00 | 5.83 | 12.33 | 6.65 | 6.81 | 3.92 |
| FUNDING_EXTREME_SIGNAL | kept | 53 | 66.25 | 24.25 | 9.17 | 7.58 | 12.34 | 8.56 | 6.56 | 3.98 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 9 | 57.23 | 21.67 | 14.00 | 4.00 | 13.56 | 6.17 | 7.21 | 0.89 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 37 | 69.51 | 23.05 | 14.00 | 4.05 | 13.49 | 5.34 | 7.88 | 2.16 |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 63.30 | 20.00 | 14.00 | 4.50 | 15.50 | 3.75 | 9.00 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 8 | 72.46 | 21.50 | 14.00 | 8.25 | 15.12 | 5.88 | 8.31 | 0.00 |
| MEAN_REVERT | filtered | 13 | 55.97 | 18.85 | 16.46 | 15.00 | 13.00 | 5.00 | 6.47 | 0.00 |
| MEAN_REVERT | kept | 4 | 69.92 | 17.00 | 15.00 | 15.00 | 13.00 | 5.00 | 7.85 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 121 | 54.29 | 17.78 | 18.00 | 10.03 | 14.06 | 6.88 | 5.84 | 4.40 |
| MOVER_AVWAP_SCALP | kept | 151 | 78.40 | 20.19 | 18.00 | 11.40 | 13.74 | 6.64 | 8.45 | 4.57 |
| MOVER_TREND_PULLBACK | filtered | 849 | 59.27 | 17.09 | 18.02 | 7.81 | 12.30 | 5.93 | 9.29 | 3.59 |
| MOVER_TREND_PULLBACK | kept | 1911 | 76.14 | 19.07 | 18.04 | 8.12 | 12.74 | 6.77 | 9.33 | 4.39 |
| QUIET_COMPRESSION_BREAK | filtered | 190 | 51.67 | 18.56 | 16.17 | 12.08 | 14.16 | 5.81 | 6.49 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 84 | 75.37 | 18.14 | 17.67 | 11.75 | 13.82 | 6.75 | 8.73 | 0.00 |
| SR_FLIP_RETEST | filtered | 18 | 57.17 | 18.56 | 18.00 | 4.00 | 13.56 | 5.00 | 7.22 | 1.44 |
| SR_FLIP_RETEST | kept | 16 | 69.89 | 23.50 | 17.38 | 4.31 | 14.12 | 5.22 | 7.83 | 2.66 |
| TREND_PULLBACK_EMA | filtered | 42 | 57.35 | 14.36 | 18.00 | 7.75 | 15.57 | 6.38 | 8.27 | 4.44 |
| TREND_PULLBACK_EMA | kept | 67 | 77.41 | 17.63 | 18.00 | 7.59 | 14.31 | 7.83 | 9.36 | 4.79 |
| VOLUME_SURGE_BREAKOUT | filtered | 31 | 48.66 | 17.00 | 14.65 | 14.71 | 14.00 | 5.00 | 2.60 | 3.08 |
| VOLUME_SURGE_BREAKOUT | kept | 4 | 76.42 | 25.00 | 16.00 | 14.25 | 13.75 | 5.00 | 7.92 | 5.50 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 10 | 58.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.00 | **6.00** |
| BREAKDOWN_SHORT | kept | 24 | 77.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 | **0.25** |
| DIVERGENCE_CONTINUATION | filtered | 135 | 56.12 | 0.00 | 0.00 | 2.37 | 0.00 | 0.64 | 0.00 | 0.00 | 0.00 | **3.01** |
| DIVERGENCE_CONTINUATION | kept | 48 | 69.31 | 0.00 | 0.00 | 0.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.70** |
| FAILED_AUCTION_RECLAIM | filtered | 179 | 49.83 | 0.00 | 0.00 | 1.43 | 0.00 | 2.63 | 0.00 | 0.00 | 0.00 | **4.06** |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 36 | 48.62 | 0.00 | 0.00 | 3.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.96** |
| FUNDING_EXTREME_SIGNAL | kept | 53 | 66.25 | 0.00 | 0.00 | 4.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.53** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 9 | 57.23 | 0.00 | 0.00 | 4.44 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.44** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 37 | 69.51 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | filtered | 2 | 63.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 8 | 72.46 | 0.00 | 0.00 | 0.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.60** |
| MEAN_REVERT | filtered | 13 | 55.97 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | kept | 4 | 69.92 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 121 | 54.29 | 0.00 | 0.00 | 1.72 | 0.00 | 1.73 | 0.23 | 0.00 | 0.81 | **4.49** |
| MOVER_AVWAP_SCALP | kept | 151 | 78.40 | 0.00 | 0.00 | 1.23 | 0.00 | 0.37 | 0.07 | 0.00 | 0.11 | **1.78** |
| MOVER_TREND_PULLBACK | filtered | 849 | 59.27 | 0.00 | 0.00 | 1.81 | 0.00 | 1.93 | 0.01 | 0.00 | 0.00 | **3.75** |
| MOVER_TREND_PULLBACK | kept | 1911 | 76.14 | 0.00 | 0.00 | 0.72 | 0.00 | 0.28 | 0.01 | 0.00 | 0.00 | **1.01** |
| QUIET_COMPRESSION_BREAK | filtered | 190 | 51.67 | 0.00 | 0.00 | 1.66 | 0.00 | 0.49 | 0.05 | 0.00 | 2.70 | **4.90** |
| QUIET_COMPRESSION_BREAK | kept | 84 | 75.37 | 0.00 | 0.00 | 0.00 | 0.00 | 0.46 | 0.00 | 0.00 | 0.13 | **0.59** |
| SR_FLIP_RETEST | filtered | 18 | 57.17 | 0.00 | 0.00 | 1.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.67 | **2.27** |
| SR_FLIP_RETEST | kept | 16 | 69.89 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.38 | **0.38** |
| TREND_PULLBACK_EMA | filtered | 42 | 57.35 | 0.00 | 0.00 | 6.97 | 0.00 | 0.00 | 0.24 | 0.00 | 0.00 | **7.21** |
| TREND_PULLBACK_EMA | kept | 67 | 77.41 | 0.00 | 0.00 | 0.55 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.55** |
| VOLUME_SURGE_BREAKOUT | filtered | 31 | 48.66 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 5.03 | **5.03** |
| VOLUME_SURGE_BREAKOUT | kept | 4 | 76.42 | 0.00 | 0.00 | 2.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.00** |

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
- Outcomes recorded: **41008 held of 65594 seen** across 19 strategies; 914 cells past the sample floor; **312 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 20368 | 261/20107/0 | 41% | -0.25 | OFF_HOURS/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (+1.12R) | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.17R) |
| MOVER_AVWAP_SCALP | 4914 | 53/4861/0 | 41% | -0.21 | OFF_HOURS/MARKDOWN/NORMAL/BTC_NEUTRAL/MAJOR (+1.11R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 2131 | 125/2006/0 | 52% | -0.05 | NY/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.35R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-0.71R) |
| DIVERGENCE_CONTINUATION | 1954 | 36/1918/0 | 52% | +0.00 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| SHADOW_FUNDING_FADE | 1700 | 0/0/1700 | 26% | -0.56 | ASIA/RANGE/NORMAL/BTC_RISING (-0.16R) | NY/QUIET/COMPRESSED/BTC_RISING (-1.06R) |
| SHADOW_MEAN_REVERT | 1680 | 0/0/1680 | 38% | -0.23 | OVERLAP/MARKDOWN/CASCADE/BTC_NEUTRAL (+0.35R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.18R) |
| TREND_PULLBACK_EMA | 1667 | 18/1649/0 | 47% | -0.25 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | NY/QUIET/EXPANDED/BTC_RISING (-1.27R) |
| FAILED_AUCTION_RECLAIM | 1567 | 74/1493/0 | 40% | -0.24 | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.19R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/ALTCOIN (-1.18R) |
| SHADOW_RANGE_FADE | 1358 | 0/0/1358 | 33% | -0.24 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.32R) | NY/MARKUP/CASCADE/BTC_RISING (-0.98R) |
| LIQUIDITY_SWEEP_REVERSAL | 970 | 22/948/0 | 53% | -0.15 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.41R) |
| FUNDING_EXTREME_SIGNAL | 678 | 0/678/0 | 24% | -0.66 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-0.08R) | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING (-1.10R) |
| SR_FLIP_RETEST | 643 | 2/641/0 | 49% | -0.30 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| MEAN_REVERT | 594 | 12/582/0 | 28% | -0.51 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| VOLUME_SURGE_BREAKOUT | 444 | 0/444/0 | 27% | -0.53 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| SHADOW_CASCADE_REVERSAL | 128 | 0/0/128 | 63% | +0.06 | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.06R) | OVERLAP/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+0.06R) |
| RANGE_FADE | 106 | 0/106/0 | 8% | -0.72 | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) |
| BREAKDOWN_SHORT | 56 | 14/42/0 | 39% | -0.39 | — | — |
| MA_CROSS_TREND_SHIFT | 36 | 6/30/0 | 44% | -0.32 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 14 | 4/10/0 | 57% | +0.11 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.41R (n=16, NEGATIVE); `SR_FLIP_RETEST @ LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN` -1.30R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.30R (n=17, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 25 | 12% / -0.65R | 25 | 16% / -0.29R | +0.36 | **ATR** |
| TREND_PULLBACK_EMA | 143 | 45% / -0.33R | 143 | 58% / -0.06R | +0.27 | **ATR** |
| SR_FLIP_RETEST | 64 | 42% / -0.38R | 64 | 50% / -0.17R | +0.21 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 88 | 34% / -0.48R | 88 | 45% / -0.27R | +0.21 | **ATR** |
| MOVER_TREND_PULLBACK | 1913 | 47% / -0.16R | 1913 | 52% / -0.05R | +0.11 | **ATR** |
| FAILED_AUCTION_RECLAIM | 149 | 40% / -0.19R | 149 | 42% / -0.10R | +0.09 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 162 | 55% / -0.15R | 162 | 62% / -0.07R | +0.08 | **ATR** |
| DIVERGENCE_CONTINUATION | 193 | 48% / -0.04R | 193 | 55% / +0.01R | +0.05 | **ATR** |
| MOVER_AVWAP_SCALP | 270 | 54% / -0.01R | 270 | 59% / +0.03R | +0.04 | **ATR** |
| MEAN_REVERT | 48 | 42% / -0.25R | 48 | 42% / -0.23R | +0.02 | **ATR** |
| QUIET_COMPRESSION_BREAK | 359 | 50% / -0.05R | 359 | 50% / -0.06R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 13 | 46% / -0.20R | 13 | 46% / -0.19R | — | **MEASURING** |
| RANGE_FADE | 7 | 14% / -0.21R | 7 | 14% / -0.35R | — | **MEASURING** |
| BREAKDOWN_SHORT | 6 | 33% / -0.49R | 6 | 33% / -0.42R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 3125 | 27% | -0.20R | 252 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 270 | 58% | +0.03R | 101 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 18 | 17% | -0.29R | 16 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 195 | 37% / -0.10R | +0.55 | **SAR** |
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 2144 | 33% / -0.29R | +0.51 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 326 | 40% / -0.10R | +0.38 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 177 | 34% / -0.15R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 144 | 55% / +0.05R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 86 | 24% / -0.79R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 120 | 35% / -0.02R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 34 | 24% / -0.57R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 16 | 31% / -0.29R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 12 | 33% / -0.46R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 321 | 39% / -0.06R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 45 | 36% / -0.37R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 43 | 40% / -0.30R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 6 | 67% / +0.15R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 4 | 25% / -0.59R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.74R (bound 0.3) (streak 76/6) (sustained 76 cycles)
- **ALERT** `range_fade_emission` — 2354 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 76/6) (sustained 76 cycles)
- **ALERT** `tuned_variants` — 21 non-stamps — atr_arm_uncomputable=21 (seen=1317 stamped=193 skipped=1103) (streak 23/6) (sustained 23 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 6817416 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 17 arms current, none stalled; covering 2037/2037 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 36 arms current, none stalled; covering 1039/1039 signals (100%) | 0 |
| auto_dispatch | ok | 12 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=12. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 150/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48179.30 | 0 |
| candle_coverage | ok | 79/79 symbols with ≥20 15m candles, 79/79 updated within 45m [fresh=79; 72 Tier-1 futures + 7 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 287 dup bars, 0 undedupable; ws 0 out-of-order, 105 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 39 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +99 / upstream +32 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1237/1257 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | violating | 7 of 110 open dark rows are not being advanced (worst: MIRAUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 26/120) | 26 |
| dark_sar_arms | ok | no open arms; covering 1233/1253 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 2292499 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 72 rows | 0 |
| edge_reconciliation | violating | LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.74R (bound 0.3) (streak 76/6) | 76 |
| emission_controller | ok | last cycle 1s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=809, MOVER_AVWAP_SCALP=239, MOVER_TREND_PULLBACK=3965, RANGE_FADE=729, TREND_PULLBACK_EMA=258), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 1872 evaluated, 672 suppressed, 1169 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,288 reads/day of 50,000 [engine 1,288, signing 0]; top site runtime_tunables.doc at 286/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 40 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +25 / upstream +432 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 7992 frozen value(s) avoided; 73715 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.1h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.51R over n=582 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +51 / upstream +432 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 7 held, 7 with scan counts, 7 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 7 locked / 7 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2908 rows held, 4622749 evicted (sampled: execution:trigger_not_confirmed 400/1597945, execution:overextended 400/1393311, setup_compat:regime_STRONG_TREND 400/837256) | 0 |
| price_action_lane | ok | 118888 evaluated, 215 emitted; layer1 215 stamped / 0 blind; cooldown=16409, delta_opposed=10635, no_footprint=38006, no_opposing_target=119, no_sweep=42997, rr_below_floor=10507 | 0 |
| promoted_pair_integrity | ok | 7/7 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 2354 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 76/6) | 76 |
| range_fade_path | ok | output +41 / upstream +432 | 0 |
| sar_alignment_crosscheck | ok | 57/3618 disagreed (1.6%) | 0 |
| sar_exit_shadow | ok | output +24 / upstream +432 | 0 |
| sar_hold_arm | ok | 1761 held arms settled, 239 unscored, 35 still walking (25 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 22/76 unfetchable (29%); top cause: located bar does not contain the stamp; symbols: ADAUSDT, ARBUSDT, BNBUSDT, BTCUSDT, BTWUSDT +11 more | 0 |
| sar_live_arms | ok | 35 arms current, none stalled; covering 1039/1039 signals (100%) | 0 |
| sar_refresh_budget | ok | 1 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 476 records await one (54 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 2/12) | 2 |
| scan_cycle | ok | last 10.17s, worst 292.64s over 1521 lifetime cycles; lifetime 73 over 60s, 16 over 120s (plus 1/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 0.75s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 49742 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 18s ago (4.1s to run, worst 147.94s), 322 overrun(s) of 1515 cycles, TTL 900s; slowest router_delivery=0.96s, agents=0.4s, pair_context=0.38s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +2 / upstream +432 | 0 |
| structural_snap | ok | 6000/6000 measured, 39 blind, 0 levels moved (refusals: redetect_cooldown=211) | 0 |
| structural_veto_lane | ok | 379 stamped; 0 with no readable level book, 13 with clear air ahead, 243 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +432 / upstream +32 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 21 non-stamps — atr_arm_uncomputable=21 (seen=1317 stamped=193 skipped=1103) (streak 23/6) | 23 |
| unlock_shorts | ok | 14 open, 44 scheduled, calendar 9.6h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1317643`
- `Path funnel` emissions: `37`
- `Regime distribution` emissions: `37`
- `QUIET_SCALP_BLOCK` events: `214`
- `confidence_gate` events: `4062`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **50**
- Total REST-fallback activations: **1**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 1 | 48148 | 48148 | 48148 | 0 |
| futures_aggtrade | 23 | 21661 | 27644 | 28204 | 0 |
| futures_depth | 21 | 17660 | 38762 | 57122 | 0 |
| futures_liq | 3 | 10908 | 10908 | 14134 | 0 |
| futures_mover | 2 | 17025 | 17025 | 20692 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 1 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[absent=1120, present=222236] state[empty=1120, populated=222236] buckets[many=222236, none=1120] sources[none] quality[none]
- funding_rate: presence[absent=13963, present=209393] state[empty=13963, populated=209393] buckets[few=209393, none=13963] sources[none] quality[none]
- liquidation_clusters: presence[absent=122512, present=100844] state[empty=122512, populated=100844] buckets[few=84023, none=122512, some=16821] sources[none] quality[none]
- oi_snapshot: presence[absent=13403, present=209953] state[empty=13403, populated=209953] buckets[many=209306, none=13403, some=647] sources[none] quality[none]
- order_book: presence[absent=77730, present=145626] state[populated=145626, unavailable=77730] buckets[few=145626, none=77730] sources[book_ticker=145626, unavailable=77730] quality[none=77730, top_of_book_only=145626]
- orderblocks: presence[absent=223356] state[empty=223356] buckets[none=223356] sources[measured_dark=223356] quality[none]
- recent_ticks: presence[present=223356] state[populated=223356] buckets[many=223356] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `7.820728063583374` sec
- Median create→first breach: `4327.40304684639` sec
- Median create→terminal: `4327.403110027313` sec
- Median first breach→terminal: `8.487701416015625e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.7999999999999954 | 1.2783636944710768 | 0.6257999999999965 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 1.093733550344746 | 1.1592074090028008 | 0.9568801240071846 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 1.8160051559906352 | 3.0 | 0.6053350519968783 | 0 | 2 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 4.010287615464636 | 3.0 | 1.3367625384882118 | 1 | 0 |
| MEAN_REVERT | 1 | 1 | 1.5104570100697121 | 1.715170963815424 | 0.8806451612903226 | 0 | 1 |
| MOVER_AVWAP_SCALP | 4 | 4 | 3.1026387096475307 | 2.6255877318587553 | 1.1532211432718555 | 2 | 2 |
| MOVER_TREND_PULLBACK | 29 | 29 | 3.5568126705159195 | 3.0 | 1.3322546631687247 | 23 | 5 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.3930384473257444 | 1.3933898981449802 | 0.9999999999999871 | 0 | 1 |
| TREND_PULLBACK_EMA | 1 | 1 | 1.0794040049520408 | 1.5185945898702098 | 0.7107914200091379 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 2.684563758389264 | 2.684563758389264 | 0 | 0 | 0 | 0 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 2 | 1.640600366142579 | 1.640600366142579 | 0 | 0 | 0 | 0 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 2 | 3.632044538196583 | 3.632044538196583 | 0 | 0 | 0 | 0 | 0 | 2 |
| MA_CROSS_TREND_SHIFT | 1 | 23.587399334263935 | 5.321813593900989 | 0 | 0 | 0 | 1 | 0 | 0 |
| MEAN_REVERT | 1 | 1.572424477149497 | 1.5966398140976028 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 4 | 3.1026369437511843 | 3.4632346969344248 | 2 | 1 | 1 | 2 | 0 | 0 |
| MOVER_TREND_PULLBACK | 29 | 4.060738656644337 | 3.9511322829716033 | 9 | 1 | 0 | 19 | 2 | 1 |
| QUIET_COMPRESSION_BREAK | 10 | 3.482594898821196 | 3.482594898821196 | 0 | 0 | 0 | 0 | 0 | 10 |
| TREND_PULLBACK_EMA | 1 | 2.6613643315998727 | 2.6613643315998727 | 0 | 0 | 0 | 0 | 0 | 1 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 2.6846 | 106423.51767086983 | 106431.3246459961 |
| DIVERGENCE_CONTINUATION | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -1.1592 | 6874.3536465168 | 6874.353683590889 |
| FAILED_AUCTION_RECLAIM | 2 | 2 | 50.0 | 0.0 | 50.0 | 0.0 | 4.8089 | 4097.160760045052 | 4097.5883675813675 |
| MA_CROSS_TREND_SHIFT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -4.0103 | 6094.00671005249 | 6094.006760120392 |
| MEAN_REVERT | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 1.5966 | 8306.92965888977 | 8308.485172986984 |
| MOVER_AVWAP_SCALP | 4 | 4 | 0.0 | 50.0 | 0.0 | 0.0 | -1.3128 | 14841.226958036423 | 14841.2270154953 |
| MOVER_TREND_PULLBACK | 29 | 29 | 41.4 | 48.3 | 41.4 | 0.0 | 0.6854 | 3155.7979159355164 | 3155.797940969467 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 10.0 | 40.0 | 10.0 | 0.0 | -0.2994 | 35881.75061547756 | 35881.752032995224 |
| TREND_PULLBACK_EMA | 1 | 1 | 100.0 | 0.0 | 100.0 | 0.0 | 2.6614 | 708.1724030971527 | 709.0315580368042 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 391 | 6 | 296 | 0.0 | 0.0 | None | None | 95 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1727 | 25 | 1530 | 100.0 | 0.0 | 708.1724030971527 | 709.0315580368042 | 197 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `7`
- Gating Δ: `11134`
- No-generation Δ: `102641`
- Fast failures Δ: `-1`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -1.8666, "current_avg_pnl": -1.1592, "current_win_rate": 0.0, "previous_avg_pnl": 0.7074, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -1.441, "current_avg_pnl": -1.3128, "current_win_rate": 0.0, "previous_avg_pnl": 0.1282, "previous_win_rate": 50.0, "win_rate_delta": -50.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.2869, "current_avg_pnl": 0.6854, "current_win_rate": 41.4, "previous_avg_pnl": 0.3985, "previous_win_rate": 30.8, "win_rate_delta": 10.6}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.3149, "current_avg_pnl": -0.2994, "current_win_rate": 10.0, "previous_avg_pnl": -0.6143, "previous_win_rate": 10.0, "win_rate_delta": 0.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 3, "geometry_changed_delta": 0, "geometry_preserved_delta": 2, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 1, "geometry_changed_delta": 0, "geometry_preserved_delta": 105, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -5161.43, "median_terminal_delta_sec": -5160.57, "sl_rate_delta": -100.0, "win_rate_delta": 100.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
