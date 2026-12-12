# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, FAILED_AUCTION_RECLAIM, MOVER_AVWAP_SCALP
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `3` sec (warning=False)
- Latest performance record age: `458` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 75 | 75 | 21 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5719 | 5719 | 5025 | 8 | low-sample (none) |
| EVAL::BREAKDOWN_SHORT | 72312 | 72307 | 24 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 70184 | 70185 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 69944 | 68321 | 1854 | 0 | 0 | 0 | low-sample (basic_filters_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 70200 | 69132 | 1123 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 70514 | 70333 | 210 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 61853 | 61858 | 3 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 70257 | 70287 | 5 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 70297 | 68103 | 2933 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 76145 | 81116 | 583 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 72342 | 66153 | 9937 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 70241 | 70241 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 70188 | 70199 | 0 | 0 | 0 | 0 | non-generating (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 69923 | 69806 | 132 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 71041 | 69474 | 1940 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 69621 | 69750 | 137 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 61022 | 58518 | 2742 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 61264 | 60983 | 345 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 72283 | 72303 | 7 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 61866 | 61799 | 110 | 0 | 0 | 0 | low-sample (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2980 | 2980 | 2371 | 9 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 926 | 926 | 135 | 2 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 9 | 9 | 8 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 13481 | 13481 | 13056 | 24 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 7 | 7 | 6 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 7618 | 7618 | 6733 | 1 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1618 | 1618 | 561 | 41 | active-low-quality (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 28146 | 28146 | 17137 | 263 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 663 | 663 | 384 | 30 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 4588 | 4588 | 4277 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 671 | 671 | 332 | 6 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1180 | 1180 | 953 | 25 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 59 | 59 | 13 | 4 | low-sample (none) |
| WHALE_MOMENTUM | 0 | 0 | 7465 | 7465 | 397 | 4 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=72307): breakout_not_found=35044, basic_filters_failed=25290, move_not_fresh=8383, breakout_stale=2351, retest_proximity_failed=1022, volume_spike_missing=210, move_exhausted=7
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=70185): cls_disabled_merged_into_lsr=70185
- **EVAL::DIVERGENCE_CONTINUATION** (total=68321): basic_filters_failed=22732, cvd_divergence_failed=22627, h1_trend_not_aligned=18803, ema_alignment_reject=3229, retest_proximity_failed=549, missing_fvg_or_orderblock=381
- **EVAL::FAILED_AUCTION_RECLAIM** (total=69132): auction_not_detected=38806, basic_filters_failed=22429, reclaim_hold_failed=3536, tail_too_small=2484, regime_blocked=1849, rsi_reject=28
- **EVAL::FUNDING_EXTREME** (total=70333): funding_not_extreme=42932, basic_filters_failed=22001, missing_funding_rate=2318, ema_alignment_reject=1768, rsi_reject=988, momentum_reject=169, cvd_divergence_failed=139, missing_fvg_or_orderblock=18
- **EVAL::LIQUIDATION_REVERSAL** (total=61858): cascade_threshold_not_met=38815, basic_filters_failed=22417, rsi_reject=330, cvd_divergence_failed=285, missing_fvg_or_orderblock=11
- **EVAL::MA_CROSS_TREND_SHIFT** (total=70287): no_ma_cross=46492, basic_filters_failed=22748, ma_cross_htf_misaligned=869, ma_cross_cooldown=178
- **EVAL::MEAN_REVERT** (total=68103): no_extension=52592, basic_filters_failed=15511
- **EVAL::MOVER_AVWAP_SCALP** (total=81116): no_avwap_tag=27913, basic_filters_failed=25548, no_mover_leg=18036, avwap_slope_against=6850, avwap_reclaim_no_volume=1572, no_avwap_reclaim=1164, anchor_too_recent=33
- **EVAL::MOVER_TREND_PULLBACK** (total=66153): mover_run_too_small=26747, basic_filters_failed=25414, no_reclaim=11971, no_pullback_tag=2021
- **EVAL::OPENING_RANGE_BREAKOUT** (total=70241): feature_disabled=70241
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=70199): regime_blocked=42652, breakout_not_found=16336, basic_filters_failed=8022, adx_reject=3095, ema_alignment_reject=94
- **EVAL::QUIET_COMPRESSION_BREAK** (total=69806): regime_blocked=29291, compression_not_detected=20472, basic_filters_failed=14395, breakout_not_detected=5061, volume_confirmation_failed=504, rsi_reject=81, missing_fvg_or_orderblock=2
- **EVAL::RANGE_FADE** (total=69474): no_range_edge=53957, basic_filters_failed=15517
- **EVAL::SR_FLIP_RETEST** (total=69750): flip_close_not_confirmed=40095, basic_filters_failed=22399, regime_blocked=1835, retest_out_of_zone=1651, h1_break_not_confirmed=1468, long_break_volume_thin=1317, reclaim_hold_failed=656, long_acceptance_not_held=250, wick_quality_failed=32, ema_alignment_reject=23, whipsaw_flip=14, missing_fvg_or_orderblock=10
- **EVAL::STANDARD** (total=58518): momentum_reject=16902, adx_reject=15518, basic_filters_failed=11703, sweeps_not_detected=5479, macd_reject=3988, ema_alignment_reject=3982, htf_poi_unanchored=852, rsi_reject=42, invalid_sl_geometry=37, mtf_reject=15
- **EVAL::TREND_PULLBACK** (total=60983): h1_trend_not_aligned=22593, basic_filters_failed=13258, ema_alignment_reject=7479, h1_pullback_not_confirmed=6271, ema_not_tested_prev=3379, no_ema_reclaim_close=3066, rsi_reject=1898, body_conviction_fail=1745, prev_already_below_emas=328, prev_already_above_emas=272, no_prev_low_break=218, no_prev_high_break=216, momentum_flat=108, ema21_not_tagged=85, momentum_reject=38, missing_fvg_or_orderblock=29
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=72303): breakout_not_found=36496, basic_filters_failed=25288, move_not_fresh=7533, breakout_stale=2081, retest_proximity_failed=724, volume_spike_missing=168, move_exhausted=8, missing_fvg_or_orderblock=5
- **EVAL::WHALE_MOMENTUM** (total=61799): momentum_reject=46309, recent_ticks_insufficient=10729, basic_filters_failed=4761

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **BREAKDOWN_SHORT** (total=3): context_floor=3
- **DIVERGENCE_CONTINUATION** (total=233): setup_compat:regime_VOLATILE_UNSUITABLE=213, setup_compat:regime_BREAKOUT_EXPANSION=17, execution:overextended=3
- **FAILED_AUCTION_RECLAIM** (total=1258): setup_compat:regime_STRONG_TREND=727, execution:overextended=524, setup_compat:regime_VOLATILE_UNSUITABLE=7
- **FUNDING_EXTREME_SIGNAL** (total=783): execution:trigger_not_confirmed=783
- **LIQUIDATION_REVERSAL** (total=9): execution:trigger_not_confirmed=9
- **LIQUIDITY_SWEEP_REVERSAL** (total=3702): execution:overextended=1319, setup_compat:regime_STRONG_TREND=1234, execution:trigger_not_confirmed=1149
- **MA_CROSS_TREND_SHIFT** (total=9): setup_compat:regime_VOLATILE_UNSUITABLE=3, setup_compat:regime_DIRTY_RANGE=2, execution:trigger_not_confirmed=2, setup_compat:regime_CLEAN_RANGE=1, execution:overextended=1
- **MEAN_REVERT** (total=5662): setup_compat:regime_STRONG_TREND=2718, setup_compat:regime_WEAK_TREND=2141, execution:overextended=781, entry_quality=22
- **MOVER_AVWAP_SCALP** (total=992): execution:overextended=477, execution:trigger_not_confirmed=320, entry_quality=195
- **MOVER_TREND_PULLBACK** (total=12576): execution:trigger_not_confirmed=6631, execution:overextended=4524, entry_quality=1421
- **POST_DISPLACEMENT_CONTINUATION** (total=2): execution:overextended=2
- **QUIET_COMPRESSION_BREAK** (total=28): execution:trigger_not_confirmed=28
- **RANGE_FADE** (total=2713): setup_compat:regime_WEAK_TREND=1115, setup_compat:regime_STRONG_TREND=955, setup_compat:regime_VOLATILE_UNSUITABLE=519, setup_compat:regime_BREAKOUT_EXPANSION=66, execution:overextended=55, context_edge=3
- **TREND_PULLBACK_EMA** (total=1006): setup_compat:regime_CLEAN_RANGE=553, setup_compat:regime_DIRTY_RANGE=309, setup_compat:regime_VOLATILE_UNSUITABLE=98, entry_quality=46
- **VOLUME_SURGE_BREAKOUT** (total=13): execution:overextended=13
- **WHALE_MOMENTUM** (total=6695): execution:trigger_not_confirmed=6517, context_floor=178

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 135304 | 32.9% |
| QUIET | 102760 | 25.0% |
| TRENDING_UP | 78267 | 19.0% |
| TRENDING_DOWN | 75369 | 18.3% |
| VOLATILE | 19752 | 4.8% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **347**
- Average confidence gap to threshold: **17.54** (samples=347) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BTCUSDT=103, ETHUSDT=46, ZECUSDT=37, ADAUSDT=26, XRPUSDT=23, DOGEUSDT=16, AAVEUSDT=16, AVAXUSDT=14, BABYUSDT=14, 1000PEPEUSDT=11

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | filtered | min_confidence | 40 |
| BREAKDOWN_SHORT | kept | min_confidence_pass | 1 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 87 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 5 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 57 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 275 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 40 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 46 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 119 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 5 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 53 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 12 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 65 |
| MEAN_REVERT | filtered | min_confidence | 89 |
| MEAN_REVERT | kept | min_confidence_pass | 17 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 300 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 7 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 287 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 1989 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 47 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2731 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 116 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 28 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 96 |
| SR_FLIP_RETEST | filtered | min_confidence | 5 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 3 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 42 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 86 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 1 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 50 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 19 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 17 |
| WHALE_MOMENTUM | filtered | min_confidence | 138 |
| WHALE_MOMENTUM | filtered | quiet_scalp_min_confidence | 111 |
| WHALE_MOMENTUM | filtered | execution_component_floor | 2 |
| WHALE_MOMENTUM | kept | min_confidence_pass | 12 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 40 | 58.05 | 63.40 | 5.35 | 20.60 | 17.19 | 20.00 | 3.17 | 9.12 |
| BREAKDOWN_SHORT | kept | 1 | 80.80 | 65.00 | -15.80 | 20.40 | 19.20 | 20.00 | 6.00 | 6.20 |
| DIVERGENCE_CONTINUATION | filtered | 92 | 54.45 | 62.84 | 8.39 | 20.24 | 19.75 | 16.89 | 0.54 | 13.44 |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.75 | 65.00 | -5.75 | 20.48 | 19.53 | 17.84 | 1.60 | 2.26 |
| FAILED_AUCTION_RECLAIM | filtered | 315 | 46.45 | 63.14 | 16.69 | 20.94 | 17.95 | 20.00 | 2.12 | 11.55 |
| FAILED_AUCTION_RECLAIM | kept | 46 | 71.02 | 65.00 | -6.02 | 21.95 | 19.17 | 20.00 | 2.36 | 1.25 |
| FUNDING_EXTREME_SIGNAL | filtered | 124 | 46.93 | 63.26 | 16.33 | 19.90 | 13.96 | 16.71 | 3.44 | 6.11 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 69.40 | 65.00 | -4.40 | 21.10 | 14.00 | 17.00 | 5.00 | 0.60 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 65 | 50.46 | 63.46 | 13.00 | 20.20 | 17.71 | 17.07 | 2.34 | 18.31 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 65 | 69.77 | 65.00 | -4.77 | 22.13 | 19.27 | 17.48 | 2.06 | -0.08 |
| MEAN_REVERT | filtered | 89 | 50.01 | 64.91 | 14.90 | 21.86 | 16.74 | 14.57 | 0.00 | 12.65 |
| MEAN_REVERT | kept | 17 | 66.97 | 65.00 | -1.97 | 21.06 | 15.94 | 17.85 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 307 | 55.64 | 63.08 | 7.44 | 20.22 | 16.22 | 15.80 | 4.80 | 17.09 |
| MOVER_AVWAP_SCALP | kept | 287 | 77.37 | 65.00 | -12.37 | 20.39 | 16.80 | 15.80 | 4.77 | 2.55 |
| MOVER_TREND_PULLBACK | filtered | 2036 | 56.94 | 64.34 | 7.40 | 20.39 | 18.48 | 15.80 | 4.35 | 12.74 |
| MOVER_TREND_PULLBACK | kept | 2731 | 74.02 | 65.00 | -9.02 | 20.17 | 18.65 | 15.80 | 4.35 | 3.48 |
| QUIET_COMPRESSION_BREAK | filtered | 144 | 54.85 | 65.00 | 10.15 | 21.43 | 19.39 | 20.00 | 0.00 | 5.37 |
| QUIET_COMPRESSION_BREAK | kept | 96 | 70.54 | 65.00 | -5.54 | 21.21 | 19.47 | 20.00 | 0.00 | 0.63 |
| SR_FLIP_RETEST | filtered | 8 | 58.30 | 65.00 | 6.70 | 22.05 | 20.00 | 15.88 | 2.19 | 11.75 |
| SR_FLIP_RETEST | kept | 42 | 68.79 | 65.00 | -3.79 | 21.41 | 20.00 | 15.75 | 2.04 | 2.24 |
| TREND_PULLBACK_EMA | filtered | 87 | 54.74 | 65.00 | 10.26 | 20.65 | 19.67 | 18.16 | 4.86 | 13.66 |
| TREND_PULLBACK_EMA | kept | 50 | 74.20 | 65.00 | -9.20 | 20.30 | 19.56 | 17.54 | 4.90 | 2.42 |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.37 | 62.47 | 12.10 | 21.12 | 19.01 | 20.00 | 3.92 | 7.72 |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 74.04 | 65.00 | -9.04 | 19.81 | 17.51 | 20.00 | 4.88 | 8.35 |
| WHALE_MOMENTUM | filtered | 251 | 43.44 | 63.96 | 20.52 | 23.58 | 14.91 | 17.00 | 0.00 | 13.34 |
| WHALE_MOMENTUM | kept | 12 | 64.15 | 65.00 | 0.85 | 23.43 | 17.87 | 17.00 | 0.00 | 10.00 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 40 | 58.05 | 17.00 | 14.00 | 12.00 | 11.53 | 5.00 | 4.47 | 3.17 |
| BREAKDOWN_SHORT | kept | 1 | 80.80 | 25.00 | 18.00 | 12.00 | 11.00 | 5.00 | 10.00 | 6.00 |
| DIVERGENCE_CONTINUATION | filtered | 92 | 54.45 | 21.96 | 12.02 | 6.91 | 12.97 | 5.51 | 8.79 | 0.54 |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.75 | 24.72 | 17.30 | 4.05 | 13.33 | 5.32 | 7.53 | 1.60 |
| FAILED_AUCTION_RECLAIM | filtered | 315 | 46.45 | 20.47 | 15.52 | 6.74 | 13.32 | 6.21 | 6.09 | 2.12 |
| FAILED_AUCTION_RECLAIM | kept | 46 | 71.02 | 21.65 | 17.13 | 4.17 | 13.78 | 7.70 | 5.54 | 2.36 |
| FUNDING_EXTREME_SIGNAL | filtered | 124 | 46.93 | 24.74 | 8.16 | 4.67 | 13.43 | 6.69 | 5.69 | 3.44 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 69.40 | 25.00 | 8.00 | 6.00 | 15.00 | 5.00 | 6.00 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 65 | 50.46 | 24.23 | 14.06 | 5.03 | 10.98 | 5.22 | 6.90 | 2.34 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 65 | 69.77 | 23.65 | 14.25 | 4.89 | 12.98 | 6.85 | 5.24 | 2.06 |
| MEAN_REVERT | filtered | 89 | 50.01 | 17.63 | 15.71 | 13.79 | 13.00 | 5.00 | 6.51 | 0.00 |
| MEAN_REVERT | kept | 17 | 66.97 | 17.47 | 14.00 | 12.00 | 13.00 | 5.00 | 5.50 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 307 | 55.64 | 19.77 | 18.00 | 10.82 | 12.83 | 6.01 | 6.28 | 4.80 |
| MOVER_AVWAP_SCALP | kept | 287 | 77.37 | 19.36 | 18.00 | 11.59 | 13.90 | 7.44 | 9.10 | 4.77 |
| MOVER_TREND_PULLBACK | filtered | 2036 | 56.94 | 18.12 | 18.02 | 7.91 | 12.94 | 5.95 | 9.12 | 4.35 |
| MOVER_TREND_PULLBACK | kept | 2731 | 74.02 | 19.49 | 18.03 | 8.08 | 13.26 | 6.50 | 9.08 | 4.35 |
| QUIET_COMPRESSION_BREAK | filtered | 144 | 54.85 | 18.06 | 17.22 | 11.19 | 13.92 | 6.72 | 5.77 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 96 | 70.54 | 17.83 | 16.67 | 11.41 | 14.04 | 5.57 | 7.23 | 0.00 |
| SR_FLIP_RETEST | filtered | 8 | 58.30 | 18.00 | 14.25 | 7.50 | 14.00 | 6.88 | 7.24 | 2.19 |
| SR_FLIP_RETEST | kept | 42 | 68.79 | 21.38 | 12.29 | 7.86 | 13.86 | 5.57 | 8.05 | 2.04 |
| TREND_PULLBACK_EMA | filtered | 87 | 54.74 | 11.31 | 18.00 | 7.60 | 14.07 | 8.22 | 8.31 | 4.86 |
| TREND_PULLBACK_EMA | kept | 50 | 74.20 | 18.94 | 18.00 | 7.77 | 14.90 | 8.48 | 8.91 | 4.90 |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.37 | 16.74 | 16.95 | 12.47 | 12.58 | 5.00 | 5.43 | 3.92 |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 74.04 | 20.29 | 16.12 | 13.41 | 13.65 | 5.00 | 9.92 | 4.88 |
| WHALE_MOMENTUM | filtered | 251 | 43.44 | 20.76 | 13.34 | 7.57 | 13.20 | 6.55 | 6.42 | 0.00 |
| WHALE_MOMENTUM | kept | 12 | 64.15 | 20.33 | 18.00 | 6.25 | 13.92 | 7.83 | 7.82 | 0.00 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | filtered | 40 | 58.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4.95 | **4.95** |
| BREAKDOWN_SHORT | kept | 1 | 80.80 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.80** |
| DIVERGENCE_CONTINUATION | filtered | 92 | 54.45 | 0.00 | 0.00 | 2.50 | 0.00 | 0.50 | 0.00 | 0.00 | 0.00 | **3.00** |
| DIVERGENCE_CONTINUATION | kept | 57 | 70.75 | 0.00 | 0.00 | 0.17 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.17** |
| FAILED_AUCTION_RECLAIM | filtered | 315 | 46.45 | 0.00 | 0.00 | 0.61 | 0.00 | 1.07 | 0.00 | 0.00 | 0.00 | **1.68** |
| FAILED_AUCTION_RECLAIM | kept | 46 | 71.02 | 0.00 | 0.00 | 0.17 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.17** |
| FUNDING_EXTREME_SIGNAL | filtered | 124 | 46.93 | 0.00 | 0.00 | 1.26 | 0.00 | 0.41 | 0.00 | 0.00 | 0.00 | **1.67** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 69.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 65 | 50.46 | 0.00 | 0.00 | 0.74 | 0.00 | 2.33 | 0.00 | 0.00 | 0.00 | **3.07** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 65 | 69.77 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 89 | 50.01 | 0.00 | 0.00 | 0.00 | 0.00 | 9.25 | 0.00 | 0.00 | 0.00 | **9.25** |
| MEAN_REVERT | kept | 17 | 66.97 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 307 | 55.64 | 0.00 | 0.00 | 0.00 | 0.00 | 1.27 | 0.03 | 0.00 | 0.35 | **1.65** |
| MOVER_AVWAP_SCALP | kept | 287 | 77.37 | 0.05 | 0.00 | 2.34 | 0.00 | 0.00 | 0.02 | 0.00 | 0.01 | **2.42** |
| MOVER_TREND_PULLBACK | filtered | 2036 | 56.94 | 0.03 | 0.00 | 0.91 | 0.00 | 0.57 | 0.01 | 0.00 | 0.02 | **1.54** |
| MOVER_TREND_PULLBACK | kept | 2731 | 74.02 | 0.01 | 0.00 | 0.82 | 0.00 | 0.12 | 0.00 | 0.00 | 0.00 | **0.95** |
| QUIET_COMPRESSION_BREAK | filtered | 144 | 54.85 | 0.00 | 0.00 | 0.00 | 0.00 | 0.69 | 0.00 | 0.00 | 1.73 | **2.42** |
| QUIET_COMPRESSION_BREAK | kept | 96 | 70.54 | 0.00 | 0.00 | 0.08 | 0.00 | 0.13 | 0.00 | 0.00 | 0.00 | **0.21** |
| SR_FLIP_RETEST | filtered | 8 | 58.30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 42 | 68.79 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 | **0.14** |
| TREND_PULLBACK_EMA | filtered | 87 | 54.74 | 0.00 | 0.00 | 2.30 | 0.00 | 0.39 | 0.00 | 0.00 | 0.00 | **2.69** |
| TREND_PULLBACK_EMA | kept | 50 | 74.20 | 0.00 | 0.00 | 1.22 | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 | **1.89** |
| VOLUME_SURGE_BREAKOUT | filtered | 19 | 50.37 | 0.00 | 0.00 | 1.68 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **1.68** |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 74.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| WHALE_MOMENTUM | filtered | 251 | 43.44 | 0.00 | 0.00 | 0.00 | 0.00 | 3.24 | 0.00 | 0.00 | 0.00 | **3.24** |
| WHALE_MOMENTUM | kept | 12 | 64.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **226766 held of 1234442 seen** across 21 strategies; 5122 cells past the sample floor; **2874 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 51622 | 641/50981/0 | 45% | -0.12 | OFF_HOURS/VOLATILE_EXPANSION/CASCADE/BTC_FALLING/MIDCAP (+1.20R) | NY/QUIET/EXPANDED/BTC_FALLING/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 28850 | 237/28613/0 | 44% | -0.18 | OFF_HOURS/MARKUP/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.23R) | NY/MARKDOWN/NORMAL/BTC_RISING (-1.34R) |
| DIVERGENCE_CONTINUATION | 18934 | 319/18615/0 | 46% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING/MIDCAP (+1.51R) | LONDON/MARKUP/EXPANDED/BTC_FALLING/ALTCOIN (-1.19R) |
| FAILED_AUCTION_RECLAIM | 17721 | 392/17329/0 | 39% | -0.25 | OVERLAP/MARKDOWN/NORMAL/BTC_NEUTRAL (+1.67R) | NY/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (-1.21R) |
| TREND_PULLBACK_EMA | 16627 | 97/16530/0 | 41% | -0.26 | NY/MARKUP/NORMAL/BTC_NEUTRAL/MAJOR (+2.01R) | NY/ACCUMULATION/EXPANDED/BTC_FALLING/MAJOR (-1.35R) |
| LIQUIDITY_SWEEP_REVERSAL | 15720 | 222/15498/0 | 42% | -0.32 | NY/MARKUP/COMPRESSED/BTC_FALLING (+1.91R) | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING (-1.81R) |
| QUIET_COMPRESSION_BREAK | 10586 | 635/9951/0 | 48% | -0.08 | NY/RANGE/NORMAL/BTC_FALLING/ALTCOIN (+1.19R) | ASIA/RANGE/NORMAL/BTC_RISING/MAJOR (-1.09R) |
| SHADOW_MEAN_REVERT | 8952 | 0/0/8952 | 41% | -0.13 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.95R) | OVERLAP/QUIET/EXPANDED/BTC_RISING (-0.89R) |
| SR_FLIP_RETEST | 8813 | 41/8772/0 | 48% | -0.26 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.59R) | OFF_HOURS/MARKUP/COMPRESSED/BTC_NEUTRAL (-1.30R) |
| SHADOW_RANGE_FADE | 8631 | 0/0/8631 | 35% | -0.15 | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (+0.48R) | OVERLAP/QUIET/NORMAL/BTC_FALLING (-1.28R) |
| SHADOW_FUNDING_FADE | 8470 | 0/0/8470 | 36% | -0.38 | LONDON/RANGE/NORMAL/BTC_FALLING (+0.11R) | OFF_HOURS/RANGE/NORMAL/BTC_RISING (-0.95R) |
| MEAN_REVERT | 6742 | 95/6647/0 | 39% | -0.28 | OVERLAP/ACCUMULATION/EXPANDED/BTC_NEUTRAL/MIDCAP (+1.60R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.35R) |
| FUNDING_EXTREME_SIGNAL | 5923 | 12/5911/0 | 33% | -0.41 | ASIA/VOLATILE_EXPANSION/NORMAL/BTC_NEUTRAL/MIDCAP (+1.12R) | LONDON/MARKDOWN/COMPRESSED/BTC_RISING/MIDCAP (-1.42R) |
| VOLUME_SURGE_BREAKOUT | 5361 | 0/5361/0 | 35% | -0.21 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+2.46R) | OVERLAP/MARKUP/NORMAL/BTC_FALLING/ALTCOIN (-1.19R) |
| WHALE_MOMENTUM | 5215 | 8/5207/0 | 49% | -0.24 | NY/RANGE/EXPANDED/BTC_FALLING (+0.94R) | NY/MARKDOWN/EXPANDED/BTC_FALLING (-1.23R) |
| RANGE_FADE | 3892 | 6/3886/0 | 48% | +0.13 | OFF_HOURS/QUIET/NORMAL/BTC_FALLING (+3.08R) | LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-1.69R) |
| SHADOW_CASCADE_REVERSAL | 2165 | 0/0/2165 | 50% | -0.11 | OFF_HOURS/MARKDOWN/CASCADE/BTC_FALLING (+0.15R) | LONDON/RANGE/NORMAL/BTC_FALLING (-0.86R) |
| BREAKDOWN_SHORT | 1386 | 138/1248/0 | 35% | -0.28 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL/MIDCAP (+1.00R) | OFF_HOURS/MARKDOWN/COMPRESSED/BTC_NEUTRAL (-1.14R) |
| LIQUIDATION_REVERSAL | 618 | 0/618/0 | 32% | -0.34 | OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_NEUTRAL (+2.71R) | OVERLAP/MARKDOWN/CASCADE/BTC_FALLING (-1.38R) |
| MA_CROSS_TREND_SHIFT | 334 | 56/278/0 | 44% | -0.19 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 204 | 16/188/0 | 65% | +0.32 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.91R) | LONDON/MARKUP/NORMAL/BTC_NEUTRAL/ALTCOIN (-0.14R) |

- **Strongest cells**: `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING` +3.08R (n=37, STRONG); `RANGE_FADE @ OFF_HOURS/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.08R (n=37, STRONG); `RANGE_FADE @ ASIA/QUIET/NORMAL/BTC_FALLING/ALTCOIN` +3.00R (n=32, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING/MIDCAP` -1.81R (n=19, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ OFF_HOURS/DISTRIBUTION/EXPANDED/BTC_FALLING` -1.81R (n=19, NEGATIVE); `RANGE_FADE @ LONDON/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN` -1.69R (n=50, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 647 | 30% / -0.50R | 647 | 52% / -0.08R | +0.42 | **ATR** |
| LIQUIDATION_REVERSAL | 44 | 23% / -0.68R | 44 | 43% / -0.38R | +0.29 | **ATR** |
| TREND_PULLBACK_EMA | 1838 | 39% / -0.35R | 1838 | 51% / -0.08R | +0.27 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 2691 | 46% / -0.31R | 2691 | 59% / -0.09R | +0.22 | **ATR** |
| POST_DISPLACEMENT_CONTINUATION | 36 | 72% / +0.24R | 36 | 72% / +0.07R | -0.16 | **FIXED** |
| VOLUME_SURGE_BREAKOUT | 327 | 36% / -0.17R | 327 | 47% / -0.03R | +0.14 | **ATR** |
| SR_FLIP_RETEST | 1070 | 48% / -0.25R | 1070 | 53% / -0.12R | +0.13 | **ATR** |
| MA_CROSS_TREND_SHIFT | 108 | 47% / -0.12R | 108 | 53% / +0.00R | +0.12 | **ATR** |
| WHALE_MOMENTUM | 649 | 48% / -0.26R | 649 | 51% / -0.15R | +0.11 | **ATR** |
| BREAKDOWN_SHORT | 122 | 42% / -0.13R | 122 | 47% / -0.02R | +0.11 | **ATR** |
| MOVER_AVWAP_SCALP | 3505 | 47% / -0.13R | 3505 | 53% / -0.03R | +0.10 | **ATR** |
| MOVER_TREND_PULLBACK | 10112 | 50% / -0.09R | 10112 | 56% / -0.01R | +0.09 | **ATR** |
| FAILED_AUCTION_RECLAIM | 2171 | 42% / -0.19R | 2171 | 44% / -0.12R | +0.07 | **ATR** |
| DIVERGENCE_CONTINUATION | 2716 | 48% / -0.12R | 2716 | 53% / -0.05R | +0.06 | **ATR** |
| RANGE_FADE | 231 | 43% / -0.00R | 231 | 49% / +0.05R | +0.05 | **ATR** |
| QUIET_COMPRESSION_BREAK | 1953 | 49% / -0.06R | 1953 | 50% / -0.06R | +0.00 | **ATR** |
| MEAN_REVERT | 642 | 46% / -0.17R | 642 | 45% / -0.18R | -0.00 | **FIXED** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 13143 | 28% | -0.20R | 314 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 3505 | 51% | -0.02R | 255 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 207 | 47% | -0.04R | 88 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| TREND_PULLBACK_EMA | 17 | 6% / -1.07R | 2337 | 34% / -0.15R | +0.92 | **SAR** |
| LIQUIDITY_SWEEP_REVERSAL | 58 | 7% / -1.01R | 3110 | 40% / -0.11R | +0.90 | **SAR** |
| MOVER_AVWAP_SCALP | 33 | 9% / -0.84R | 4186 | 37% / -0.13R | +0.71 | **SAR** |
| MOVER_TREND_PULLBACK | 223 | 24% / -0.53R | 12231 | 38% / -0.02R | +0.51 | **SAR** |
| DIVERGENCE_CONTINUATION | 15 | 40% / -0.28R | 3101 | 36% / -0.10R | +0.18 | **SAR** |
| WHALE_MOMENTUM | 0 | 0% / +0.00R | 228 | 33% / -0.33R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 7 | 43% / +0.08R | 1886 | 38% / -0.10R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 12 | 25% / -0.40R | 1849 | 32% / -0.27R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 4 | 0% / -1.13R | 493 | 34% / -0.13R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 11 | 9% / -0.95R | 790 | 32% / -0.35R | — | **MEASURING** |
| MEAN_REVERT | 10 | 20% / -0.57R | 522 | 47% / -0.10R | — | **MEASURING** |
| BREAKDOWN_SHORT | 0 | 0% / +0.00R | 195 | 44% / +0.09R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 170 | 44% / +0.00R | — | **MEASURING** |
| SR_FLIP_RETEST | 5 | 0% / -1.25R | 907 | 36% / -0.26R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.29R | 162 | 33% / +0.19R | — | **MEASURING** |
| LIQUIDATION_REVERSAL | 0 | 0% / +0.00R | 59 | 36% / -0.62R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 59 | 51% / +0.27R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 64 · alerting: **4** · boot grace active: False
- **ALERT** `analyst_plan_cadence` — hourly plan missed: last plan 42.9h ago (streak 149/2) (sustained 149 cycles)
- **ALERT** `edge_reconciliation` — BREAKDOWN_SHORT realized−counterfactual=+0.72R (bound 0.3) (streak 149/6) (sustained 149 cycles)
- **ALERT** `range_fade_emission` — 858 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.13R over n=3886, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 21/6) (sustained 21 cycles)
- **ALERT** `tuned_variants` — 229 non-stamps — atr_arm_uncomputable=229 (seen=3963 stamped=404 skipped=3330) (streak 105/6) (sustained 105 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| aggtrade_feed | ok | 40 fed / 0 quiet / 0 never delivered of 40 subscribed; 29295128 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | violating | 1 AI governor paired arms could not be advanced this cycle (0 no candles, 1 bars behind; 23 current): 1000CHEEMSUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 5/12) | 5 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| analyst_plan_cadence | violating | hourly plan missed: last plan 42.9h ago (streak 149/2) | 149 |
| atr_trail_live_arms | violating | 1 live ATR-trail arms could not be advanced this cycle (0 no candles, 1 bars behind; 46 current): 1000CHEEMSUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 5/12) | 5 |
| auto_dispatch | ok | 45 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=45. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 123/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48034.10 | 0 |
| candle_coverage | ok | 77/77 symbols with ≥20 15m candles, 77/77 updated within 45m [fresh=77; 74 Tier-1 futures + 3 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 397 dup bars, 0 undedupable; ws 0 out-of-order, 155 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 40 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +20 / upstream +31 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1247/1266 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 5 promoted today, nothing refused | 0 |
| dark_resolution | violating | 2 of 108 open dark rows are not being advanced (worst: CKBUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 16/120) | 16 |
| dark_sar_arms | ok | no open arms; covering 1247/1266 signals (98%) | 0 |
| depth_feed | ok | 40/40 books fresh (stale 0, never 0, thin 0); 6171338 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 74 rows | 0 |
| edge_reconciliation | violating | BREAKDOWN_SHORT realized−counterfactual=+0.72R (bound 0.3) (streak 149/6) | 149 |
| emission_controller | ok | last cycle 1521s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=1222, MOVER_AVWAP_SCALP=313, MOVER_TREND_PULLBACK=3573, RANGE_FADE=725, TREND_PULLBACK_EMA=167), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 3668 evaluated, 1298 suppressed, 2345 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,312 reads/day of 50,000 [engine 1,312, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 4800 sealed bars over 40 symbols; 1249 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +9 / upstream +455 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 46120 frozen value(s) avoided; 402962 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.29R over n=6647 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +119 / upstream +455 | 0 |
| mover_admission_metadata | ok | 965 symbols known, 256 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 3 held, 3 with scan counts, 3 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 8 locked / 8 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2590 rows held, 4335913 evicted (sampled: execution:trigger_not_confirmed 338/1508190, execution:overextended 337/1316817, setup_compat:regime_STRONG_TREND 338/773270) | 0 |
| price_action_lane | ok | 346833 evaluated, 477 emitted; layer1 477 stamped / 0 blind; cooldown=54613, delta_opposed=33064, no_footprint=124956, no_opposing_target=447, no_sweep=102565, rr_below_floor=30711 | 0 |
| promoted_pair_integrity | ok | 3/3 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 858 detections since last emission (emitted_total=0) — and the POST-SCORING blocked candidates measure +0.13R over n=3886, so that gating is COSTING us. Check gate rejections — but confirm the output is actually being stopped post-scoring before loosening anything: pre-scoring rejects are a different, disjoint population measured in the dark lane. (streak 21/6) | 21 |
| range_fade_path | ok | output +64 / upstream +455 | 0 |
| sar_alignment_crosscheck | ok | 369/9701 disagreed (3.8%) | 0 |
| sar_exit_shadow | ok | output +2 / upstream +455 | 0 |
| sar_hold_arm | ok | 1812 held arms settled, 189 unscored, 44 still walking (32 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 11/74 unfetchable (15%); top cause: located bar does not contain the stamp; symbols: ARBUSDT, BTWUSDT, PONSUSDT, PORTALUSDT, WOOUSDT | 0 |
| sar_live_arms | violating | 1 live SAR arms could not be advanced this cycle (0 no candles, 1 bars behind; 44 current): 1000CHEEMSUSDT. Their stops are frozen, so the mechanism is not being measured on those trades. (streak 5/12) | 5 |
| sar_refresh_budget | ok | 2 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 474 records await one (63 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 2/12) | 2 |
| scan_cycle | ok | last 41.23s, worst 166.54s over 4408 lifetime cycles; lifetime 130 over 60s, 7 over 120s (plus 1/0 during boot warm-up, not counted); recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 1.79s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 140587 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 13m ago | 0 |
| snapshot_writer | ok | last cycle 44s ago (10.61s to run, worst 144.73s), 738 overrun(s) of 3165 cycles, TTL 900s; slowest router_delivery=10.6s, desk=10.22s, dark_promotion=7.18s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +62 / upstream +455 | 0 |
| structural_snap | ok | 6000/6000 measured, 47 blind, 0 levels moved (refusals: redetect_cooldown=619) | 0 |
| structural_veto_lane | ok | 964 stamped; 0 with no readable level book, 70 with clear air ahead, 704 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +455 / upstream +31 | 0 |
| tuned_variants | violating | 229 non-stamps — atr_arm_uncomputable=229 (seen=3963 stamped=404 skipped=3330) (streak 105/6) | 105 |
| unlock_shorts | ok | 16 open, 45 scheduled, calendar 16.3h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1975595`
- `Path funnel` emissions: `52`
- `Regime distribution` emissions: `52`
- `QUIET_SCALP_BLOCK` events: `347`
- `confidence_gate` events: `6999`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **24**
- Total REST-fallback activations: **3**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 6 | 5349 | 7705 | 18627 | 0 |
| futures_aggtrade | 7 | 13160 | 39621 | 46422 | 0 |
| futures_depth | 5 | 10663 | 23421 | 43935 | 0 |
| futures_liq | 2 | 4430 | 4430 | 6517 | 0 |
| futures_mover | 4 | 3539 | 6453 | 23384 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 3 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=294789] state[populated=294789] buckets[many=294789] sources[none] quality[none]
- funding_rate: presence[absent=26935, present=267854] state[empty=26935, populated=267854] buckets[few=267854, none=26935] sources[none] quality[none]
- liquidation_clusters: presence[absent=174037, present=120752] state[empty=174037, populated=120752] buckets[few=95511, none=174037, some=25241] sources[none] quality[none]
- oi_snapshot: presence[absent=26330, present=268459] state[empty=26330, populated=268459] buckets[few=141, many=267259, none=26330, some=1059] sources[none] quality[none]
- order_book: presence[absent=100363, present=194426] state[populated=194426, unavailable=100363] buckets[few=194426, none=100363] sources[book_ticker=194426, unavailable=100363] quality[none=100363, top_of_book_only=194426]
- orderblocks: presence[absent=294789] state[empty=294789] buckets[none=294789] sources[measured_dark=294789] quality[none]
- recent_ticks: presence[present=294789] state[populated=294789] buckets[many=294789] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `3.7454190254211426` sec
- Median create→first breach: `3625.1732199192047` sec
- Median create→terminal: `3625.1732609272003` sec
- Median first breach→terminal: `8.320808410644531e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 1, "pct": 1.8}, "under_180s": {"count": 1, "pct": 1.8}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 1, "pct": 1.8}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 1.397969725713386 | 1.6067892503536056 | 0.8700392571121168 | 0 | 1 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.7966149193548436 | 0.9612352996815581 | 0.8287408084355095 | 0 | 1 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 1.3944099493661604 | 1.4769214510290896 | 0.9058703423262265 | 0 | 5 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 1.1270633183435883 | 2.0955708676470537 | 0.631876686592012 | 0 | 2 |
| MOVER_AVWAP_SCALP | 4 | 4 | 1.708450831190203 | 1.7704770947046788 | 0.8801868208778207 | 1 | 3 |
| MOVER_TREND_PULLBACK | 37 | 37 | 3.5435458379116285 | 3.0 | 1.2374507178910161 | 28 | 7 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 0.8399743134581503 | 0.9452901602427329 | 0.8980648311658845 | 0 | 6 |
| WHALE_MOMENTUM | 1 | 1 | 0.16904807819308576 | 1.4276216316762567 | 0.11841238213419071 | 0 | 1 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 2.655916528337669 | 2.096954786182906 | 0 | 0 | 0 | 1 | 0 | 0 |
| DIVERGENCE_CONTINUATION | 1 | 1.5859690309360142 | 1.1949223790322654 | 0 | 0 | 0 | 1 | 0 | 0 |
| FAILED_AUCTION_RECLAIM | 5 | 1.6800088701629832 | 2.0916158480245257 | 3 | 0 | 0 | 1 | 0 | 1 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2.9848994241395457 | 2.804576627636367 | 1 | 0 | 0 | 1 | 0 | 0 |
| MOVER_AVWAP_SCALP | 4 | 1.7959181636226682 | 2.386296956595757 | 4 | 1 | 1 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 37 | 5.48734679831644 | 4.018949999999998 | 13 | 5 | 1 | 24 | 1 | 0 |
| QUIET_COMPRESSION_BREAK | 6 | 2.195535373290177 | 1.510702651319837 | 0 | 0 | 0 | 5 | 1 | 1 |
| WHALE_MOMENTUM | 1 | 0.2535721172896558 | 2.1847655716410945 | 1 | 1 | 1 | 0 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -1.398 | 3273.0219671726227 | 3273.021994113922 |
| DIVERGENCE_CONTINUATION | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.7966 | 5302.307101011276 | 5302.307161092758 |
| FAILED_AUCTION_RECLAIM | 5 | 5 | 20.0 | 60.0 | 20.0 | 0.0 | -0.5232 | 4170.865931034088 | 4170.865997076035 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.0061 | 10878.465454101562 | 10878.465548038483 |
| MOVER_AVWAP_SCALP | 4 | 4 | 0.0 | 25.0 | 0.0 | 0.0 | -0.3528 | 20114.818856477737 | 20114.818913936615 |
| MOVER_TREND_PULLBACK | 37 | 37 | 32.4 | 43.2 | 32.4 | 0.0 | 0.2291 | 2919.3768830299377 | 2919.3769052028656 |
| QUIET_COMPRESSION_BREAK | 6 | 6 | 16.7 | 50.0 | 16.7 | 0.0 | -0.2102 | 22310.83615398407 | 22310.83624958992 |
| WHALE_MOMENTUM | 1 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 5989.797137975693 | 5989.797183036804 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 671 | 6 | 332 | 0.0 | 0.0 | None | None | 339 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1180 | 25 | 953 | 0.0 | 0.0 | None | None | 227 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `27`
- Gating Δ: `9927`
- No-generation Δ: `372829`
- Fast failures Δ: `1`
- Quality changes: `{"FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 1.1596, "current_avg_pnl": -0.5232, "current_win_rate": 20.0, "previous_avg_pnl": -1.6828, "previous_win_rate": 0.0, "win_rate_delta": 20.0}, "LIQUIDITY_SWEEP_REVERSAL": {"avg_pnl_delta": -0.9287, "current_avg_pnl": -2.0061, "current_win_rate": 0.0, "previous_avg_pnl": -1.0774, "previous_win_rate": 33.3, "win_rate_delta": -33.3}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 0.145, "current_avg_pnl": -0.3528, "current_win_rate": 0.0, "previous_avg_pnl": -0.4978, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.374, "current_avg_pnl": 0.2291, "current_win_rate": 32.4, "previous_avg_pnl": 0.6031, "previous_win_rate": 32.4, "win_rate_delta": 0.0}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.5556, "current_avg_pnl": -0.2102, "current_win_rate": 16.7, "previous_avg_pnl": 0.3454, "previous_win_rate": 30.0, "win_rate_delta": -13.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 6, "geometry_changed_delta": 0, "geometry_preserved_delta": 269, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 7, "geometry_changed_delta": 0, "geometry_preserved_delta": 114, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
