# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: MOVER_AVWAP_SCALP
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `7` sec (warning=False)
- Latest performance record age: `2473` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| DIVERGENCE_CONTINUATION | 0 | 0 | 5492 | 5492 | 4825 | 14 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 45045 | 45063 | 0 | 0 | 0 | 0 | non-generating (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 49113 | 49113 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 48793 | 47258 | 1842 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 49141 | 48649 | 560 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 48720 | 48647 | 105 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 40444 | 40455 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 49215 | 49246 | 3 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 49252 | 47527 | 2326 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 48193 | 52988 | 716 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 45067 | 42225 | 5935 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 48383 | 48383 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 49113 | 49133 | 2 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 48760 | 48737 | 55 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 49859 | 48899 | 1403 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 48385 | 48574 | 141 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 40062 | 38471 | 1874 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 40355 | 40065 | 368 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 45005 | 45014 | 27 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 40458 | 40485 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1536 | 1536 | 1299 | 10 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 357 | 357 | 34 | 0 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 27 | 27 | 27 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 7887 | 7887 | 7812 | 8 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 5 | 5 | 4 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4827 | 4827 | 4531 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1625 | 1625 | 470 | 37 | active-healthy (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 15024 | 15024 | 8957 | 152 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 18 | 18 | 16 | 2 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 205 | 205 | 80 | 26 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3226 | 3226 | 3226 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 338 | 338 | 238 | 0 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1448 | 1448 | 1151 | 20 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 51 | 51 | 0 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=45063): breakout_not_found=24714, basic_filters_failed=11572, move_not_fresh=6596, breakout_stale=1798, retest_proximity_failed=325, volume_spike_missing=55, missing_fvg_or_orderblock=2, move_exhausted=1
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=49114): cls_disabled_merged_into_lsr=49114
- **EVAL::DIVERGENCE_CONTINUATION** (total=47259): cvd_divergence_failed=21825, h1_trend_not_aligned=11078, basic_filters_failed=10772, ema_alignment_reject=3036, retest_proximity_failed=367, missing_fvg_or_orderblock=181
- **EVAL::FAILED_AUCTION_RECLAIM** (total=48650): auction_not_detected=32379, basic_filters_failed=10631, reclaim_hold_failed=2974, tail_too_small=1563, regime_blocked=1068, rsi_reject=35
- **EVAL::FUNDING_EXTREME** (total=48648): funding_not_extreme=35982, basic_filters_failed=10734, ema_alignment_reject=1224, rsi_reject=347, momentum_reject=133, cvd_divergence_failed=129, missing_fvg_or_orderblock=58, missing_funding_rate=41
- **EVAL::LIQUIDATION_REVERSAL** (total=40455): cascade_threshold_not_met=29760, basic_filters_failed=10534, rsi_reject=92, cvd_divergence_failed=68, missing_fvg_or_orderblock=1
- **EVAL::MA_CROSS_TREND_SHIFT** (total=49247): no_ma_cross=37846, basic_filters_failed=10787, ma_cross_cooldown=326, ma_cross_htf_misaligned=288
- **EVAL::MEAN_REVERT** (total=47528): no_extension=41007, basic_filters_failed=6521
- **EVAL::MOVER_AVWAP_SCALP** (total=52989): no_avwap_tag=19628, no_mover_leg=14441, basic_filters_failed=11765, avwap_slope_against=4990, avwap_reclaim_no_volume=1099, no_avwap_reclaim=1066
- **EVAL::MOVER_TREND_PULLBACK** (total=42225): mover_run_too_small=23268, basic_filters_failed=11679, no_reclaim=6676, no_pullback_tag=602
- **EVAL::OPENING_RANGE_BREAKOUT** (total=48384): feature_disabled=48384
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=49134): regime_blocked=27328, breakout_not_found=15243, basic_filters_failed=4019, adx_reject=2483, ema_alignment_reject=61
- **EVAL::QUIET_COMPRESSION_BREAK** (total=48738): regime_blocked=22726, compression_not_detected=17060, basic_filters_failed=6600, breakout_not_detected=2120, volume_confirmation_failed=221, missing_fvg_or_orderblock=10, rsi_reject=1
- **EVAL::RANGE_FADE** (total=48900): no_range_edge=42370, basic_filters_failed=6530
- **EVAL::SR_FLIP_RETEST** (total=48575): flip_close_not_confirmed=32125, basic_filters_failed=10602, long_break_volume_thin=1455, h1_break_not_confirmed=1388, retest_out_of_zone=1366, regime_blocked=1049, reclaim_hold_failed=378, long_acceptance_not_held=146, ema_alignment_reject=26, wick_quality_failed=23, whipsaw_flip=17
- **EVAL::STANDARD** (total=38471): momentum_reject=13902, adx_reject=9957, basic_filters_failed=4704, sweeps_not_detected=4665, macd_reject=2579, ema_alignment_reject=2273, htf_poi_unanchored=339, rsi_reject=29, invalid_sl_geometry=23
- **EVAL::TREND_PULLBACK** (total=40065): h1_trend_not_aligned=11934, h1_pullback_not_confirmed=6454, ema_alignment_reject=6351, basic_filters_failed=5827, no_ema_reclaim_close=2882, ema_not_tested_prev=2602, body_conviction_fail=1580, rsi_reject=1197, prev_already_above_emas=486, no_prev_high_break=391, prev_already_below_emas=117, no_prev_low_break=80, momentum_flat=65, ema21_not_tagged=65, momentum_reject=24, missing_fvg_or_orderblock=10
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=45014): breakout_not_found=26445, basic_filters_failed=11569, move_not_fresh=4939, breakout_stale=1386, retest_proximity_failed=533, volume_spike_missing=141, missing_fvg_or_orderblock=1
- **EVAL::WHALE_MOMENTUM** (total=40485): momentum_reject=28087, recent_ticks_insufficient=9745, basic_filters_failed=2653

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=327): setup_compat:regime_VOLATILE_UNSUITABLE=318, setup_compat:regime_BREAKOUT_EXPANSION=9
- **FAILED_AUCTION_RECLAIM** (total=568): setup_compat:regime_STRONG_TREND=359, execution:overextended=193, setup_compat:regime_VOLATILE_UNSUITABLE=16
- **FUNDING_EXTREME_SIGNAL** (total=299): execution:trigger_not_confirmed=299
- **LIQUIDATION_REVERSAL** (total=27): execution:trigger_not_confirmed=27
- **LIQUIDITY_SWEEP_REVERSAL** (total=2015): execution:overextended=745, execution:trigger_not_confirmed=720, setup_compat:regime_STRONG_TREND=550
- **MA_CROSS_TREND_SHIFT** (total=4): setup_compat:regime_CLEAN_RANGE=2, execution:trigger_not_confirmed=2
- **MEAN_REVERT** (total=3558): setup_compat:regime_WEAK_TREND=1784, setup_compat:regime_STRONG_TREND=1661, execution:overextended=99, entry_quality=14
- **MOVER_AVWAP_SCALP** (total=1126): execution:overextended=685, execution:trigger_not_confirmed=232, entry_quality=209
- **MOVER_TREND_PULLBACK** (total=6349): execution:trigger_not_confirmed=3486, execution:overextended=1835, entry_quality=1028
- **RANGE_FADE** (total=2816): setup_compat:regime_STRONG_TREND=1293, setup_compat:regime_WEAK_TREND=1221, setup_compat:regime_VOLATILE_UNSUITABLE=302
- **TREND_PULLBACK_EMA** (total=1156): setup_compat:regime_CLEAN_RANGE=772, setup_compat:regime_DIRTY_RANGE=221, setup_compat:regime_VOLATILE_UNSUITABLE=85, entry_quality=78
- **VOLUME_SURGE_BREAKOUT** (total=1): execution:overextended=1

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 86018 | 35.1% |
| TRENDING_UP | 54298 | 22.1% |
| TRENDING_DOWN | 49528 | 20.2% |
| QUIET | 47163 | 19.2% |
| VOLATILE | 8218 | 3.4% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **59**
- Average confidence gap to threshold: **11.76** (samples=59) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: BMTUSDT=10, ETHUSDT=5, ONDOUSDT=5, 1000PEPEUSDT=5, HYPEUSDT=4, APTUSDT=4, ASTERUSDT=4, DOTUSDT=3, JOEUSDT=3, NEARUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 56 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 172 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 78 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 20 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 17 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 1 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 1 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 18 |
| MEAN_REVERT | filtered | min_confidence | 7 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 3 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 18 |
| MOVER_AVWAP_SCALP | filtered | quiet_scalp_min_confidence | 3 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 730 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 338 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 13 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 1959 |
| POST_DISPLACEMENT_CONTINUATION | kept | min_confidence_pass | 2 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 27 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 5 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 72 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 13 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 8 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 86 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 7 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 17 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | filtered | 56 | 56.22 | 64.79 | 8.57 | 19.01 | 19.06 | 16.92 | 2.07 | 15.46 |
| DIVERGENCE_CONTINUATION | kept | 172 | 72.95 | 65.00 | -7.95 | 21.07 | 19.88 | 17.97 | 2.14 | 0.25 |
| FAILED_AUCTION_RECLAIM | filtered | 78 | 56.52 | 65.00 | 8.48 | 20.21 | 17.53 | 20.00 | 2.57 | 8.39 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.36 | 65.00 | -4.36 | 20.43 | 19.69 | 20.00 | 4.33 | 4.48 |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.71 | 63.44 | 18.73 | 20.37 | 13.87 | 17.53 | 3.67 | 9.07 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 61.80 | 65.00 | 3.20 | 21.20 | 13.50 | 17.00 | 5.00 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 70.31 | 65.00 | -5.31 | 20.64 | 19.25 | 18.02 | 1.94 | 0.98 |
| MEAN_REVERT | filtered | 9 | 59.26 | 65.00 | 5.74 | 19.79 | 15.11 | 15.70 | 0.00 | 10.01 |
| MEAN_REVERT | kept | 3 | 68.43 | 65.00 | -3.43 | 18.43 | 18.53 | 14.67 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 21 | 48.82 | 65.00 | 16.18 | 20.23 | 14.50 | 15.80 | 3.48 | 18.63 |
| MOVER_AVWAP_SCALP | kept | 730 | 83.98 | 65.00 | -18.98 | 20.74 | 15.69 | 15.80 | 4.43 | 0.26 |
| MOVER_TREND_PULLBACK | filtered | 351 | 57.06 | 64.36 | 7.30 | 19.43 | 19.29 | 15.80 | 3.63 | 9.17 |
| MOVER_TREND_PULLBACK | kept | 1959 | 76.89 | 65.00 | -11.89 | 20.40 | 18.59 | 15.80 | 4.43 | 1.55 |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 81.25 | 65.00 | -16.25 | 20.55 | 19.85 | 17.15 | 4.50 | -1.50 |
| QUIET_COMPRESSION_BREAK | filtered | 32 | 54.28 | 65.00 | 10.72 | 21.43 | 19.67 | 20.00 | 0.00 | 15.36 |
| QUIET_COMPRESSION_BREAK | kept | 72 | 74.82 | 65.00 | -9.82 | 21.34 | 19.13 | 20.00 | 0.00 | -0.31 |
| TREND_PULLBACK_EMA | filtered | 21 | 59.97 | 65.00 | 5.03 | 21.22 | 19.81 | 17.54 | 4.64 | 12.62 |
| TREND_PULLBACK_EMA | kept | 86 | 77.12 | 65.00 | -12.12 | 21.13 | 19.95 | 17.67 | 5.31 | -0.23 |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 52.49 | 65.00 | 12.51 | 21.20 | 19.40 | 20.00 | 5.07 | 11.00 |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 77.23 | 65.00 | -12.23 | 19.61 | 17.28 | 20.00 | 4.26 | 2.06 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | filtered | 56 | 56.22 | 19.86 | 16.21 | 6.16 | 12.55 | 5.25 | 9.57 | 2.07 |
| DIVERGENCE_CONTINUATION | kept | 172 | 72.95 | 22.07 | 15.33 | 7.55 | 13.81 | 4.56 | 8.76 | 2.14 |
| FAILED_AUCTION_RECLAIM | filtered | 78 | 56.52 | 19.41 | 15.03 | 6.58 | 13.00 | 6.77 | 6.17 | 2.57 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.36 | 23.80 | 14.80 | 7.20 | 11.10 | 4.90 | 7.72 | 4.33 |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.71 | 22.33 | 10.78 | 3.67 | 13.50 | 8.03 | 4.31 | 3.67 |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 61.80 | 25.00 | 8.00 | 3.00 | 9.00 | 8.50 | 8.30 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 70.31 | 22.44 | 14.67 | 6.83 | 13.00 | 5.03 | 7.37 | 1.94 |
| MEAN_REVERT | filtered | 9 | 59.26 | 23.22 | 14.89 | 10.67 | 12.22 | 5.00 | 3.27 | 0.00 |
| MEAN_REVERT | kept | 3 | 68.43 | 23.67 | 14.00 | 6.00 | 13.00 | 5.00 | 6.77 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 21 | 48.82 | 21.19 | 18.48 | 12.71 | 13.48 | 5.00 | 4.55 | 3.48 |
| MOVER_AVWAP_SCALP | kept | 730 | 83.98 | 18.65 | 18.01 | 13.85 | 13.77 | 6.07 | 9.68 | 4.43 |
| MOVER_TREND_PULLBACK | filtered | 351 | 57.06 | 18.17 | 18.00 | 7.61 | 12.80 | 5.84 | 8.73 | 3.63 |
| MOVER_TREND_PULLBACK | kept | 1959 | 76.89 | 19.34 | 18.02 | 7.88 | 13.05 | 6.49 | 9.30 | 4.43 |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 81.25 | 17.00 | 18.00 | 12.00 | 15.50 | 6.75 | 7.50 | 4.50 |
| QUIET_COMPRESSION_BREAK | filtered | 32 | 54.28 | 17.75 | 17.38 | 12.19 | 14.28 | 6.09 | 5.20 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 72 | 74.82 | 18.44 | 16.50 | 11.12 | 14.04 | 6.44 | 9.15 | 0.00 |
| TREND_PULLBACK_EMA | filtered | 21 | 59.97 | 12.71 | 18.00 | 7.79 | 16.29 | 8.14 | 7.88 | 4.64 |
| TREND_PULLBACK_EMA | kept | 86 | 77.12 | 16.90 | 18.00 | 7.67 | 13.90 | 6.54 | 9.20 | 5.31 |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 52.49 | 22.71 | 14.00 | 12.00 | 11.00 | 5.00 | 8.70 | 5.07 |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 77.23 | 17.94 | 17.76 | 12.18 | 14.53 | 5.53 | 7.08 | 4.26 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | filtered | 56 | 56.22 | 0.00 | 0.00 | 0.86 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.86** |
| DIVERGENCE_CONTINUATION | kept | 172 | 72.95 | 0.00 | 0.00 | 0.53 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.53** |
| FAILED_AUCTION_RECLAIM | filtered | 78 | 56.52 | 0.00 | 0.00 | 4.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.00** |
| FAILED_AUCTION_RECLAIM | kept | 20 | 69.36 | 0.00 | 0.00 | 3.28 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **3.28** |
| FUNDING_EXTREME_SIGNAL | filtered | 18 | 44.71 | 0.00 | 0.00 | 4.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.62** |
| FUNDING_EXTREME_SIGNAL | kept | 1 | 61.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 18 | 70.31 | 0.00 | 0.00 | 0.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.98** |
| MEAN_REVERT | filtered | 9 | 59.26 | 0.00 | 0.00 | 0.00 | 0.00 | 4.80 | 0.00 | 0.00 | 0.00 | **4.80** |
| MEAN_REVERT | kept | 3 | 68.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 21 | 48.82 | 0.00 | 0.00 | 2.86 | 0.00 | 10.51 | 0.00 | 0.00 | 5.26 | **18.63** |
| MOVER_AVWAP_SCALP | kept | 730 | 83.98 | 0.00 | 0.00 | 0.02 | 0.00 | 0.11 | 0.01 | 0.00 | 0.00 | **0.14** |
| MOVER_TREND_PULLBACK | filtered | 351 | 57.06 | 0.09 | 0.00 | 4.59 | 0.00 | 0.19 | 0.05 | 0.00 | 0.00 | **4.92** |
| MOVER_TREND_PULLBACK | kept | 1959 | 76.89 | 0.00 | 0.00 | 0.15 | 0.00 | 0.01 | 0.01 | 0.00 | 0.00 | **0.17** |
| POST_DISPLACEMENT_CONTINUATION | kept | 2 | 81.25 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| QUIET_COMPRESSION_BREAK | filtered | 32 | 54.28 | 0.00 | 0.00 | 4.85 | 0.00 | 0.00 | 1.69 | 0.00 | 1.69 | **8.23** |
| QUIET_COMPRESSION_BREAK | kept | 72 | 74.82 | 0.00 | 0.00 | 0.20 | 0.00 | 0.24 | 0.00 | 0.00 | 0.08 | **0.52** |
| TREND_PULLBACK_EMA | filtered | 21 | 59.97 | 0.00 | 0.00 | 5.10 | 0.00 | 8.23 | 0.00 | 0.00 | 0.00 | **13.33** |
| TREND_PULLBACK_EMA | kept | 86 | 77.12 | 0.00 | 0.00 | 0.82 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.82** |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 52.49 | 0.00 | 0.00 | 8.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **8.00** |
| VOLUME_SURGE_BREAKOUT | kept | 17 | 77.23 | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 | 0.00 | 0.00 | 0.00 | **0.25** |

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
- Outcomes recorded: **30104 held of 45251 seen** across 19 strategies; 669 cells past the sample floor; **220 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 16367 | 152/16215/0 | 38% | -0.27 | OFF_HOURS/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (+1.12R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 3765 | 36/3729/0 | 43% | -0.15 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL (+1.23R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.31R) |
| DIVERGENCE_CONTINUATION | 1388 | 20/1368/0 | 55% | +0.08 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| TREND_PULLBACK_EMA | 1220 | 8/1212/0 | 52% | -0.13 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | NY/QUIET/EXPANDED/BTC_RISING (-1.27R) |
| QUIET_COMPRESSION_BREAK | 1060 | 72/988/0 | 53% | +0.02 | NY/QUIET/NORMAL/BTC_NEUTRAL/MIDCAP (+0.90R) | LONDON/QUIET/NORMAL/BTC_FALLING (-0.60R) |
| FAILED_AUCTION_RECLAIM | 993 | 46/947/0 | 32% | -0.35 | NY/QUIET/NORMAL/BTC_NEUTRAL/MIDCAP (+0.59R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| SHADOW_FUNDING_FADE | 976 | 0/0/976 | 28% | -0.52 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL (-0.15R) | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL (-1.02R) |
| SHADOW_MEAN_REVERT | 960 | 0/0/960 | 39% | -0.19 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.42R) | ASIA/MARKUP/NORMAL/BTC_RISING (-1.16R) |
| SHADOW_RANGE_FADE | 932 | 0/0/932 | 33% | -0.22 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.38R) | ASIA/MARKUP/NORMAL/BTC_RISING (-1.32R) |
| LIQUIDITY_SWEEP_REVERSAL | 748 | 18/730/0 | 54% | -0.10 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.51R) |
| SR_FLIP_RETEST | 495 | 2/493/0 | 57% | -0.15 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.23R) |
| VOLUME_SURGE_BREAKOUT | 390 | 0/390/0 | 28% | -0.53 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| FUNDING_EXTREME_SIGNAL | 336 | 0/336/0 | 19% | -0.78 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING/MIDCAP (-1.10R) | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING (-1.10R) |
| MEAN_REVERT | 324 | 8/316/0 | 35% | -0.37 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/MIDCAP (-1.11R) |
| SHADOW_CASCADE_REVERSAL | 64 | 0/0/64 | 62% | +0.03 | — | — |
| RANGE_FADE | 34 | 0/34/0 | 24% | +0.27 | — | — |
| BREAKDOWN_SHORT | 24 | 6/18/0 | 83% | +0.42 | — | — |
| MA_CROSS_TREND_SHIFT | 14 | 4/10/0 | 43% | -0.42 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 14 | 4/10/0 | 57% | +0.11 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.51R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.40R (n=16, NEGATIVE); `SHADOW_RANGE_FADE @ ASIA/MARKUP/NORMAL/BTC_RISING` -1.32R (n=16, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| FUNDING_EXTREME_SIGNAL | 33 | 39% / -0.50R | 33 | 58% / -0.12R | +0.39 | **ATR** |
| VOLUME_SURGE_BREAKOUT | 19 | 11% / -0.71R | 19 | 11% / -0.37R | +0.34 | **ATR** |
| TREND_PULLBACK_EMA | 82 | 40% / -0.41R | 82 | 51% / -0.09R | +0.32 | **ATR** |
| SR_FLIP_RETEST | 41 | 44% / -0.35R | 41 | 51% / -0.14R | +0.21 | **ATR** |
| FAILED_AUCTION_RECLAIM | 93 | 34% / -0.30R | 93 | 37% / -0.17R | +0.13 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 126 | 52% / -0.22R | 126 | 60% / -0.10R | +0.12 | **ATR** |
| MOVER_TREND_PULLBACK | 1294 | 46% / -0.17R | 1294 | 51% / -0.05R | +0.12 | **ATR** |
| MEAN_REVERT | 28 | 50% / -0.08R | 28 | 50% / -0.03R | +0.04 | **ATR** |
| DIVERGENCE_CONTINUATION | 116 | 54% / +0.03R | 116 | 61% / +0.06R | +0.03 | **ATR** |
| MOVER_AVWAP_SCALP | 163 | 58% / +0.09R | 163 | 61% / +0.07R | -0.03 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 191 | 53% / +0.01R | 191 | 53% / +0.00R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 6 | 50% / -0.14R | 6 | 50% / -0.06R | — | **MEASURING** |
| RANGE_FADE | 4 | 25% / +0.54R | 4 | 25% / +0.27R | — | **MEASURING** |
| BREAKDOWN_SHORT | 3 | 67% / -0.11R | 3 | 67% / -0.07R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 2144 | 27% | -0.23R | 231 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 163 | 62% | +0.09R | 71 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 13 | 8% | -0.40R | 13 | MEASURING |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 113 | 40% / -0.05R | +0.60 | **SAR** |
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 1452 | 31% / -0.31R | +0.49 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 193 | 41% / -0.18R | +0.29 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 90 | 37% / -0.10R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 105 | 60% / +0.07R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 44 | 18% / -1.21R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 68 | 32% / +0.13R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 23 | 30% / -0.49R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 7 | 43% / -0.11R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 5 | 40% / +0.01R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 157 | 44% / -0.00R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 26 | 35% / -0.21R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 26 | 42% / -0.22R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 5 | 60% / +0.07R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 1 | 100% / +0.49R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — MOVER_AVWAP_SCALP realized−counterfactual=+0.50R (bound 0.3) (streak 197/6) (sustained 197 cycles)
- **ALERT** `range_fade_emission` — 4524 detections since last emission (emitted_total=0) — and only 34 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 197/6) (sustained 197 cycles)
- **ALERT** `tuned_variants` — 65 non-stamps — atr_arm_uncomputable=65 (seen=3338 stamped=426 skipped=2847) (streak 197/6) (sustained 197 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 43 fed / 0 quiet / 0 never delivered of 43 subscribed; 35402697 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 27 arms current, none stalled; covering 2064/2064 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 56 arms current, none stalled; covering 1065/1065 signals (100%) | 0 |
| auto_dispatch | ok | 38 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=38. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 125/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 49704.00 | 0 |
| candle_coverage | ok | 80/80 symbols with ≥20 15m candles, 80/80 updated within 45m [fresh=80; 73 Tier-1 futures + 7 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1148 dup bars, 0 undedupable; ws 0 out-of-order, 269 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 37 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +8 / upstream +18 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1188/1207 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | violating | 8 of 104 open dark rows are not being advanced (worst: JOEUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 20/120) | 20 |
| dark_sar_arms | ok | no open arms; covering 1188/1207 signals (98%) | 0 |
| depth_feed | ok | 43/43 books fresh (stale 0, never 0, thin 0); 11930968 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 73 rows | 0 |
| edge_reconciliation | violating | MOVER_AVWAP_SCALP realized−counterfactual=+0.50R (bound 0.3) (streak 197/6) | 197 |
| emission_controller | ok | last cycle 1s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=844, MOVER_AVWAP_SCALP=344, MOVER_TREND_PULLBACK=4266, RANGE_FADE=228, TREND_PULLBACK_EMA=318), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 2 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won) | 0 |
| entry_quality_effective | violating | entry-quality gate is over its blast-radius cap (70/200 recent decisions rejected, cap 0.35) — suppression is held back and the rule reads as passing. Window spent by: session_quality=70. Held back in this window: session_quality=129, profile_reject=1. Live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned (streak 2/6) | 2 |
| firestore_read_budget | ok | 1,299 reads/day of 50,000 [engine 1,299, signing 0]; top site runtime_tunables.doc at 288/day (engine) | 0 |
| footprint_bars | ok | 5160 sealed bars over 43 symbols; 1667 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +3 / upstream +273 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 46169 frozen value(s) avoided; 90268 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 1.6h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.35R over n=316 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +23 / upstream +273 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 7 held, 7 with scan counts, 7 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 7 locked / 7 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2874 rows held, 4567691 evicted (sampled: execution:trigger_not_confirmed 400/1583821, execution:overextended 400/1379727, setup_compat:regime_STRONG_TREND 400/822871) | 0 |
| price_action_lane | ok | 340697 evaluated, 541 emitted; layer1 541 stamped / 0 blind; cooldown=53089, delta_opposed=29734, no_footprint=120079, no_opposing_target=116, no_sweep=109510, rr_below_floor=27628 | 0 |
| promoted_pair_integrity | ok | 7/7 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 4524 detections since last emission (emitted_total=0) — and only 34 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 197/6) | 197 |
| range_fade_path | violating | upstream +273 but output +0 (streak 4/72) | 4 |
| sar_alignment_crosscheck | ok | 390/10330 disagreed (3.8%) | 0 |
| sar_exit_shadow | violating | upstream +273 but output +0 (streak 1/6) | 1 |
| sar_hold_arm | ok | 1760 held arms settled, 240 unscored, 55 still walking (49 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 14/74 unfetchable (19%); top cause: gap or duplicate bar in the 15m window; symbols: CAPUSDT, DOGEUSDT, ESPORTSUSDT, WLDUSDT | 0 |
| sar_live_arms | ok | 55 arms current, none stalled; covering 1063/1063 signals (100%) | 0 |
| sar_refresh_budget | ok | 8 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 474 records await one (60 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 2/12) | 2 |
| scan_cycle | ok | last 20.64s, worst 187.93s over 4413 lifetime cycles; lifetime 108 over 60s, 19 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 2.46s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 114875 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 8m ago | 0 |
| snapshot_writer | ok | last cycle 3s ago (0.58s to run, worst 178.28s), 592 overrun(s) of 3919 cycles, TTL 900s; slowest alerts=3.53s, agents=2.61s, activity=1.7s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=0, gate reads=0, withheld=0) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +38 / upstream +273 | 0 |
| structural_snap | ok | 6000/6000 measured, 42 blind, 0 levels moved (refusals: redetect_cooldown=825) | 0 |
| structural_veto_lane | ok | 1224 stamped; 0 with no readable level book, 5 with clear air ahead, 1016 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +273 / upstream +18 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 65 non-stamps — atr_arm_uncomputable=65 (seen=3338 stamped=426 skipped=2847) (streak 197/6) | 197 |
| unlock_shorts | ok | 14 open, 44 scheduled, calendar 17.3h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `72094`
- `Path funnel` emissions: `32`
- `Regime distribution` emissions: `32`
- `QUIET_SCALP_BLOCK` events: `59`
- `confidence_gate` events: `3673`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **12**
- Total REST-fallback activations: **2**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures | 3 | 2909 | 2909 | 7993 | 0 |
| futures_aggtrade | 1 | 2153 | 2153 | 2153 | 0 |
| futures_depth | 1 | 6347 | 6347 | 6347 | 0 |
| futures_liq | 6 | 3249 | 17982 | 21512 | 0 |
| futures_mover | 1 | 2921 | 2921 | 2921 | 0 |

| Label | REST-fallback activations |
|---|---:|
| futures | 2 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=185146] state[populated=185146] buckets[many=185146] sources[none] quality[none]
- funding_rate: presence[absent=11172, present=173974] state[empty=11172, populated=173974] buckets[few=173974, none=11172] sources[none] quality[none]
- liquidation_clusters: presence[absent=107735, present=77411] state[empty=107735, populated=77411] buckets[few=62352, none=107735, some=15059] sources[none] quality[none]
- oi_snapshot: presence[absent=11172, present=173974] state[empty=11172, populated=173974] buckets[few=179, many=172507, none=11172, some=1288] sources[none] quality[none]
- order_book: presence[absent=58672, present=126474] state[populated=126474, unavailable=58672] buckets[few=126474, none=58672] sources[book_ticker=126474, unavailable=58672] quality[none=58672, top_of_book_only=126474]
- orderblocks: presence[absent=185146] state[empty=185146] buckets[none=185146] sources[measured_dark=185146] quality[none]
- recent_ticks: presence[present=185146] state[populated=185146] buckets[many=185146] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `4.470735430717468` sec
- Median create→first breach: `10644.523477077484` sec
- Median create→terminal: `10644.523540139198` sec
- Median first breach→terminal: `7.43865966796875e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 8 | 8 | 0.7999999999999969 | 1.2587272467690345 | 0.7658673181348956 | 0 | 8 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 1.0218835714219945 | 1.150505529009298 | 0.8732934756278243 | 0 | 6 |
| MOVER_AVWAP_SCALP | 9 | 9 | 1.8553102504132544 | 2.027581666666673 | 0.9598675548434163 | 3 | 5 |
| MOVER_TREND_PULLBACK | 21 | 21 | 3.3120841649679997 | 2.9571319020814233 | 1.2723435046769822 | 15 | 6 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 1.4766205240380696 | 1.5600508551881456 | 0.9795198769159614 | 0 | 5 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.8 | 0.6499999999999942 | 1.2307692307692417 | 1 | 0 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 8 | 1.9742444639335681 | 1.6923628901322405 | 0 | 0 | 0 | 1 | 0 | 7 |
| FAILED_AUCTION_RECLAIM | 6 | 1.7400532815868983 | 1.588601546906191 | 0 | 0 | 0 | 3 | 1 | 3 |
| MOVER_AVWAP_SCALP | 9 | 1.8553093905472693 | 2.700164785714282 | 9 | 5 | 4 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 21 | 3.3120827333420566 | 3.8014473138548595 | 10 | 4 | 1 | 10 | 0 | 1 |
| QUIET_COMPRESSION_BREAK | 9 | 3.691550576752446 | 3.4232103825136715 | 0 | 0 | 0 | 3 | 1 | 6 |
| TREND_PULLBACK_EMA | 1 | 0.9529914529914486 | 1.172912557692309 | 1 | 0 | 0 | 0 | 0 | 0 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 8 | 8 | 25.0 | 37.5 | 25.0 | 0.0 | 0.1031 | 16386.915660977364 | 16386.915724515915 |
| FAILED_AUCTION_RECLAIM | 6 | 6 | 50.0 | 50.0 | 50.0 | 0.0 | 0.485 | 15644.261600017548 | 15644.522604465485 |
| MOVER_AVWAP_SCALP | 9 | 9 | 55.6 | 11.1 | 55.6 | 0.0 | 1.196 | 6169.775060892105 | 6170.0448179244995 |
| MOVER_TREND_PULLBACK | 21 | 21 | 23.8 | 42.9 | 23.8 | 0.0 | -0.3288 | 4274.618009090424 | 4275.1878271102905 |
| QUIET_COMPRESSION_BREAK | 9 | 9 | 44.4 | 33.3 | 44.4 | 0.0 | 0.7719 | 22648.345508813858 | 22648.34553384781 |
| TREND_PULLBACK_EMA | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.8 | 8266.267231941223 | 8266.267303943634 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 338 | 0 | 238 | 0.0 | 0.0 | None | None | 100 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1448 | 20 | 1151 | 0.0 | 100.0 | 8266.267231941223 | 8266.267303943634 | 297 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-59`
- Gating Δ: `-6631`
- No-generation Δ: `-338988`
- Fast failures Δ: `0`
- Quality changes: `{"DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 0.1031, "current_avg_pnl": 0.1031, "current_win_rate": 25.0, "previous_avg_pnl": 0.0, "previous_win_rate": 0.0, "win_rate_delta": 25.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.8204, "current_avg_pnl": 0.485, "current_win_rate": 50.0, "previous_avg_pnl": -0.3354, "previous_win_rate": 12.5, "win_rate_delta": 37.5}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": 1.5416, "current_avg_pnl": 1.196, "current_win_rate": 55.6, "previous_avg_pnl": -0.3456, "previous_win_rate": 16.7, "win_rate_delta": 38.9}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 0.8788, "current_avg_pnl": -0.3288, "current_win_rate": 23.8, "previous_avg_pnl": -1.2076, "previous_win_rate": 9.5, "win_rate_delta": 14.3}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": 0.2984, "current_avg_pnl": 0.7719, "current_win_rate": 44.4, "previous_avg_pnl": 0.4735, "previous_win_rate": 44.4, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"avg_pnl_delta": -1.3388, "current_avg_pnl": -0.8, "current_win_rate": 0.0, "previous_avg_pnl": 0.5388, "previous_win_rate": 33.3, "win_rate_delta": -33.3}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": -1, "geometry_changed_delta": 0, "geometry_preserved_delta": 51, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -11, "geometry_changed_delta": 0, "geometry_preserved_delta": 62, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 3822.25, "median_terminal_delta_sec": 3822.25, "sl_rate_delta": 66.7, "win_rate_delta": -33.3}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **MOVER_AVWAP_SCALP**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
