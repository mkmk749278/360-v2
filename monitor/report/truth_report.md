# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, QUIET_COMPRESSION_BREAK
- Top promising signals/paths: none
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `8` sec (warning=False)
- Latest performance record age: `1445` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 44 | 44 | 43 | 1 | low-sample (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 7085 | 7085 | 6659 | 8 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 48789 | 48802 | 17 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 55292 | 55292 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 54758 | 52697 | 2565 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 55333 | 54831 | 572 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 54668 | 54500 | 201 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 46576 | 46593 | 1 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 55412 | 55462 | 12 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 55480 | 54057 | 2059 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 51860 | 56112 | 567 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 48824 | 46257 | 5543 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 54277 | 54277 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 55301 | 55322 | 3 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 54711 | 54434 | 318 | 0 | 0 | 0 | low-sample (compression_not_detected) |
| EVAL::RANGE_FADE | 56125 | 55407 | 1101 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 54279 | 54388 | 270 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 46181 | 44597 | 1891 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 46496 | 46185 | 386 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 48740 | 48771 | 15 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 46602 | 46632 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 1968 | 1968 | 1765 | 2 | low-sample (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 662 | 662 | 91 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 2 | 2 | 2 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 9653 | 9653 | 9516 | 13 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 22 | 22 | 11 | 3 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 4745 | 4745 | 3864 | 2 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1225 | 1225 | 458 | 52 | low-sample (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 14114 | 14114 | 9020 | 216 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 29 | 29 | 29 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 1324 | 1324 | 902 | 32 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 2653 | 2653 | 2462 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 519 | 519 | 426 | 3 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1297 | 1297 | 1185 | 26 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 52 | 52 | 0 | 3 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=48802): breakout_not_found=27558, basic_filters_failed=13227, move_not_fresh=5253, breakout_stale=2265, retest_proximity_failed=389, volume_spike_missing=110
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=55292): cls_disabled_merged_into_lsr=55292
- **EVAL::DIVERGENCE_CONTINUATION** (total=52697): cvd_divergence_failed=19444, h1_trend_not_aligned=15695, basic_filters_failed=13035, ema_alignment_reject=3751, missing_fvg_or_orderblock=405, retest_proximity_failed=367
- **EVAL::FAILED_AUCTION_RECLAIM** (total=54831): auction_not_detected=36597, basic_filters_failed=12906, reclaim_hold_failed=2464, tail_too_small=1641, regime_blocked=1209, rsi_reject=14
- **EVAL::FUNDING_EXTREME** (total=54500): funding_not_extreme=38440, basic_filters_failed=12635, ema_alignment_reject=1552, missing_funding_rate=894, rsi_reject=499, cvd_divergence_failed=224, momentum_reject=201, missing_fvg_or_orderblock=55
- **EVAL::LIQUIDATION_REVERSAL** (total=46593): cascade_threshold_not_met=33666, basic_filters_failed=12704, cvd_divergence_failed=126, rsi_reject=87, missing_fvg_or_orderblock=8, volume_spike_missing=2
- **EVAL::MA_CROSS_TREND_SHIFT** (total=55462): no_ma_cross=41319, basic_filters_failed=13071, ma_cross_cooldown=707, ma_cross_htf_misaligned=365
- **EVAL::MEAN_REVERT** (total=54057): no_extension=45503, basic_filters_failed=8554
- **EVAL::MOVER_AVWAP_SCALP** (total=56112): no_avwap_tag=18588, no_mover_leg=17604, basic_filters_failed=13509, avwap_slope_against=3611, avwap_reclaim_no_volume=1565, no_avwap_reclaim=1201, anchor_too_recent=34
- **EVAL::MOVER_TREND_PULLBACK** (total=46257): mover_run_too_small=26540, basic_filters_failed=13385, no_reclaim=5478, no_pullback_tag=854
- **EVAL::OPENING_RANGE_BREAKOUT** (total=54277): feature_disabled=54277
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=55322): regime_blocked=38850, breakout_not_found=11375, adx_reject=2706, basic_filters_failed=2340, ema_alignment_reject=51
- **EVAL::QUIET_COMPRESSION_BREAK** (total=54434): compression_not_detected=19373, regime_blocked=17534, basic_filters_failed=10537, breakout_not_detected=6424, volume_confirmation_failed=527, rsi_reject=28, missing_fvg_or_orderblock=11
- **EVAL::RANGE_FADE** (total=55407): no_range_edge=46847, basic_filters_failed=8560
- **EVAL::SR_FLIP_RETEST** (total=54388): flip_close_not_confirmed=35559, basic_filters_failed=12860, h1_break_not_confirmed=1397, regime_blocked=1196, long_break_volume_thin=1180, retest_out_of_zone=1022, reclaim_hold_failed=810, ema_alignment_reject=160, wick_quality_failed=109, whipsaw_flip=53, long_acceptance_not_held=27, missing_fvg_or_orderblock=15
- **EVAL::STANDARD** (total=44597): momentum_reject=14628, adx_reject=12622, basic_filters_failed=6083, sweeps_not_detected=5336, macd_reject=3602, ema_alignment_reject=1744, htf_poi_unanchored=525, invalid_sl_geometry=36, rsi_reject=21
- **EVAL::TREND_PULLBACK** (total=46185): h1_trend_not_aligned=18352, ema_alignment_reject=6715, basic_filters_failed=5972, h1_pullback_not_confirmed=4394, no_ema_reclaim_close=3103, ema_not_tested_prev=2570, body_conviction_fail=2057, rsi_reject=1884, prev_already_below_emas=436, no_prev_low_break=250, prev_already_above_emas=226, momentum_flat=89, no_prev_high_break=83, momentum_reject=21, missing_fvg_or_orderblock=18, ema21_not_tagged=15
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=48771): breakout_not_found=29479, basic_filters_failed=13222, move_not_fresh=4267, breakout_stale=1464, retest_proximity_failed=257, volume_spike_missing=79, missing_fvg_or_orderblock=3
- **EVAL::WHALE_MOMENTUM** (total=46632): momentum_reject=29521, recent_ticks_insufficient=11365, basic_filters_failed=5746

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=128): setup_compat:regime_VOLATILE_UNSUITABLE=128
- **FAILED_AUCTION_RECLAIM** (total=513): setup_compat:regime_STRONG_TREND=329, execution:overextended=184
- **FUNDING_EXTREME_SIGNAL** (total=568): execution:trigger_not_confirmed=568
- **LIQUIDATION_REVERSAL** (total=2): execution:trigger_not_confirmed=2
- **LIQUIDITY_SWEEP_REVERSAL** (total=2574): execution:overextended=979, execution:trigger_not_confirmed=936, setup_compat:regime_STRONG_TREND=659
- **MA_CROSS_TREND_SHIFT** (total=20): setup_compat:regime_CLEAN_RANGE=11, execution:trigger_not_confirmed=5, setup_compat:regime_DIRTY_RANGE=2, execution:overextended=2
- **MEAN_REVERT** (total=2968): setup_compat:regime_WEAK_TREND=1524, setup_compat:regime_STRONG_TREND=1236, execution:overextended=208
- **MOVER_AVWAP_SCALP** (total=957): execution:overextended=531, execution:trigger_not_confirmed=284, entry_quality=142
- **MOVER_TREND_PULLBACK** (total=6322): execution:trigger_not_confirmed=3402, execution:overextended=1861, entry_quality=1059
- **QUIET_COMPRESSION_BREAK** (total=1): execution:trigger_not_confirmed=1
- **RANGE_FADE** (total=1627): setup_compat:regime_WEAK_TREND=606, setup_compat:regime_STRONG_TREND=599, execution:overextended=188, setup_compat:regime_VOLATILE_UNSUITABLE=184, context_edge=32, setup_compat:regime_BREAKOUT_EXPANSION=18
- **TREND_PULLBACK_EMA** (total=1148): setup_compat:regime_CLEAN_RANGE=796, setup_compat:regime_DIRTY_RANGE=301, entry_quality=31, setup_compat:regime_VOLATILE_UNSUITABLE=20
- **VOLUME_SURGE_BREAKOUT** (total=16): execution:overextended=16

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| QUIET | 98245 | 34.6% |
| RANGING | 98030 | 34.5% |
| TRENDING_DOWN | 47126 | 16.6% |
| TRENDING_UP | 34730 | 12.2% |
| VOLATILE | 5732 | 2.0% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **157**
- Average confidence gap to threshold: **10.47** (samples=157) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: LINKUSDT=20, FOGOUSDT=15, DOTUSDT=11, BTCUSDT=10, TRUMPUSDT=9, 1000SHIBUSDT=9, XLMUSDT=9, CAPUSDT=8, FETUSDT=8, ENAUSDT=8

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 1 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 39 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 4 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 57 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 60 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 1 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 20 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 82 |
| FUNDING_EXTREME_SIGNAL | filtered | quiet_scalp_min_confidence | 8 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 3 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 24 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 4 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 50 |
| MA_CROSS_TREND_SHIFT | filtered | quiet_scalp_min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 3 |
| MEAN_REVERT | filtered | min_confidence | 24 |
| MEAN_REVERT | kept | min_confidence_pass | 23 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 83 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 269 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 269 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 23 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 2009 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 105 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 100 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 188 |
| SR_FLIP_RETEST | filtered | min_confidence | 31 |
| SR_FLIP_RETEST | filtered | quiet_scalp_min_confidence | 8 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 3 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 16 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 3 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 38 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 2 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 22 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 69.70 | 65.00 | -4.70 | 20.70 | 19.40 | 20.00 | 4.00 | 0.00 |
| DIVERGENCE_CONTINUATION | filtered | 43 | 57.14 | 64.00 | 6.86 | 20.16 | 19.43 | 17.94 | 1.28 | 8.90 |
| DIVERGENCE_CONTINUATION | kept | 57 | 68.69 | 65.00 | -3.69 | 19.64 | 19.85 | 17.69 | 2.32 | 0.41 |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 52.92 | 65.00 | 12.08 | 20.16 | 18.71 | 20.00 | 3.89 | 3.10 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 67.10 | 65.00 | -2.10 | 21.19 | 17.90 | 20.00 | 1.88 | 0.00 |
| FUNDING_EXTREME_SIGNAL | filtered | 90 | 48.36 | 64.11 | 15.75 | 20.24 | 14.26 | 17.28 | 4.33 | 7.07 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.13 | 65.00 | -3.13 | 21.20 | 13.63 | 17.00 | 4.33 | 1.67 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 61.64 | 65.00 | 3.36 | 19.61 | 19.95 | 17.16 | 3.61 | 4.88 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 50 | 68.98 | 65.00 | -3.98 | 20.32 | 19.18 | 18.15 | 2.30 | 1.64 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 58.40 | 65.00 | 6.60 | 20.00 | 20.00 | 15.80 | 0.00 | 9.90 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 66.07 | 65.00 | -1.07 | 20.40 | 18.73 | 15.80 | 0.00 | 2.20 |
| MEAN_REVERT | filtered | 24 | 62.20 | 65.00 | 2.80 | 23.75 | 19.00 | 15.40 | 0.00 | 6.20 |
| MEAN_REVERT | kept | 23 | 68.61 | 65.00 | -3.61 | 18.54 | 16.64 | 16.91 | 0.00 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 83 | 59.66 | 64.53 | 4.87 | 20.78 | 16.35 | 15.80 | 3.95 | 9.96 |
| MOVER_AVWAP_SCALP | kept | 269 | 81.15 | 65.00 | -16.15 | 19.80 | 15.58 | 15.80 | 4.41 | 2.47 |
| MOVER_TREND_PULLBACK | filtered | 292 | 59.29 | 65.00 | 5.71 | 20.18 | 18.80 | 15.80 | 3.68 | 8.25 |
| MOVER_TREND_PULLBACK | kept | 2009 | 76.24 | 65.00 | -11.24 | 20.20 | 18.54 | 15.80 | 4.11 | 1.50 |
| QUIET_COMPRESSION_BREAK | filtered | 205 | 55.44 | 64.88 | 9.44 | 20.54 | 19.50 | 20.00 | 0.00 | 5.30 |
| QUIET_COMPRESSION_BREAK | kept | 188 | 71.84 | 65.00 | -6.84 | 22.34 | 19.79 | 20.00 | 0.00 | 3.57 |
| SR_FLIP_RETEST | filtered | 39 | 58.54 | 63.67 | 5.13 | 20.89 | 20.00 | 15.54 | 2.50 | 11.35 |
| SR_FLIP_RETEST | kept | 3 | 73.30 | 65.00 | -8.30 | 20.93 | 20.00 | 16.23 | 2.00 | 2.83 |
| TREND_PULLBACK_EMA | filtered | 19 | 52.16 | 64.16 | 12.00 | 18.78 | 19.85 | 18.81 | 3.55 | 8.38 |
| TREND_PULLBACK_EMA | kept | 38 | 76.05 | 65.00 | -11.05 | 20.63 | 19.31 | 17.48 | 4.87 | 1.83 |
| VOLUME_SURGE_BREAKOUT | filtered | 2 | 49.80 | 61.00 | 11.20 | 21.45 | 16.00 | 20.00 | 4.50 | 9.00 |
| VOLUME_SURGE_BREAKOUT | kept | 22 | 74.33 | 65.00 | -9.33 | 21.25 | 19.38 | 20.00 | 3.75 | 0.14 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 69.70 | 17.00 | 14.00 | 12.00 | 11.00 | 5.00 | 6.70 | 4.00 |
| DIVERGENCE_CONTINUATION | filtered | 43 | 57.14 | 22.21 | 11.95 | 6.70 | 13.12 | 5.06 | 8.65 | 1.28 |
| DIVERGENCE_CONTINUATION | kept | 57 | 68.69 | 20.51 | 14.84 | 5.68 | 13.11 | 5.23 | 9.24 | 2.32 |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 52.92 | 20.97 | 17.61 | 3.74 | 11.66 | 7.40 | 5.77 | 3.89 |
| FAILED_AUCTION_RECLAIM | kept | 20 | 67.10 | 20.20 | 14.40 | 3.00 | 13.00 | 6.80 | 7.83 | 1.88 |
| FUNDING_EXTREME_SIGNAL | filtered | 90 | 48.36 | 23.40 | 11.93 | 5.70 | 12.68 | 7.51 | 4.72 | 4.33 |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.13 | 25.00 | 8.00 | 4.00 | 13.00 | 7.50 | 7.97 | 4.33 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 61.64 | 18.93 | 16.43 | 3.11 | 10.96 | 5.00 | 8.47 | 3.61 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 50 | 68.98 | 20.92 | 14.32 | 7.86 | 12.76 | 5.51 | 7.01 | 2.30 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 58.40 | 25.00 | 14.00 | 3.00 | 14.00 | 5.00 | 7.30 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 3 | 66.07 | 19.00 | 14.00 | 6.00 | 13.00 | 7.83 | 8.43 | 0.00 |
| MEAN_REVERT | filtered | 24 | 62.20 | 17.00 | 14.00 | 15.00 | 13.00 | 5.00 | 4.30 | 0.00 |
| MEAN_REVERT | kept | 23 | 68.61 | 18.04 | 14.00 | 12.52 | 13.00 | 5.00 | 6.05 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 83 | 59.66 | 17.94 | 18.00 | 10.81 | 13.71 | 5.43 | 6.65 | 3.95 |
| MOVER_AVWAP_SCALP | kept | 269 | 81.15 | 20.04 | 18.16 | 11.72 | 13.71 | 7.24 | 8.45 | 4.41 |
| MOVER_TREND_PULLBACK | filtered | 292 | 59.29 | 17.61 | 18.00 | 7.83 | 12.87 | 5.71 | 8.93 | 3.68 |
| MOVER_TREND_PULLBACK | kept | 2009 | 76.24 | 18.93 | 18.01 | 8.15 | 13.24 | 6.50 | 8.93 | 4.11 |
| QUIET_COMPRESSION_BREAK | filtered | 205 | 55.44 | 17.68 | 16.05 | 11.59 | 14.09 | 6.91 | 5.44 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 188 | 71.84 | 17.72 | 17.96 | 11.60 | 13.76 | 6.84 | 7.78 | 0.00 |
| SR_FLIP_RETEST | filtered | 39 | 58.54 | 22.13 | 15.95 | 4.00 | 13.46 | 5.00 | 6.86 | 2.50 |
| SR_FLIP_RETEST | kept | 3 | 73.30 | 22.33 | 18.00 | 9.00 | 13.00 | 5.00 | 6.80 | 2.00 |
| TREND_PULLBACK_EMA | filtered | 19 | 52.16 | 17.84 | 18.00 | 7.50 | 14.00 | 5.55 | 9.09 | 3.55 |
| TREND_PULLBACK_EMA | kept | 38 | 76.05 | 17.71 | 18.00 | 7.58 | 15.26 | 6.33 | 8.85 | 4.87 |
| VOLUME_SURGE_BREAKOUT | filtered | 2 | 49.80 | 25.00 | 14.00 | 12.00 | 11.00 | 5.00 | 2.30 | 4.50 |
| VOLUME_SURGE_BREAKOUT | kept | 22 | 74.33 | 17.00 | 17.82 | 12.95 | 14.00 | 7.55 | 5.49 | 3.75 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 1 | 69.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 43 | 57.14 | 0.00 | 0.00 | 2.12 | 0.00 | 1.95 | 0.00 | 0.00 | 0.00 | **4.07** |
| DIVERGENCE_CONTINUATION | kept | 57 | 68.69 | 0.00 | 0.00 | 0.00 | 0.00 | 2.11 | 0.00 | 0.00 | 0.00 | **2.11** |
| FAILED_AUCTION_RECLAIM | filtered | 61 | 52.92 | 0.00 | 0.00 | 1.99 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | **2.23** |
| FAILED_AUCTION_RECLAIM | kept | 20 | 67.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 90 | 48.36 | 0.00 | 0.00 | 2.29 | 0.00 | 0.61 | 0.00 | 0.00 | 0.00 | **2.90** |
| FUNDING_EXTREME_SIGNAL | kept | 3 | 68.13 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 28 | 61.64 | 0.00 | 0.00 | 2.91 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.91** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 50 | 68.98 | 0.00 | 0.00 | 0.35 | 0.00 | 0.24 | 0.00 | 0.00 | 0.00 | **0.59** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 58.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 3 | 66.07 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MEAN_REVERT | filtered | 24 | 62.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.60 | **3.60** |
| MEAN_REVERT | kept | 23 | 68.61 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 83 | 59.66 | 1.45 | 0.00 | 1.72 | 0.00 | 3.59 | 0.00 | 0.00 | 0.93 | **7.69** |
| MOVER_AVWAP_SCALP | kept | 269 | 81.15 | 0.17 | 0.00 | 0.65 | 0.00 | 1.33 | 0.00 | 0.00 | 0.19 | **2.34** |
| MOVER_TREND_PULLBACK | filtered | 292 | 59.29 | 0.00 | 0.00 | 4.47 | 0.00 | 1.95 | 0.00 | 0.00 | 0.00 | **6.42** |
| MOVER_TREND_PULLBACK | kept | 2009 | 76.24 | 0.00 | 0.00 | 1.04 | 0.00 | 0.40 | 0.00 | 0.00 | 0.00 | **1.44** |
| QUIET_COMPRESSION_BREAK | filtered | 205 | 55.44 | 0.00 | 0.00 | 0.84 | 0.00 | 0.80 | 0.00 | 0.00 | 1.49 | **3.13** |
| QUIET_COMPRESSION_BREAK | kept | 188 | 71.84 | 0.00 | 0.00 | 0.00 | 0.00 | 0.87 | 0.00 | 0.00 | 0.00 | **0.87** |
| SR_FLIP_RETEST | filtered | 39 | 58.54 | 0.00 | 0.00 | 0.49 | 0.00 | 0.00 | 0.00 | 0.00 | 1.11 | **1.60** |
| SR_FLIP_RETEST | kept | 3 | 73.30 | 0.00 | 0.00 | 2.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **2.67** |
| TREND_PULLBACK_EMA | filtered | 19 | 52.16 | 0.00 | 0.00 | 9.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **9.01** |
| TREND_PULLBACK_EMA | kept | 38 | 76.05 | 0.00 | 0.00 | 2.06 | 0.00 | 0.32 | 0.00 | 0.00 | 0.00 | **2.38** |
| VOLUME_SURGE_BREAKOUT | filtered | 2 | 49.80 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 6.00 | **6.00** |
| VOLUME_SURGE_BREAKOUT | kept | 22 | 74.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |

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
- Outcomes recorded: **36315 held of 57623 seen** across 19 strategies; 811 cells past the sample floor; **268 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 18457 | 216/18241/0 | 39% | -0.26 | OFF_HOURS/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (+1.12R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 4597 | 45/4552/0 | 42% | -0.17 | NY/VOLATILE_EXPANSION/CASCADE/BTC_RISING (+1.18R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| QUIET_COMPRESSION_BREAK | 1679 | 107/1572/0 | 51% | -0.05 | ASIA/QUIET/NORMAL/BTC_NEUTRAL (+0.40R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL/ALTCOIN (-0.71R) |
| DIVERGENCE_CONTINUATION | 1602 | 32/1570/0 | 55% | +0.07 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| TREND_PULLBACK_EMA | 1492 | 16/1476/0 | 50% | -0.20 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | NY/QUIET/EXPANDED/BTC_RISING (-1.27R) |
| SHADOW_FUNDING_FADE | 1440 | 0/0/1440 | 27% | -0.55 | ASIA/RANGE/NORMAL/BTC_RISING (-0.16R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL (-1.01R) |
| SHADOW_MEAN_REVERT | 1432 | 0/0/1432 | 38% | -0.22 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.41R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.18R) |
| FAILED_AUCTION_RECLAIM | 1201 | 68/1133/0 | 42% | -0.22 | ASIA/QUIET/COMPRESSED/BTC_NEUTRAL/MIDCAP (+1.19R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| SHADOW_RANGE_FADE | 1196 | 0/0/1196 | 34% | -0.22 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.32R) | NY/MARKUP/CASCADE/BTC_RISING (-1.00R) |
| LIQUIDITY_SWEEP_REVERSAL | 904 | 22/882/0 | 51% | -0.17 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.41R) |
| SR_FLIP_RETEST | 591 | 2/589/0 | 50% | -0.30 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.30R) |
| FUNDING_EXTREME_SIGNAL | 528 | 0/528/0 | 23% | -0.68 | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.11R) | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING (-1.10R) |
| MEAN_REVERT | 506 | 10/496/0 | 26% | -0.53 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.21R) |
| VOLUME_SURGE_BREAKOUT | 424 | 0/424/0 | 27% | -0.51 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| RANGE_FADE | 106 | 0/106/0 | 8% | -0.72 | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) | OVERLAP/QUIET/COMPRESSED/BTC_NEUTRAL (-1.19R) |
| SHADOW_CASCADE_REVERSAL | 92 | 0/0/92 | 60% | -0.01 | — | — |
| BREAKDOWN_SHORT | 32 | 12/20/0 | 62% | -0.12 | — | — |
| MA_CROSS_TREND_SHIFT | 22 | 4/18/0 | 27% | -0.63 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 14 | 4/10/0 | 57% | +0.11 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.41R (n=16, NEGATIVE); `SR_FLIP_RETEST @ LONDON/MARKDOWN/NORMAL/BTC_NEUTRAL/ALTCOIN` -1.30R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.30R (n=17, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 24 | 12% / -0.63R | 24 | 17% / -0.29R | +0.34 | **ATR** |
| TREND_PULLBACK_EMA | 117 | 44% / -0.34R | 117 | 56% / -0.05R | +0.30 | **ATR** |
| SR_FLIP_RETEST | 53 | 43% / -0.39R | 53 | 53% / -0.11R | +0.29 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 63 | 37% / -0.48R | 63 | 49% / -0.23R | +0.25 | **ATR** |
| FAILED_AUCTION_RECLAIM | 117 | 38% / -0.23R | 117 | 40% / -0.12R | +0.12 | **ATR** |
| MOVER_TREND_PULLBACK | 1659 | 47% / -0.16R | 1659 | 52% / -0.06R | +0.11 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 150 | 53% / -0.17R | 150 | 61% / -0.08R | +0.09 | **ATR** |
| MEAN_REVERT | 41 | 39% / -0.30R | 41 | 39% / -0.28R | +0.03 | **ATR** |
| QUIET_COMPRESSION_BREAK | 288 | 48% / -0.05R | 288 | 48% / -0.06R | -0.01 | **FIXED** |
| DIVERGENCE_CONTINUATION | 152 | 51% / +0.01R | 152 | 57% / +0.02R | +0.01 | **ATR** |
| MOVER_AVWAP_SCALP | 236 | 56% / +0.03R | 236 | 59% / +0.04R | +0.00 | **ATR** |
| MA_CROSS_TREND_SHIFT | 9 | 33% / -0.42R | 9 | 33% / -0.31R | — | **MEASURING** |
| RANGE_FADE | 7 | 14% / -0.21R | 7 | 14% / -0.35R | — | **MEASURING** |
| BREAKDOWN_SHORT | 5 | 40% / -0.35R | 5 | 40% / -0.29R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 2741 | 27% | -0.20R | 238 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 236 | 59% | +0.05R | 84 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 18 | 17% | -0.29R | 16 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 158 | 39% / -0.03R | +0.61 | **SAR** |
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 1895 | 32% / -0.33R | +0.48 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 283 | 42% / -0.07R | +0.40 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 146 | 34% / -0.13R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 133 | 56% / +0.08R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 67 | 21% / -0.88R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 97 | 35% / +0.05R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 31 | 26% / -0.55R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 11 | 27% / -0.41R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 10 | 40% / -0.18R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 262 | 39% / -0.07R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 36 | 31% / -0.39R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 37 | 32% / -0.44R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 6 | 67% / +0.15R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 4 | 25% / -0.59R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.76R (bound 0.3) (streak 660/6) (sustained 660 cycles)
- **ALERT** `range_fade_emission` — 353 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 74/6) (sustained 74 cycles)
- **ALERT** `tuned_variants` — 237 non-stamps — atr_arm_uncomputable=237 (seen=7758 stamped=1214 skipped=6307) (streak 660/6) (sustained 660 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 49 fed / 0 quiet / 0 never delivered of 49 subscribed; 197452817 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 24 arms current, none stalled; covering 2172/2172 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 47 arms current, none stalled; covering 1173/1173 signals (100%) | 0 |
| auto_dispatch | ok | 146 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=146. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 100/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 49240.60 | 0 |
| candle_coverage | ok | 86/86 symbols with ≥20 15m candles, 86/86 updated within 45m [fresh=86; 81 Tier-1 futures + 5 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1148 dup bars, 0 undedupable; ws 0 out-of-order, 526 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 38 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +11 / upstream +8 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1532/1552 signals (99%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, 1 promoted today, nothing refused | 0 |
| dark_resolution | violating | 6 of 93 open dark rows are not being advanced (worst: BIRBUSDT 0 missed cycles, no fresh bars) — their outcomes on the ops page describe bars that stopped arriving (streak 36/120) | 36 |
| dark_sar_arms | ok | no open arms; covering 1532/1552 signals (99%) | 0 |
| depth_feed | ok | 49/49 books fresh (stale 0, never 0, thin 0); 101698789 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 81 rows | 0 |
| edge_reconciliation | violating | LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.76R (bound 0.3) (streak 660/6) | 660 |
| emission_controller | ok | last cycle 391s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=1004, MOVER_AVWAP_SCALP=539, MOVER_TREND_PULLBACK=3885, RANGE_FADE=255, TREND_PULLBACK_EMA=317), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 12226 evaluated, 4026 suppressed, 5315 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,297 reads/day of 50,000 [engine 1,297, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 5857 sealed bars over 49 symbols; 1739 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +7 / upstream +123 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 227183 frozen value(s) avoided; 586122 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.1h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.52R over n=496 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | ok | output +7 / upstream +123 | 0 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 5 held, 4 with scan counts, 3 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 11 locked / 11 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2908 rows held, 4602571 evicted (sampled: execution:trigger_not_confirmed 400/1592917, execution:overextended 400/1387722, setup_compat:regime_STRONG_TREND 400/832135) | 0 |
| price_action_lane | ok | 877147 evaluated, 1828 emitted; layer1 1828 stamped / 0 blind; cooldown=138903, delta_opposed=69203, no_footprint=295412, no_opposing_target=329, no_sweep=307388, rr_below_floor=64084 | 0 |
| promoted_pair_integrity | ok | 5/5 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 353 detections since last emission (emitted_total=0) — and only 106 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 74/6) | 74 |
| range_fade_path | ok | output +6 / upstream +123 | 0 |
| sar_alignment_crosscheck | ok | 1291/30349 disagreed (4.3%) | 0 |
| sar_exit_shadow | ok | output +4 / upstream +123 | 0 |
| sar_hold_arm | ok | 1767 held arms settled, 233 unscored, 46 still walking (40 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 15/76 unfetchable (20%); top cause: gap or duplicate bar in the 15m window; symbols: FOGOUSDT, ORCAUSDT | 0 |
| sar_live_arms | ok | 46 arms current, none stalled; covering 1171/1171 signals (100%) | 0 |
| sar_refresh_budget | ok | 2 refreshed, none turned away | 0 |
| sar_resolution_progress | ok | 6 resolved, 55 still mid-window | 0 |
| scan_cycle | ok | last 116.1s, worst 259.74s over 11516 lifetime cycles; lifetime 549 over 60s, 105 over 120s; recent 7/3 warn/kill breaches in 20/20 cycles; heartbeat age 5.8s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 282903 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 1m ago | 0 |
| snapshot_writer | ok | last cycle 17s ago (104.99s to run, worst 206.66s), 2503 overrun(s) of 11981 cycles, TTL 900s; slowest pair_context=3.03s, agents=2.78s, alerts=0.96s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=15, gate reads=0, withheld=15) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +6 / upstream +123 | 0 |
| structural_snap | ok | 6000/6000 measured, 40 blind, 0 levels moved (refusals: redetect_cooldown=1639) | 0 |
| structural_veto_lane | ok | 2783 stamped; 0 with no readable level book, 14 with clear air ahead, 2251 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +123 / upstream +8 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 237 non-stamps — atr_arm_uncomputable=237 (seen=7758 stamped=1214 skipped=6307) (streak 660/6) | 660 |
| unlock_shorts | ok | 15 open, 44 scheduled, calendar 4.6h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1282951`
- `Path funnel` emissions: `37`
- `Regime distribution` emissions: `37`
- `QUIET_SCALP_BLOCK` events: `157`
- `confidence_gate` events: `3573`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **10**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_depth | 4 | 19373 | 23457 | 46281 | 0 |
| futures_liq | 6 | 4476 | 10205 | 51063 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=208192] state[populated=208192] buckets[many=208192] sources[none] quality[none]
- funding_rate: presence[absent=6056, present=202136] state[empty=6056, populated=202136] buckets[few=202136, none=6056] sources[none] quality[none]
- liquidation_clusters: presence[absent=136074, present=72118] state[empty=136074, populated=72118] buckets[few=61218, none=136074, some=10900] sources[none] quality[none]
- oi_snapshot: presence[absent=6054, present=202138] state[empty=6054, populated=202138] buckets[few=464, many=199599, none=6054, some=2075] sources[none] quality[none]
- order_book: presence[absent=69820, present=138372] state[populated=138372, unavailable=69820] buckets[few=138372, none=69820] sources[book_ticker=138372, unavailable=69820] quality[none=69820, top_of_book_only=138372]
- orderblocks: presence[absent=208192] state[empty=208192] buckets[none=208192] sources[measured_dark=208192] quality[none]
- recent_ticks: presence[present=208192] state[populated=208192] buckets[many=208192] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.068008065223694` sec
- Median create→first breach: `5014.5877829790115` sec
- Median create→terminal: `5014.58785200119` sec
- Median first breach→terminal: `6.29425048828125e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 1, "pct": 2.4}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 1, "pct": 2.4}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 3 | 3 | 1.0375417461885812 | 1.1960300448511278 | 0.9601634228707068 | 0 | 3 |
| MOVER_AVWAP_SCALP | 2 | 2 | 2.099750772980464 | 2.718510369460871 | 0.7850571193957881 | 0 | 2 |
| MOVER_TREND_PULLBACK | 25 | 25 | 3.434459600886635 | 3.0 | 1.3532532195166815 | 20 | 5 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 1.1396760465620912 | 1.2432398175145851 | 0.9999999996553317 | 0 | 3 |
| TREND_PULLBACK_EMA | 2 | 2 | 1.411510729973236 | 2.3109707971586424 | 0.647095249059701 | 0 | 2 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 3 | 1.7225822720968458 | 1.7225822720968458 | 0 | 0 | 0 | 0 | 0 | 3 |
| MOVER_AVWAP_SCALP | 2 | 2.0997362758693523 | 3.6160309599285534 | 2 | 1 | 1 | 0 | 0 | 0 |
| MOVER_TREND_PULLBACK | 25 | 5.22867438305307 | 3.985019999999996 | 7 | 3 | 1 | 18 | 0 | 0 |
| QUIET_COMPRESSION_BREAK | 10 | 2.8491901158166493 | 2.8491901158166493 | 0 | 0 | 0 | 0 | 0 | 10 |
| TREND_PULLBACK_EMA | 2 | 3.3238026364066497 | 3.3238026364066497 | 0 | 0 | 0 | 0 | 0 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | 0.7074 | 2198.521166086197 | 2198.521192073822 |
| MOVER_AVWAP_SCALP | 2 | 2 | 50.0 | 50.0 | 50.0 | 0.0 | 0.1282 | 11408.851601958275 | 11409.32148194313 |
| MOVER_TREND_PULLBACK | 25 | 25 | 32.0 | 32.0 | 32.0 | 0.0 | 0.2802 | 3135.484335899353 | 3135.888568878174 |
| QUIET_COMPRESSION_BREAK | 10 | 10 | 10.0 | 70.0 | 10.0 | 0.0 | -0.6143 | 11526.937734484673 | 11526.937794446945 |
| TREND_PULLBACK_EMA | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -2.311 | 5869.600581049919 | 5869.600649595261 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 519 | 3 | 426 | 0.0 | 0.0 | None | None | 93 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1297 | 26 | 1185 | 0.0 | 100.0 | 5869.600581049919 | 5869.600649595261 | 112 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `68`
- Gating Δ: `43`
- No-generation Δ: `55196`
- Fast failures Δ: `1`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": 2.5236, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": -2.5236, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": 1.7161, "current_avg_pnl": 0.7074, "current_win_rate": 0.0, "previous_avg_pnl": -1.0087, "previous_win_rate": 0.0, "win_rate_delta": 0.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": 0.6082, "current_avg_pnl": null, "current_win_rate": null, "previous_avg_pnl": -0.6082, "previous_win_rate": 18.2, "win_rate_delta": -18.2}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -0.4531, "current_avg_pnl": 0.1282, "current_win_rate": 50.0, "previous_avg_pnl": 0.5813, "previous_win_rate": 66.7, "win_rate_delta": -16.7}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": -0.5562, "current_avg_pnl": 0.2802, "current_win_rate": 32.0, "previous_avg_pnl": 0.8364, "previous_win_rate": 37.9, "win_rate_delta": -5.9}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -0.3096, "current_avg_pnl": -0.6143, "current_win_rate": 10.0, "previous_avg_pnl": -0.3047, "previous_win_rate": 25.0, "win_rate_delta": -15.0}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 1, "geometry_changed_delta": 0, "geometry_preserved_delta": 59, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": -10, "geometry_changed_delta": 0, "geometry_preserved_delta": -115, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -1499.67, "median_terminal_delta_sec": -1499.67, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **none**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
