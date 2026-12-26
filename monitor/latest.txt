# Runtime Truth Report

## Executive summary
- Overall health/freshness: **healthy**
- Top anomalies/concerns: MOVER_TREND_PULLBACK, DIVERGENCE_CONTINUATION, FAILED_AUCTION_RECLAIM
- Top promising signals/paths: MOVER_AVWAP_SCALP
- Recommended next investigation target: **MOVER_TREND_PULLBACK**

## Runtime health
- Engine running: `True` (status=running, health=healthy)
- Heartbeat age: `0` sec (warning=False)
- Latest performance record age: `888` sec
- Circuit breaker: healthy (not halted)

## Path funnel truth
| Path/Setup | Attempts | No-signal | Generated | Scanner prep | Gated | Emitted | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| BREAKDOWN_SHORT | 0 | 0 | 17 | 17 | 1 | 4 | active-low-quality (none) |
| DIVERGENCE_CONTINUATION | 0 | 0 | 5277 | 5277 | 4844 | 9 | active-low-quality (none) |
| EVAL::BREAKDOWN_SHORT | 45711 | 45725 | 0 | 0 | 0 | 0 | non-generating (breakout_not_found) |
| EVAL::CONTINUATION_LIQUIDITY_SWEEP | 52439 | 52440 | 0 | 0 | 0 | 0 | non-generating (cls_disabled_merged_into_lsr) |
| EVAL::DIVERGENCE_CONTINUATION | 52020 | 50781 | 1637 | 0 | 0 | 0 | low-sample (cvd_divergence_failed) |
| EVAL::FAILED_AUCTION_RECLAIM | 52498 | 51994 | 596 | 0 | 0 | 0 | low-sample (auction_not_detected) |
| EVAL::FUNDING_EXTREME | 51954 | 51911 | 76 | 0 | 0 | 0 | low-sample (funding_not_extreme) |
| EVAL::LIQUIDATION_REVERSAL | 42711 | 42725 | 6 | 0 | 0 | 0 | low-sample (cascade_threshold_not_met) |
| EVAL::MA_CROSS_TREND_SHIFT | 52596 | 52632 | 15 | 0 | 0 | 0 | low-sample (no_ma_cross) |
| EVAL::MEAN_REVERT | 52652 | 50431 | 3392 | 0 | 0 | 0 | low-sample (no_extension) |
| EVAL::MOVER_AVWAP_SCALP | 48422 | 54302 | 674 | 0 | 0 | 0 | low-sample (no_avwap_tag) |
| EVAL::MOVER_TREND_PULLBACK | 45731 | 43966 | 4397 | 0 | 0 | 0 | low-sample (mover_run_too_small) |
| EVAL::OPENING_RANGE_BREAKOUT | 51582 | 51583 | 0 | 0 | 0 | 0 | non-generating (feature_disabled) |
| EVAL::POST_DISPLACEMENT_CONTINUATION | 52450 | 52482 | 5 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::QUIET_COMPRESSION_BREAK | 51992 | 51909 | 108 | 0 | 0 | 0 | low-sample (regime_blocked) |
| EVAL::RANGE_FADE | 53832 | 52918 | 1469 | 0 | 0 | 0 | low-sample (no_range_edge) |
| EVAL::SR_FLIP_RETEST | 51590 | 51832 | 116 | 0 | 0 | 0 | low-sample (flip_close_not_confirmed) |
| EVAL::STANDARD | 42280 | 40729 | 1894 | 0 | 0 | 0 | low-sample (momentum_reject) |
| EVAL::TREND_PULLBACK | 42630 | 42463 | 237 | 0 | 0 | 0 | low-sample (h1_trend_not_aligned) |
| EVAL::VOLUME_SURGE_BREAKOUT | 45665 | 45702 | 6 | 0 | 0 | 0 | low-sample (breakout_not_found) |
| EVAL::WHALE_MOMENTUM | 42736 | 42762 | 0 | 0 | 0 | 0 | non-generating (momentum_reject) |
| FAILED_AUCTION_RECLAIM | 0 | 0 | 2309 | 2309 | 2072 | 13 | active-low-quality (none) |
| FUNDING_EXTREME_SIGNAL | 0 | 0 | 344 | 344 | 45 | 1 | low-sample (none) |
| LIQUIDATION_REVERSAL | 0 | 0 | 25 | 25 | 25 | 0 | low-sample (none) |
| LIQUIDITY_SWEEP_REVERSAL | 0 | 0 | 10000 | 10000 | 9822 | 6 | low-sample (none) |
| MA_CROSS_TREND_SHIFT | 0 | 0 | 18 | 18 | 12 | 0 | low-sample (none) |
| MEAN_REVERT | 0 | 0 | 7951 | 7951 | 6973 | 7 | low-sample (none) |
| MOVER_AVWAP_SCALP | 0 | 0 | 1563 | 1563 | 749 | 34 | active-healthy (none) |
| MOVER_TREND_PULLBACK | 0 | 0 | 12142 | 12142 | 7323 | 153 | active-low-quality (none) |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0 | 28 | 28 | 28 | 0 | low-sample (none) |
| QUIET_COMPRESSION_BREAK | 0 | 0 | 389 | 389 | 231 | 21 | active-low-quality (none) |
| RANGE_FADE | 0 | 0 | 3904 | 3904 | 3624 | 0 | low-sample (none) |
| SR_FLIP_RETEST | 0 | 0 | 373 | 373 | 339 | 2 | low-sample (none) |
| TREND_PULLBACK_EMA | 0 | 0 | 1105 | 1105 | 863 | 35 | low-sample (none) |
| VOLUME_SURGE_BREAKOUT | 0 | 0 | 48 | 48 | 36 | 2 | low-sample (none) |

## Evaluator no-signal reasons
- **EVAL::BREAKDOWN_SHORT** (total=45725): breakout_not_found=23944, basic_filters_failed=12640, move_not_fresh=6723, breakout_stale=1999, retest_proximity_failed=335, volume_spike_missing=72, move_exhausted=9, missing_fvg_or_orderblock=3
- **EVAL::CONTINUATION_LIQUIDITY_SWEEP** (total=52440): cls_disabled_merged_into_lsr=52440
- **EVAL::DIVERGENCE_CONTINUATION** (total=50781): cvd_divergence_failed=19391, h1_trend_not_aligned=15503, basic_filters_failed=12454, ema_alignment_reject=2892, retest_proximity_failed=324, missing_fvg_or_orderblock=214, cvd_insufficient=3
- **EVAL::FAILED_AUCTION_RECLAIM** (total=51994): auction_not_detected=34300, basic_filters_failed=12413, reclaim_hold_failed=2611, tail_too_small=2086, regime_blocked=560, rsi_reject=24
- **EVAL::FUNDING_EXTREME** (total=51911): funding_not_extreme=37671, basic_filters_failed=12239, ema_alignment_reject=998, rsi_reject=384, missing_funding_rate=383, cvd_divergence_failed=108, momentum_reject=104, missing_fvg_or_orderblock=24
- **EVAL::LIQUIDATION_REVERSAL** (total=42725): cascade_threshold_not_met=30290, basic_filters_failed=12208, cvd_divergence_failed=120, rsi_reject=92, missing_fvg_or_orderblock=15
- **EVAL::MA_CROSS_TREND_SHIFT** (total=52632): no_ma_cross=39384, basic_filters_failed=12468, ma_cross_cooldown=674, ma_cross_htf_misaligned=106
- **EVAL::MEAN_REVERT** (total=50431): no_extension=42410, basic_filters_failed=8021
- **EVAL::MOVER_AVWAP_SCALP** (total=54302): no_avwap_tag=20813, no_mover_leg=14331, basic_filters_failed=12853, avwap_slope_against=4400, avwap_reclaim_no_volume=1152, no_avwap_reclaim=753
- **EVAL::MOVER_TREND_PULLBACK** (total=43966): mover_run_too_small=25697, basic_filters_failed=12759, no_reclaim=4602, no_pullback_tag=908
- **EVAL::OPENING_RANGE_BREAKOUT** (total=51583): feature_disabled=51583
- **EVAL::POST_DISPLACEMENT_CONTINUATION** (total=52482): regime_blocked=29559, breakout_not_found=17125, basic_filters_failed=3553, adx_reject=2185, ema_alignment_reject=60
- **EVAL::QUIET_COMPRESSION_BREAK** (total=51909): regime_blocked=23296, compression_not_detected=15605, basic_filters_failed=8849, breakout_not_detected=3753, volume_confirmation_failed=396, rsi_reject=7, missing_fvg_or_orderblock=3
- **EVAL::RANGE_FADE** (total=52918): no_range_edge=44890, basic_filters_failed=8028
- **EVAL::SR_FLIP_RETEST** (total=51832): flip_close_not_confirmed=34451, basic_filters_failed=12391, h1_break_not_confirmed=1543, long_break_volume_thin=1354, retest_out_of_zone=900, regime_blocked=551, reclaim_hold_failed=414, long_acceptance_not_held=64, ema_alignment_reject=57, wick_quality_failed=57, whipsaw_flip=43, missing_fvg_or_orderblock=7
- **EVAL::STANDARD** (total=40729): momentum_reject=15344, adx_reject=8987, basic_filters_failed=6428, sweeps_not_detected=4237, macd_reject=2664, ema_alignment_reject=2572, htf_poi_unanchored=399, rsi_reject=67, invalid_sl_geometry=29, mtf_reject=2
- **EVAL::TREND_PULLBACK** (total=42463): h1_trend_not_aligned=16661, basic_filters_failed=6742, ema_alignment_reject=6121, h1_pullback_not_confirmed=3419, ema_not_tested_prev=2859, no_ema_reclaim_close=2588, body_conviction_fail=1646, rsi_reject=1519, prev_already_above_emas=321, no_prev_high_break=281, prev_already_below_emas=123, ema21_not_tagged=66, no_prev_low_break=41, momentum_flat=41, missing_fvg_or_orderblock=18, momentum_reject=17
- **EVAL::VOLUME_SURGE_BREAKOUT** (total=45702): breakout_not_found=25230, basic_filters_failed=12639, move_not_fresh=5523, breakout_stale=1899, retest_proximity_failed=372, volume_spike_missing=29, move_exhausted=9, missing_fvg_or_orderblock=1
- **EVAL::WHALE_MOMENTUM** (total=42762): momentum_reject=28642, recent_ticks_insufficient=10057, basic_filters_failed=4063

## Pre-scoring gate rejects (setup-compat / execution-quality)
- **DIVERGENCE_CONTINUATION** (total=74): setup_compat:regime_VOLATILE_UNSUITABLE=53, setup_compat:regime_BREAKOUT_EXPANSION=16, execution:overextended=5
- **FAILED_AUCTION_RECLAIM** (total=820): setup_compat:regime_STRONG_TREND=546, execution:overextended=263, setup_compat:regime_VOLATILE_UNSUITABLE=11
- **FUNDING_EXTREME_SIGNAL** (total=302): execution:trigger_not_confirmed=302
- **LIQUIDATION_REVERSAL** (total=25): execution:trigger_not_confirmed=25
- **LIQUIDITY_SWEEP_REVERSAL** (total=3445): setup_compat:regime_STRONG_TREND=1510, execution:trigger_not_confirmed=1076, execution:overextended=859
- **MA_CROSS_TREND_SHIFT** (total=17): execution:trigger_not_confirmed=6, setup_compat:regime_CLEAN_RANGE=6, setup_compat:regime_DIRTY_RANGE=4, execution:overextended=1
- **MEAN_REVERT** (total=6310): setup_compat:regime_STRONG_TREND=3148, setup_compat:regime_WEAK_TREND=2744, execution:overextended=382, entry_quality=36
- **MOVER_AVWAP_SCALP** (total=973): execution:overextended=498, execution:trigger_not_confirmed=315, entry_quality=160
- **MOVER_TREND_PULLBACK** (total=5106): execution:trigger_not_confirmed=2470, execution:overextended=1942, entry_quality=694
- **QUIET_COMPRESSION_BREAK** (total=59): execution:trigger_not_confirmed=59
- **RANGE_FADE** (total=2978): setup_compat:regime_STRONG_TREND=1520, setup_compat:regime_WEAK_TREND=1075, execution:overextended=223, setup_compat:regime_VOLATILE_UNSUITABLE=156, context_edge=4
- **TREND_PULLBACK_EMA** (total=944): setup_compat:regime_CLEAN_RANGE=591, setup_compat:regime_DIRTY_RANGE=256, setup_compat:regime_VOLATILE_UNSUITABLE=56, entry_quality=41
- **VOLUME_SURGE_BREAKOUT** (total=14): execution:overextended=14

## Regime distribution
| Regime | Count | % of cycles |
|---|---:|---:|
| RANGING | 83184 | 31.8% |
| QUIET | 63648 | 24.4% |
| TRENDING_DOWN | 61016 | 23.3% |
| TRENDING_UP | 48468 | 18.5% |
| VOLATILE | 4995 | 1.9% |

## QUIET_SCALP_BLOCK gate
- Total blocks in window: **74**
- Average confidence gap to threshold: **7.61** (samples=74) — small gap means candidates are *close* to clearing the gate.
- Top blocked symbols: GALAUSDT=21, ETHUSDT=7, ADAUSDT=5, HBARUSDT=5, BTCUSDT=5, ASTERUSDT=4, ONDOUSDT=4, XRPUSDT=4, DOTUSDT=3, WLDUSDT=3

## Confidence gate decisions
| Setup | Decision | Reason | Count |
|---|---|---|---:|
| BREAKDOWN_SHORT | kept | min_confidence_pass | 16 |
| DIVERGENCE_CONTINUATION | filtered | min_confidence | 22 |
| DIVERGENCE_CONTINUATION | filtered | quiet_scalp_min_confidence | 5 |
| DIVERGENCE_CONTINUATION | kept | min_confidence_pass | 96 |
| FAILED_AUCTION_RECLAIM | filtered | min_confidence | 45 |
| FAILED_AUCTION_RECLAIM | filtered | quiet_scalp_min_confidence | 8 |
| FAILED_AUCTION_RECLAIM | kept | min_confidence_pass | 47 |
| FUNDING_EXTREME_SIGNAL | filtered | min_confidence | 4 |
| FUNDING_EXTREME_SIGNAL | kept | min_confidence_pass | 4 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | min_confidence | 15 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | quiet_scalp_min_confidence | 2 |
| LIQUIDITY_SWEEP_REVERSAL | kept | min_confidence_pass | 30 |
| MA_CROSS_TREND_SHIFT | filtered | min_confidence | 1 |
| MA_CROSS_TREND_SHIFT | kept | min_confidence_pass | 2 |
| MEAN_REVERT | filtered | min_confidence | 17 |
| MEAN_REVERT | filtered | quiet_scalp_min_confidence | 2 |
| MEAN_REVERT | kept | min_confidence_pass | 27 |
| MOVER_AVWAP_SCALP | filtered | min_confidence | 83 |
| MOVER_AVWAP_SCALP | kept | min_confidence_pass | 289 |
| MOVER_TREND_PULLBACK | filtered | min_confidence | 759 |
| MOVER_TREND_PULLBACK | filtered | quiet_scalp_min_confidence | 22 |
| MOVER_TREND_PULLBACK | kept | min_confidence_pass | 1492 |
| QUIET_COMPRESSION_BREAK | filtered | quiet_scalp_min_confidence | 27 |
| QUIET_COMPRESSION_BREAK | filtered | min_confidence | 14 |
| QUIET_COMPRESSION_BREAK | kept | min_confidence_pass | 51 |
| SR_FLIP_RETEST | filtered | min_confidence | 4 |
| SR_FLIP_RETEST | kept | min_confidence_pass | 2 |
| TREND_PULLBACK_EMA | filtered | quiet_scalp_min_confidence | 8 |
| TREND_PULLBACK_EMA | filtered | min_confidence | 5 |
| TREND_PULLBACK_EMA | kept | min_confidence_pass | 105 |
| VOLUME_SURGE_BREAKOUT | filtered | min_confidence | 7 |
| VOLUME_SURGE_BREAKOUT | kept | min_confidence_pass | 5 |

## Confidence component breakdown
| Setup | Decision | Samples | Avg final | Avg threshold | Gap | Market | Execution | Risk | Thesis adj | Avg penalty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 16 | 77.05 | 65.00 | -12.05 | 20.85 | 17.91 | 20.00 | 4.66 | 3.00 |
| DIVERGENCE_CONTINUATION | filtered | 27 | 55.84 | 64.56 | 8.72 | 20.87 | 19.48 | 17.16 | 1.93 | 10.87 |
| DIVERGENCE_CONTINUATION | kept | 96 | 72.56 | 65.00 | -7.56 | 21.16 | 19.68 | 16.76 | 0.95 | 0.20 |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 57.44 | 64.77 | 7.33 | 20.34 | 19.40 | 20.00 | 1.42 | 8.19 |
| FAILED_AUCTION_RECLAIM | kept | 47 | 73.19 | 65.00 | -8.19 | 20.12 | 19.67 | 20.00 | 4.27 | 2.09 |
| FUNDING_EXTREME_SIGNAL | filtered | 4 | 53.60 | 61.00 | 7.40 | 21.18 | 14.00 | 17.00 | 4.75 | 1.25 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 61.60 | 65.00 | 3.40 | 21.20 | 15.38 | 17.00 | 4.75 | 5.00 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 55.35 | 65.00 | 9.65 | 20.41 | 15.34 | 19.65 | 2.65 | 12.66 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 30 | 69.05 | 65.00 | -4.05 | 20.92 | 19.08 | 17.00 | 2.70 | 0.27 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.20 | 61.00 | 0.80 | 20.30 | 13.70 | 15.80 | 0.00 | 11.40 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 64.65 | 65.00 | 0.35 | 21.20 | 17.15 | 15.80 | 0.00 | 4.00 |
| MEAN_REVERT | filtered | 19 | 62.54 | 65.00 | 2.46 | 21.06 | 15.09 | 17.12 | 0.00 | 8.06 |
| MEAN_REVERT | kept | 27 | 69.43 | 65.00 | -4.43 | 19.95 | 17.86 | 15.70 | 0.00 | 0.01 |
| MOVER_AVWAP_SCALP | filtered | 83 | 61.14 | 65.00 | 3.86 | 19.15 | 16.78 | 15.80 | 3.73 | 11.91 |
| MOVER_AVWAP_SCALP | kept | 289 | 78.88 | 65.00 | -13.88 | 20.68 | 16.60 | 15.80 | 4.27 | 4.20 |
| MOVER_TREND_PULLBACK | filtered | 781 | 59.37 | 64.90 | 5.53 | 19.62 | 18.25 | 15.80 | 4.19 | 4.88 |
| MOVER_TREND_PULLBACK | kept | 1492 | 76.31 | 65.00 | -11.31 | 20.26 | 18.85 | 15.80 | 4.11 | 1.26 |
| QUIET_COMPRESSION_BREAK | filtered | 41 | 57.01 | 64.80 | 7.79 | 21.57 | 19.91 | 20.00 | 0.00 | 11.13 |
| QUIET_COMPRESSION_BREAK | kept | 51 | 75.75 | 65.00 | -10.75 | 21.77 | 19.63 | 20.00 | 0.00 | 2.75 |
| SR_FLIP_RETEST | filtered | 4 | 51.95 | 61.00 | 9.05 | 20.55 | 20.00 | 15.20 | 1.62 | 16.40 |
| SR_FLIP_RETEST | kept | 2 | 70.15 | 65.00 | -5.15 | 20.85 | 20.00 | 15.20 | 3.00 | 9.50 |
| TREND_PULLBACK_EMA | filtered | 13 | 62.05 | 65.00 | 2.95 | 20.38 | 19.54 | 17.00 | 3.92 | 12.61 |
| TREND_PULLBACK_EMA | kept | 105 | 78.36 | 65.00 | -13.36 | 20.65 | 19.64 | 18.20 | 4.60 | -0.57 |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 57.86 | 65.00 | 7.14 | 20.40 | 19.49 | 20.00 | 4.64 | 6.17 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 72.08 | 65.00 | -7.08 | 21.08 | 15.88 | 20.00 | 4.60 | 2.52 |

## Scoring engine breakdown (per-dimension contribution)
_These are the actual ``SignalScoringEngine`` dimensions whose sum reconstructs ``final`` (before the 100-cap).  Surfacing this answers the question the legacy ``components(market/execution/risk/thesis_adj)`` table couldn't: which scoring dimension is dragging a path under threshold._
| Setup | Decision | Samples | Avg final | SMC | Regime | Volume | Indicators | Patterns | MTF | Thesis adj |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 16 | 77.05 | 17.56 | 17.50 | 12.38 | 13.44 | 5.00 | 9.52 | 4.66 |
| DIVERGENCE_CONTINUATION | filtered | 27 | 55.84 | 19.37 | 10.59 | 8.89 | 13.59 | 5.11 | 8.90 | 1.93 |
| DIVERGENCE_CONTINUATION | kept | 96 | 72.56 | 22.92 | 16.65 | 4.31 | 13.38 | 6.07 | 9.10 | 0.95 |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 57.44 | 17.38 | 16.49 | 5.32 | 13.13 | 6.92 | 8.08 | 1.42 |
| FAILED_AUCTION_RECLAIM | kept | 47 | 73.19 | 24.11 | 14.85 | 7.21 | 12.60 | 5.40 | 6.85 | 4.27 |
| FUNDING_EXTREME_SIGNAL | filtered | 4 | 53.60 | 25.00 | 8.00 | 5.25 | 11.25 | 8.50 | 3.35 | 4.75 |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 61.60 | 23.00 | 8.00 | 3.00 | 10.25 | 8.88 | 8.73 | 4.75 |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 55.35 | 17.94 | 14.00 | 11.65 | 11.88 | 5.00 | 4.89 | 2.65 |
| LIQUIDITY_SWEEP_REVERSAL | kept | 30 | 69.05 | 19.80 | 16.40 | 4.20 | 13.53 | 5.12 | 7.57 | 2.70 |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.20 | 25.00 | 14.00 | 6.00 | 14.00 | 5.00 | 7.70 | 0.00 |
| MA_CROSS_TREND_SHIFT | kept | 2 | 64.65 | 25.00 | 14.00 | 3.00 | 14.00 | 5.00 | 7.65 | 0.00 |
| MEAN_REVERT | filtered | 19 | 62.54 | 19.74 | 14.42 | 12.16 | 12.05 | 5.00 | 7.26 | 0.00 |
| MEAN_REVERT | kept | 27 | 69.43 | 21.59 | 14.30 | 8.89 | 13.00 | 5.00 | 6.67 | 0.00 |
| MOVER_AVWAP_SCALP | filtered | 83 | 61.14 | 17.55 | 18.00 | 12.11 | 13.93 | 6.16 | 6.27 | 3.73 |
| MOVER_AVWAP_SCALP | kept | 289 | 78.88 | 18.56 | 18.10 | 12.43 | 14.13 | 7.71 | 7.95 | 4.27 |
| MOVER_TREND_PULLBACK | filtered | 781 | 59.37 | 17.84 | 18.01 | 7.70 | 13.07 | 6.41 | 7.49 | 4.19 |
| MOVER_TREND_PULLBACK | kept | 1492 | 76.31 | 19.25 | 18.02 | 8.03 | 12.74 | 6.77 | 9.11 | 4.11 |
| QUIET_COMPRESSION_BREAK | filtered | 41 | 57.01 | 17.20 | 16.63 | 11.93 | 14.15 | 7.44 | 5.19 | 0.00 |
| QUIET_COMPRESSION_BREAK | kept | 51 | 75.75 | 21.39 | 17.22 | 12.65 | 14.06 | 5.71 | 7.77 | 0.00 |
| SR_FLIP_RETEST | filtered | 4 | 51.95 | 19.00 | 18.00 | 6.00 | 15.50 | 5.00 | 3.22 | 1.62 |
| SR_FLIP_RETEST | kept | 2 | 70.15 | 25.00 | 13.00 | 13.50 | 15.50 | 5.00 | 4.65 | 3.00 |
| TREND_PULLBACK_EMA | filtered | 13 | 62.05 | 15.85 | 18.00 | 7.50 | 14.00 | 6.38 | 9.00 | 3.92 |
| TREND_PULLBACK_EMA | kept | 105 | 78.36 | 18.48 | 18.00 | 7.73 | 14.51 | 7.02 | 9.25 | 4.60 |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 57.86 | 19.29 | 18.00 | 14.14 | 12.71 | 5.00 | 5.24 | 4.64 |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 72.08 | 20.20 | 17.20 | 12.00 | 11.60 | 7.60 | 7.40 | 4.60 |

## Soft-penalty per-type breakdown
_Average per-type contribution to the aggregate ``gate`` penalty.  When one column dominates a setup's filtered row, that gate is the bottleneck — investigate its trigger conditions before tuning the overall threshold.  Sums to the aggregate ``gate`` penalty shown in the 'Confidence component breakdown' table above (modulo rounding).  VWAP = VWAP overextension; KZ = kill zone / session filter; OI = open-interest flip; SPOOF = order-book spoofing; VOL_DIV = volume-CVD divergence; CLUSTER = symbol cluster suppression; BTC_DIR = BTC 1H+4H counter-direction soft penalty (OWNER_BRIEF §2.1)._
| Setup | Decision | Samples | Avg final | VWAP | KZ | OI | Spoof | Vol_Div | Cluster | BTC_Dir | Sym_Dir | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | kept | 16 | 77.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| DIVERGENCE_CONTINUATION | filtered | 27 | 55.84 | 0.00 | 0.00 | 1.78 | 0.00 | 1.33 | 0.00 | 0.00 | 0.00 | **3.11** |
| DIVERGENCE_CONTINUATION | kept | 96 | 72.56 | 0.00 | 0.00 | 0.70 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.70** |
| FAILED_AUCTION_RECLAIM | filtered | 53 | 57.44 | 0.00 | 0.00 | 0.27 | 0.00 | 4.53 | 0.00 | 0.00 | 0.00 | **4.80** |
| FAILED_AUCTION_RECLAIM | kept | 47 | 73.19 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | filtered | 4 | 53.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| FUNDING_EXTREME_SIGNAL | kept | 4 | 61.60 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| LIQUIDITY_SWEEP_REVERSAL | filtered | 17 | 55.35 | 0.00 | 0.00 | 0.94 | 0.00 | 11.72 | 0.00 | 0.00 | 0.00 | **12.66** |
| LIQUIDITY_SWEEP_REVERSAL | kept | 30 | 69.05 | 0.00 | 0.00 | 0.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.27** |
| MA_CROSS_TREND_SHIFT | filtered | 1 | 60.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MA_CROSS_TREND_SHIFT | kept | 2 | 64.65 | 0.00 | 0.00 | 4.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **4.00** |
| MEAN_REVERT | filtered | 19 | 62.54 | 0.00 | 0.00 | 0.00 | 0.00 | 2.27 | 0.00 | 0.00 | 0.00 | **2.27** |
| MEAN_REVERT | kept | 27 | 69.43 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| MOVER_AVWAP_SCALP | filtered | 83 | 61.14 | 0.00 | 0.00 | 2.00 | 0.00 | 4.63 | 0.00 | 0.00 | 1.75 | **8.38** |
| MOVER_AVWAP_SCALP | kept | 289 | 78.88 | 0.00 | 0.00 | 0.53 | 0.00 | 2.48 | 0.00 | 0.00 | 0.79 | **3.80** |
| MOVER_TREND_PULLBACK | filtered | 781 | 59.37 | 0.00 | 0.00 | 1.54 | 0.00 | 0.62 | 0.00 | 0.00 | 0.14 | **2.30** |
| MOVER_TREND_PULLBACK | kept | 1492 | 76.31 | 0.10 | 0.00 | 0.58 | 0.00 | 0.23 | 0.00 | 0.00 | 0.00 | **0.91** |
| QUIET_COMPRESSION_BREAK | filtered | 41 | 57.01 | 0.00 | 0.00 | 1.40 | 0.00 | 0.21 | 0.00 | 0.00 | 3.22 | **4.83** |
| QUIET_COMPRESSION_BREAK | kept | 51 | 75.75 | 0.00 | 0.00 | 0.00 | 0.00 | 0.34 | 0.00 | 0.00 | 0.21 | **0.55** |
| SR_FLIP_RETEST | filtered | 4 | 51.95 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** |
| SR_FLIP_RETEST | kept | 2 | 70.15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.00 | **3.00** |
| TREND_PULLBACK_EMA | filtered | 13 | 62.05 | 0.00 | 0.00 | 10.83 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | **10.83** |
| TREND_PULLBACK_EMA | kept | 105 | 78.36 | 0.00 | 0.00 | 0.70 | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | **1.27** |
| VOLUME_SURGE_BREAKOUT | filtered | 7 | 57.86 | 0.00 | 0.00 | 3.43 | 0.00 | 0.00 | 0.00 | 0.00 | 1.03 | **4.46** |
| VOLUME_SURGE_BREAKOUT | kept | 5 | 72.08 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.72 | **0.72** |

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
- Outcomes recorded: **33255 held of 51238 seen** across 19 strategies; 740 cells past the sample floor; **239 cells have evicted** (saturated rings — their stats describe the most recent 50 only)

| Strategy | n | emit/supp/shadow | Win% | Avg R | Best context (edge) | Worst context (edge) |
|---|---:|---|---:|---:|---|---|
| MOVER_TREND_PULLBACK | 17654 | 189/17465/0 | 38% | -0.27 | OFF_HOURS/MARKUP/EXPANDED/BTC_RISING/ALTCOIN (+1.12R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL/MAJOR (-1.26R) |
| MOVER_AVWAP_SCALP | 4221 | 41/4180/0 | 43% | -0.15 | NY/VOLATILE_EXPANSION/CASCADE/BTC_NEUTRAL/ALTCOIN (+1.23R) | OVERLAP/DISTRIBUTION/NORMAL/BTC_NEUTRAL/MIDCAP (-1.24R) |
| DIVERGENCE_CONTINUATION | 1496 | 26/1470/0 | 55% | +0.06 | LONDON/MARKDOWN/COMPRESSED/BTC_FALLING (+1.47R) | OFF_HOURS/MARKUP/CASCADE/BTC_RISING (-1.19R) |
| TREND_PULLBACK_EMA | 1370 | 12/1358/0 | 52% | -0.16 | ASIA/VOLATILE_EXPANSION/COMPRESSED/BTC_NEUTRAL (+1.18R) | NY/QUIET/EXPANDED/BTC_RISING (-1.27R) |
| QUIET_COMPRESSION_BREAK | 1230 | 88/1142/0 | 55% | +0.04 | NY/QUIET/NORMAL/BTC_NEUTRAL/MIDCAP (+0.90R) | LONDON/QUIET/NORMAL/BTC_FALLING (-0.60R) |
| SHADOW_FUNDING_FADE | 1225 | 0/0/1225 | 31% | -0.48 | ASIA/RANGE/NORMAL/BTC_RISING (+0.03R) | OFF_HOURS/QUIET/COMPRESSED/BTC_NEUTRAL (-1.01R) |
| SHADOW_MEAN_REVERT | 1213 | 0/0/1213 | 36% | -0.26 | OVERLAP/MARKUP/CASCADE/BTC_RISING (+0.41R) | ASIA/QUIET/NORMAL/BTC_NEUTRAL (-1.27R) |
| FAILED_AUCTION_RECLAIM | 1099 | 68/1031/0 | 35% | -0.31 | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (+0.50R) | ASIA/MARKUP/CASCADE/BTC_NEUTRAL (-1.18R) |
| SHADOW_RANGE_FADE | 1073 | 0/0/1073 | 34% | -0.21 | NY/MARKDOWN/NORMAL/BTC_NEUTRAL (+0.32R) | NY/MARKUP/CASCADE/BTC_RISING (-1.00R) |
| LIQUIDITY_SWEEP_REVERSAL | 780 | 22/758/0 | 54% | -0.06 | OVERLAP/ACCUMULATION/NORMAL/BTC_FALLING (+1.11R) | LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN (-1.51R) |
| SR_FLIP_RETEST | 507 | 2/505/0 | 57% | -0.16 | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/MIDCAP (+0.41R) | OVERLAP/RANGE/NORMAL/BTC_NEUTRAL/ALTCOIN (-1.23R) |
| MEAN_REVERT | 446 | 10/436/0 | 28% | -0.54 | ASIA/MARKUP/COMPRESSED/BTC_NEUTRAL/ALTCOIN (+0.80R) | ASIA/MARKDOWN/NORMAL/BTC_NEUTRAL (-1.20R) |
| VOLUME_SURGE_BREAKOUT | 414 | 0/414/0 | 27% | -0.55 | ASIA/MARKUP/CASCADE/BTC_NEUTRAL/MAJOR (+0.09R) | LONDON/DISTRIBUTION/NORMAL/BTC_RISING (-1.19R) |
| FUNDING_EXTREME_SIGNAL | 344 | 0/344/0 | 19% | -0.77 | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING/MIDCAP (-1.10R) | LONDON/VOLATILE_EXPANSION/COMPRESSED/BTC_RISING (-1.10R) |
| SHADOW_CASCADE_REVERSAL | 77 | 0/0/77 | 58% | -0.05 | — | — |
| RANGE_FADE | 42 | 0/42/0 | 19% | -0.01 | — | — |
| BREAKDOWN_SHORT | 32 | 12/20/0 | 62% | -0.12 | — | — |
| MA_CROSS_TREND_SHIFT | 18 | 4/14/0 | 33% | -0.57 | — | — |
| POST_DISPLACEMENT_CONTINUATION | 14 | 4/10/0 | 57% | +0.11 | — | — |

- **Strongest cells**: `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ LONDON/MARKDOWN/COMPRESSED/BTC_FALLING/MIDCAP` +1.47R (n=40, STRONG); `DIVERGENCE_CONTINUATION @ NY/RANGE/EXPANDED/BTC_NEUTRAL` +1.42R (n=19, STRONG)
- **Weakest cells**: `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL/ALTCOIN` -1.51R (n=15, NEGATIVE); `LIQUIDITY_SWEEP_REVERSAL @ LONDON/DISTRIBUTION/EXPANDED/BTC_NEUTRAL` -1.40R (n=16, NEGATIVE); `TREND_PULLBACK_EMA @ NY/QUIET/EXPANDED/BTC_RISING/MIDCAP` -1.27R (n=23, NEGATIVE)

## Stop-Geometry A/B (fixed-% vs ATR/structure stops)
_Every post-scoring candidate (emitted AND suppressed) is stamped as a counterfactual pair — its live fixed-% stop vs an ATR/structure stop beyond the liquidity pool — and both arms are forward-measured identically.  R-units normalise per-arm risk, so constant-dollar-risk sizing is inherent.  Observe-only: a leader here changes nothing live until the geometry ships dark-first with owner sign-off._

| Strategy | n fixed | Win%/R fixed | n ATR | Win%/R ATR | ΔR (ATR−fixed) | Leader |
|---|---:|---|---:|---|---:|---|
| VOLUME_SURGE_BREAKOUT | 21 | 10% / -0.76R | 21 | 14% / -0.36R | +0.39 | **ATR** |
| FUNDING_EXTREME_SIGNAL | 35 | 40% / -0.48R | 35 | 57% / -0.13R | +0.36 | **ATR** |
| TREND_PULLBACK_EMA | 107 | 44% / -0.37R | 107 | 56% / -0.05R | +0.32 | **ATR** |
| SR_FLIP_RETEST | 45 | 44% / -0.36R | 45 | 51% / -0.14R | +0.22 | **ATR** |
| FAILED_AUCTION_RECLAIM | 108 | 36% / -0.26R | 108 | 38% / -0.14R | +0.11 | **ATR** |
| MOVER_TREND_PULLBACK | 1449 | 46% / -0.16R | 1449 | 51% / -0.05R | +0.11 | **ATR** |
| LIQUIDITY_SWEEP_REVERSAL | 132 | 53% / -0.17R | 132 | 61% / -0.08R | +0.09 | **ATR** |
| DIVERGENCE_CONTINUATION | 130 | 52% / -0.01R | 130 | 58% / +0.03R | +0.04 | **ATR** |
| MEAN_REVERT | 38 | 39% / -0.32R | 38 | 39% / -0.29R | +0.03 | **ATR** |
| MOVER_AVWAP_SCALP | 201 | 59% / +0.08R | 201 | 63% / +0.07R | -0.02 | **FIXED** |
| QUIET_COMPRESSION_BREAK | 226 | 53% / -0.01R | 226 | 53% / -0.02R | -0.01 | **FIXED** |
| MA_CROSS_TREND_SHIFT | 8 | 38% / -0.38R | 8 | 38% / -0.32R | — | **MEASURING** |
| RANGE_FADE | 5 | 20% / +0.18R | 5 | 20% / -0.03R | — | **MEASURING** |
| BREAKDOWN_SHORT | 4 | 50% / -0.35R | 4 | 50% / -0.32R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 6 | 50% / -0.15R | 6 | 50% / -0.20R | — | **MEASURING** |

## Recipe & rescue shadow arms (@TUNED / @DSV2 / @GOV)
_Dark-first evidence rows for pending live flips: **@TUNED** = tuned recipes for measured losers incl. the MOVER_TREND_PULLBACK perfect-entry study (limit at the pulled-back fast MA, fill-aware — a retest that never comes scores 0R, never a fantasy win); **@DSV2** = dispatch-staleness V2 rescues (V1 blocked, geometry-aware V2 would pass; entry re-anchored at dispatch-time price); **@GOV** = STRONG-cell overrides of the two audited-negative gates.  Compare each arm's avg R against its base strategy row in the edge matrix above; a MEASURED arm sustaining positive net R is the sign-off evidence for its flag (`dispatch_staleness_v2_live` / `context_emission_gate_override_live`)._

| Strategy | Arm | n | Win% | Avg R | Cells | Status |
|---|---|---:|---:|---:|---:|---|
| MOVER_TREND_PULLBACK | @TUNED | 2405 | 27% | -0.21R | 236 | MEASURED |
| MOVER_AVWAP_SCALP | @TUNED | 201 | 62% | +0.08R | 76 | MEASURED |
| VOLUME_SURGE_BREAKOUT | @TUNED | 15 | 13% | -0.39R | 13 | MEASURED |

## SAR exit A/B (live geometry vs a trailing 15m Parabolic SAR)
_The 102,496-entry exit-method bake-off ranked SAR-on-15m the only profitable trailing exit (PF 1.60 vs SuperTrend 0.93 / ATR 0.72).  A backtest verdict is not a promotion, so every post-scoring candidate now stamps a pair — **@SARBASE** (the live evaluator geometry) and **@SAREXIT** (the same entry exited by the trail) — forward-measured over the SAME 192-bar (48h) window and divided by the same live stop distance, so the comparison carries no hold-time confound.  Observe-only and default-OFF; adopting a SAR exit stays a separate dark-first, owner-signed change._

| Strategy | n live | Win%/R live | n SAR | Win%/R SAR | ΔR (SAR−live) | Leader |
|---|---:|---|---:|---|---:|---|
| DIVERGENCE_CONTINUATION | 15 | 20% / -0.65R | 130 | 38% / -0.10R | +0.55 | **SAR** |
| MOVER_TREND_PULLBACK | 303 | 14% / -0.80R | 1675 | 31% / -0.34R | +0.47 | **SAR** |
| MOVER_AVWAP_SCALP | 30 | 27% / -0.47R | 239 | 43% / -0.13R | +0.34 | **SAR** |
| TREND_PULLBACK_EMA | 11 | 9% / -1.03R | 123 | 37% / -0.08R | — | **MEASURING** |
| LIQUIDITY_SWEEP_REVERSAL | 9 | 22% / -0.83R | 116 | 60% / +0.11R | — | **MEASURING** |
| FUNDING_EXTREME_SIGNAL | 6 | 17% / -0.72R | 45 | 20% / -1.18R | — | **MEASURING** |
| FAILED_AUCTION_RECLAIM | 7 | 29% / -0.42R | 89 | 34% / +0.06R | — | **MEASURING** |
| VOLUME_SURGE_BREAKOUT | 3 | 33% / -0.21R | 27 | 26% / -0.60R | — | **MEASURING** |
| MA_CROSS_TREND_SHIFT | 1 | 0% / -1.05R | 9 | 33% / -0.33R | — | **MEASURING** |
| BREAKDOWN_SHORT | 1 | 0% / -0.61R | 9 | 33% / -0.22R | — | **MEASURING** |
| QUIET_COMPRESSION_BREAK | 3 | 0% / -1.09R | 205 | 41% / -0.01R | — | **MEASURING** |
| SR_FLIP_RETEST | 1 | 0% / -1.11R | 30 | 33% / -0.34R | — | **MEASURING** |
| MEAN_REVERT | 0 | 0% / +0.00R | 35 | 31% / -0.47R | — | **MEASURING** |
| POST_DISPLACEMENT_CONTINUATION | 0 | 0% / +0.00R | 6 | 67% / +0.15R | — | **MEASURING** |
| RANGE_FADE | 0 | 0% / +0.00R | 2 | 50% / -0.36R | — | **MEASURING** |

## Gate rejections by setup (why a path never emits)
_The per-gate table above pools every setup into one row, so it cannot answer the question the emission probes tell you to ask: *this path emits nothing — which gate is stopping it, and is that gate right?*  Both fields were always on the stamped records; this cross-tabs them.  EV is from the **suppression's** perspective: positive = the gate saved money on this path, negative = it is destroying value here._
- _no classified suppressions yet_

## Feature Liveness & Fail-Open Telemetry
_Every measurement pipeline's output rate is compared against its upstream driver each 5-min audit cycle (the systemic answer to the 2026-07-14 eight-features-dead-silently incident).  Sustained violations and growing fail-open exception counters page via the monitor's INVARIANT_WARN path — this section is the same manifest, rendered for the session-start read._
- Probes: 66 · alerting: **3** · boot grace active: False
- **ALERT** `edge_reconciliation` — LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.66R (bound 0.3) (streak 428/6) (sustained 428 cycles)
- **ALERT** `range_fade_emission` — 2327 detections since last emission (emitted_total=0) — and only 42 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 164/6) (sustained 164 cycles)
- **ALERT** `tuned_variants` — 131 non-stamps — atr_arm_uncomputable=131 (seen=5615 stamped=770 skipped=4714) (streak 428/6) (sustained 428 cycles)

| Feature | Status | Detail | Streak |
|---|---|---|---:|
| account_deletions | ok | 0 account deletion(s) in progress, purge is on | 0 |
| aggtrade_feed | ok | 44 fed / 0 quiet / 0 never delivered of 44 subscribed; 110001518 accepted, 0 rejected | 0 |
| ai_governor_blind | ok | blind 0% of last 50 | 0 |
| ai_governor_live_arms | ok | 28 arms current, none stalled; covering 2123/2123 signals (100%) | 0 |
| ai_governor_verdicts | ok | output +0 / upstream +0 | 0 |
| atr_trail_live_arms | ok | 57 arms current, none stalled; covering 1124/1124 signals (100%) | 0 |
| auto_dispatch | ok | 97 signals fanned out to keyed users and none reached the order path — but every skip is a user setting, not a fault: venue:coindcx=97. No user is on live on this (Binance) order path. | 0 |
| binance_ip_weight | ok | peak 92/2400 over the last 5 minutes | 0 |
| btc_reference | ok | BTC ref 48927.10 | 0 |
| candle_coverage | ok | 78/78 symbols with ≥20 15m candles, 78/78 updated within 45m [fresh=78; 76 Tier-1 futures + 2 promoted movers monitored] | 0 |
| candle_series_integrity | ok | merge dropped 1148 dup bars, 0 undedupable; ws 0 out-of-order, 421 in-place; SAR refused 0 series | 0 |
| close_accounting | ok | no unrecorded closes | 0 |
| cohort_edge_gate | ok | 68 cohorts, 39 holding stale-only evidence, expiry=14d, macro_dirs=['DECLINE', 'RECOVERY'] | 0 |
| coindcx_positions | ok | no unprotected or unseen CoinDCX positions | 0 |
| context_emission_policy | ok | output +11 / upstream +27 | 0 |
| dark_atr_trail_arms | ok | no open arms; covering 1305/1325 signals (98%) | 0 |
| dark_promotion_rules | ok | 1 rule(s) armed, nothing promoted and nothing refused — no candidate has reached the decision yet | 0 |
| dark_resolution | ok | 131 open rows, all advancing | 0 |
| dark_sar_arms | ok | no open arms; covering 1305/1325 signals (98%) | 0 |
| depth_feed | ok | 44/44 books fresh (stale 0, never 0, thin 0); 47804595 msgs, 0 rejected | 0 |
| deriv_recorder | ok | hour recorded, 76 rows | 0 |
| edge_reconciliation | violating | LIQUIDITY_SWEEP_REVERSAL realized−counterfactual=+1.66R (bound 0.3) (streak 428/6) | 428 |
| emission_controller | ok | last cycle 1037s ago; live_overrides=14 | 0 |
| emission_controller_routability | ok | enforcing; dead_overrides=0 wasted_promotions=0 pruned=0 | 0 |
| entry_feature_inputs | ok | 6000 stamps (MEAN_REVERT=1565, MOVER_AVWAP_SCALP=513, MOVER_TREND_PULLBACK=3130, RANGE_FADE=651, TREND_PULLBACK_EMA=141), no declared feature wholly absent; set aside 3 undeclared (extension_pct,funding_rate,stack_sep_pct); 4 absent on every stamp for an ordinary reason — no previous leg (RANGE_FADE.campaign_prev_age_h,RANGE_FADE.campaign_prev_won,TREND_PULLBACK_EMA.campaign_prev_age_h,TREND_PULLBACK_EMA.campaign_prev_won) | 0 |
| entry_quality_effective | ok | 8653 evaluated, 2791 suppressed, 2977 shadow-rejected; live rules: profile_reject,session_quality,mover_stack_15m,cvd_aligned | 0 |
| firestore_read_budget | ok | 1,302 reads/day of 50,000 [engine 1,302, signing 0]; top site runtime_tunables.doc at 287/day (engine) | 0 |
| footprint_bars | ok | 5280 sealed bars over 44 symbols; 1300 incomplete, 0 shape-capped | 0 |
| gate_override_shadow | ok | output +0 / upstream +0 | 0 |
| geometry_ab | ok | output +4 / upstream +297 | 0 |
| htf_candles | ok | BTCUSDT 1d/1w current | 0 |
| indicator_cache_key | ok | 129327 frozen value(s) avoided; 253271 hit(s) on buckets at the 1000-bar cap; 0 undatable (0 of them at the cap) | 0 |
| market_brain_cadence | ok | last review 0.3h ago, one expected every hour | 0 |
| market_context | ok | publishing with ATR percentile | 0 |
| mean_revert_emission | ok | fully gated, and correctly: MEAN_REVERT POST-SCORING counterfactuals measure -0.53R over n=436 — emitting them would lose money (pre-scoring rejects are measured in the dark lane, not here) | 0 |
| mean_revert_path | violating | upstream +297 but output +0 (streak 2/72) | 2 |
| mover_admission_metadata | ok | 983 symbols known, 274 marked TRADIFI_PERPETUAL | 0 |
| mover_retention | ok | 2 held, 2 with scan counts, 1 with an activity reading (enforcing) | 0 |
| paper_dispatch | ok | opened=0 of 0 considered, skipped=0 over 0 fan-out(s) to a paper roster (0 with no paper users); reasons: none recorded | 0 |
| pending_close | ok | 0 close(s) pending retry; outcomes since boot: {'closed': 0, 'already_flat': 0, 'failed': 0} | 0 |
| position_lock_integrity | ok | 4 locked / 4 active symbol(s) | 0 |
| prescoring_audit | ok | 8 pre-scoring gates measured, 2890 rows held, 4587562 evicted (sampled: execution:trigger_not_confirmed 400/1587959, execution:overextended 400/1383847, setup_compat:regime_STRONG_TREND 400/829535) | 0 |
| price_action_lane | ok | 600025 evaluated, 1209 emitted; layer1 1209 stamped / 0 blind; cooldown=95587, delta_opposed=52608, no_footprint=208036, no_opposing_target=230, no_sweep=193489, rr_below_floor=48866 | 0 |
| promoted_pair_integrity | ok | 2/2 promoted pairs present in universe | 0 |
| range_fade_emission | violating | 2327 detections since last emission (emitted_total=0) — and only 42 POST-SCORING suppressed samples measured (need 200), so we cannot tell a dead path from a correctly-gated one. Pre-scoring rejects (setup_compat:* / execution:*) are NOT in this population — check the dark lane and the gate-reject counters for those. (streak 164/6) | 164 |
| range_fade_path | ok | output +14 / upstream +297 | 0 |
| sar_alignment_crosscheck | ok | 873/19697 disagreed (4.4%) | 0 |
| sar_exit_shadow | ok | output +4 / upstream +297 | 0 |
| sar_hold_arm | ok | 1765 held arms settled, 235 unscored, 55 still walking (49 awaiting the second arm) | 0 |
| sar_ledger_candles | ok | 5/44 unfetchable (11%); top cause: gap or duplicate bar in the 15m window; symbols: DASHUSDT, FIGHTUSDT, XMRUSDT | 0 |
| sar_live_arms | ok | 55 arms current, none stalled; covering 1122/1122 signals (100%) | 0 |
| sar_refresh_budget | ok | 4 refreshed, none turned away | 0 |
| sar_resolution_progress | violating | 0 verdicts produced while 444 records await one (39 had candles and still resolved nothing). The ledger is not advancing — check resolver candle freshness. (streak 2/12) | 2 |
| scan_cycle | ok | last 50.95s, worst 256.45s over 7816 lifetime cycles; lifetime 332 over 60s, 63 over 120s; recent 0/0 warn/kill breaches in 20/20 cycles; heartbeat age 2.31s; 8 executor workers | 0 |
| setup_tf_resolver | ok | 194699 resolutions, 0 would move off 5m, 0 unmapped, correction LIVE | 0 |
| shadow_units | ok | last shadow stamp 2m ago | 0 |
| snapshot_writer | ok | last cycle 9s ago (48.94s to run, worst 194.03s), 1529 overrun(s) of 7952 cycles, TTL 900s; slowest alerts=8.62s, signals=6.88s, activity=3.3s | 0 |
| stale_tf_scoring | ok | no new known-stale timeframe reached scoring (lifetime scored=15, gate reads=0, withheld=15) | 0 |
| staleness_v2_shadow | ok | output +0 / upstream +0 | 0 |
| strategy_edge | ok | output +19 / upstream +297 | 0 |
| structural_snap | ok | 6000/6000 measured, 40 blind, 0 levels moved (refusals: redetect_cooldown=1262) | 0 |
| structural_veto_lane | ok | 2002 stamped; 0 with no readable level book, 9 with clear air ahead, 1616 would-reject, 0 enforced | 0 |
| suppression_audit | ok | output +297 / upstream +27 | 0 |
| suppression_audit_gate_slots | ok | every gate has a slot | 0 |
| tuned_variants | violating | 131 non-stamps — atr_arm_uncomputable=131 (seen=5615 stamped=770 skipped=4714) (streak 428/6) | 428 |
| unlock_shorts | ok | 15 open, 43 scheduled, calendar 0.9h old | 0 |
- Fail-open exception counters: none recorded 🎉

## Log parse diagnostics
_If a section above is empty but the matching diagnostic count is also 0, the engine isn't emitting that log line in the window (cadence/retention) rather than the parser being broken._
- Total log lines in window: `1204818`
- `Path funnel` emissions: `34`
- `Regime distribution` emissions: `34`
- `QUIET_SCALP_BLOCK` events: `74`
- `confidence_gate` events: `3216`
- `free_channel_post` events: `0`
- `pre_tp_fire` events: `0`

## Pre-TP grab fire stats
_Each row is a pre-TP fire — signal moved favourably by the resolved threshold within 30 min, in a non-trending regime, on a non-breakout setup.  Threshold source ``atr`` means the ATR-adaptive term won; ``atr_floored`` means ATR×0.5 was below the 0.20% fee floor (B11) so the floor was used; ``static`` means ATR was unavailable and the 0.35% fallback fired._
- _no pre-TP fires in this window (either PRE_TP_ENABLED=false on the engine, or no signals matched all gates yet)_

## WebSocket outage stats
_Drop → restored durations and REST-fallback activations parsed from engine logs.  Each reconnect emits a `ws_reconnect_duration_ms` marker; each REST-fallback start emits `ws_rest_fallback_activated`. The 180s grace column shows how many reconnects exceeded ``WS_REST_FALLBACK_ALERT_GRACE_SEC`` (i.e. fired an admin alert) — if `exceeds_grace` >> 0 we should bump the grace, shard further, or both._
- Total reconnects in window: **17**
- Total REST-fallback activations: **0**

| Label | Reconnects | p50 (ms) | p95 (ms) | Max (ms) | Exceeds 180s grace |
|---|---:|---:|---:|---:|---:|
| futures_aggtrade | 15 | 7358 | 40110 | 41265 | 0 |
| futures_liq | 2 | 4148 | 4148 | 34559 | 0 |

## Free-channel post attribution
_Counts every successful post to the free subscriber channel by source.  Verifies the Phase-5 close-storytelling, Phase-2a BTC big-move, Phase-2b regime-shift, and Phase-1 macro-alert pipelines are firing in production.  Zero counts on a freshly-shipped instrumentation rollout are the expected baseline._
- _no free-channel posts in this window_

## Dependency readiness
- cvd: presence[present=206475] state[populated=206475] buckets[few=3, many=206456, some=16] sources[none] quality[none]
- funding_rate: presence[absent=6605, present=199870] state[empty=6605, populated=199870] buckets[few=199870, none=6605] sources[none] quality[none]
- liquidation_clusters: presence[absent=125613, present=80862] state[empty=125613, populated=80862] buckets[few=68241, none=125613, some=12621] sources[none] quality[none]
- oi_snapshot: presence[absent=6593, present=199882] state[empty=6593, populated=199882] buckets[few=322, many=197544, none=6593, some=2016] sources[none] quality[none]
- order_book: presence[absent=70305, present=136170] state[populated=136170, unavailable=70305] buckets[few=136170, none=70305] sources[book_ticker=136170, unavailable=70305] quality[none=70305, top_of_book_only=136170]
- orderblocks: presence[absent=206475] state[empty=206475] buckets[none=206475] sources[measured_dark=206475] quality[none]
- recent_ticks: presence[present=206475] state[populated=206475] buckets[many=206475] sources[none] quality[none]

## Lifecycle truth summary
- Median create→dispatch: `5.336296558380127` sec
- Median create→first breach: `4863.843435049057` sec
- Median create→terminal: `4863.84360408783` sec
- Median first breach→terminal: `6.437301635742188e-05` sec
- Fast-failure buckets: `{"under_120s": {"count": 0, "pct": 0.0}, "under_180s": {"count": 0, "pct": 0.0}, "under_30s": {"count": 0, "pct": 0.0}, "under_60s": {"count": 0, "pct": 0.0}}`
- ~3 minute terminal-close behavior: `{"count": 0, "pct": 0.0}`

## Stop geometry — designed vs shipped
_The evaluator authors a structural stop (for the mover paths: beyond the mid/slow MA plus an ATR buffer — where the thesis is dead).  Three stages then move it before it reaches the wire: ``build_risk_plan`` **replaces** stop and TP ladder with generic 5m structure geometry (1.3 / 2.3 / 3.4 R) **unless the setup is in ``STRUCTURAL_SLTP_PROTECTED_SETUPS`` — the two mover paths are not**; ``predictive_ai.adjust_tp_sl`` scales the distance by a model multiplier unless the setup is in ``_PREDICTIVE_SLTP_BYPASS_SETUPS``; and ``_apply_noise_floor_stop`` widens it to the pair's 1h noise band without moving the targets.  Nothing had ever compared the two ends, so a systematic override was invisible.  ``Ratio`` = designed ÷ shipped; **>1 means the stop that was actually in the market was TIGHTER than the one the TP ladder was built from**, so the R on every other surface divides by a stop the trade never had.  ``Stamped`` leads the row and 0.0 means unknown, not 'no override' — records written before 2026-08-04 cannot be recovered and are excluded from every figure here rather than averaged in._
| Path/Setup | Rows | Stamped | Designed % | Shipped % | Ratio | Tightened | Widened |
|---|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 1.132906844514687 | 3.0 | 0.4996519319204069 | 0 | 3 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.8000000000000073 | 0.9763101220387664 | 0.9454883720930221 | 0 | 2 |
| FAILED_AUCTION_RECLAIM | 11 | 11 | 0.8000000000000069 | 1.142603231028025 | 0.7529044056525352 | 0 | 11 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 0.9376124983143124 | 2.048293053244594 | 0.6305682251708971 | 0 | 1 |
| MEAN_REVERT | 1 | 1 | 0.8 | 0.6461429894588253 | 1.238116040955636 | 1 | 0 |
| MOVER_AVWAP_SCALP | 3 | 3 | 1.7691040821713042 | 1.6152762724014262 | 1.028547694277972 | 2 | 1 |
| MOVER_TREND_PULLBACK | 29 | 29 | 4.579878743709121 | 3.0 | 1.567727408687803 | 26 | 3 |
| QUIET_COMPRESSION_BREAK | 8 | 8 | 1.079984893417412 | 1.32482019966745 | 0.9120121659723177 | 0 | 4 |
| TREND_PULLBACK_EMA | 2 | 2 | 0.9892889430800176 | 1.4825665483683248 | 0.7197569484495064 | 0 | 2 |

### TP1 — authored vs shipped
_The same comparison for the first target.  ``Nearer`` = the evaluator's TP1 sat closer than the one that shipped; of those, ``Reached`` had MFE ≥ the authored distance and ``Rescued`` cleared the authored target but **not** the shipped one — trades that would have banked TP1 and did not.  ``Farther / undecidable`` rows closed at the shipped TP1 before the authored one, so the record cannot say whether they would have gone on; no figure is drawn from them.  MFE is tick-sampled, so ``Reached`` under-counts and never invents a touch.  This counts touches, **not PnL**: the authored stop differs too, and that half is not decidable here.  Rows closed before 2026-11-10 carry no authored-TP1 stamp and are excluded, not averaged in._
| Path/Setup | Stamped | Authored TP1 % | Shipped TP1 % | Nearer | Reached | Rescued | Farther | Farther / undecidable | Same |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 4.383471797114114 | 4.383471797114114 | 0 | 0 | 0 | 0 | 0 | 3 |
| DIVERGENCE_CONTINUATION | 3 | 1.444062417349902 | 1.444062417349902 | 0 | 0 | 0 | 0 | 0 | 3 |
| FAILED_AUCTION_RECLAIM | 11 | 1.600000000000005 | 1.600000000000005 | 0 | 0 | 0 | 0 | 0 | 11 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 3.0855049584942096 | 3.1677145551030224 | 1 | 1 | 0 | 0 | 0 | 1 |
| MEAN_REVERT | 1 | 0.9385612843470167 | 1.1769064526088298 | 1 | 0 | 0 | 0 | 0 | 0 |
| MOVER_AVWAP_SCALP | 3 | 1.769104130052726 | 2.1353193468737652 | 2 | 1 | 1 | 1 | 1 | 0 |
| MOVER_TREND_PULLBACK | 29 | 5.101035159735851 | 3.9522600000000097 | 6 | 2 | 1 | 23 | 2 | 0 |
| QUIET_COMPRESSION_BREAK | 8 | 2.699963049147745 | 2.699963049147745 | 0 | 0 | 0 | 0 | 0 | 8 |
| TREND_PULLBACK_EMA | 2 | 2.0205156642985544 | 2.0205156642985544 | 0 | 0 | 0 | 0 | 0 | 2 |

## Quality-by-path/setup summary
_``Win rate`` / ``TP rate`` count only TP1/TP2/TP3 hits — they MISS the pre-TP partial-close fires that bank real subscriber value per OWNER_BRIEF §3.2a.  ``Pre-TP win%`` is the rate at which signals hit their pre-TP threshold (typically ~+0.32% raw → ~+2.5% net @ 10×) before terminal close.  The composite truth: a setup with Win=0 + Pre-TP=60% is doctrinally healthy (banking + BE residual), while Win=0 + Pre-TP=0 is the actual quality problem._
| Path/Setup | Emitted | Closed | Win rate | SL rate | TP rate | Pre-TP win% | Avg PnL% | Median first breach (s) | Median terminal (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BREAKDOWN_SHORT | 3 | 3 | 0.0 | 100.0 | 0.0 | 0.0 | -2.5236 | 2429.7481257915497 | 2429.748162984848 |
| DIVERGENCE_CONTINUATION | 3 | 3 | 0.0 | 100.0 | 0.0 | 0.0 | -1.0087 | 6303.985384941101 | 6303.985408067703 |
| FAILED_AUCTION_RECLAIM | 11 | 11 | 18.2 | 63.6 | 18.2 | 0.0 | -0.6082 | 11332.183992862701 | 11332.184022903442 |
| LIQUIDITY_SWEEP_REVERSAL | 2 | 2 | 100.0 | 0.0 | 100.0 | 0.0 | 3.1677 | 4251.266986012459 | 4253.474444031715 |
| MEAN_REVERT | 1 | 1 | 0.0 | 100.0 | 0.0 | 0.0 | -0.7999 | 5922.300930976868 | 5922.30095410347 |
| MOVER_AVWAP_SCALP | 3 | 3 | 66.7 | 33.3 | 66.7 | 0.0 | 0.5813 | 12761.945500135422 | 12762.262168169022 |
| MOVER_TREND_PULLBACK | 29 | 29 | 37.9 | 24.1 | 37.9 | 0.0 | 0.8364 | 2748.203547000885 | 2748.6097989082336 |
| QUIET_COMPRESSION_BREAK | 8 | 8 | 25.0 | 62.5 | 25.0 | 0.0 | -0.3047 | 9522.679139494896 | 9528.26084804535 |
| TREND_PULLBACK_EMA | 2 | 2 | 0.0 | 100.0 | 0.0 | 0.0 | -1.4826 | 7369.270195007324 | 7369.270238876343 |

## Post-correction focus (target setups)
| Setup | Attempts | Generated | Emitted | Gated | Win rate | SL rate | Median first breach (s) | Median terminal (s) | Geometry preserved | Geometry changed | Geometry rejected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SR_FLIP_RETEST | 0 | 373 | 2 | 339 | 0.0 | 0.0 | None | None | 34 | 0 | 0 |
| TREND_PULLBACK_EMA | 0 | 1105 | 35 | 863 | 0.0 | 100.0 | 7369.270195007324 | 7369.270238876343 | 242 | 0 | 0 |

## Window-over-window comparison
- Path emissions Δ: `-107`
- Gating Δ: `-25291`
- No-generation Δ: `-703378`
- Fast failures Δ: `0`
- Quality changes: `{"BREAKDOWN_SHORT": {"avg_pnl_delta": -2.5236, "current_avg_pnl": -2.5236, "current_win_rate": 0.0, "previous_avg_pnl": null, "previous_win_rate": null, "win_rate_delta": 0.0}, "DIVERGENCE_CONTINUATION": {"avg_pnl_delta": -1.1118, "current_avg_pnl": -1.0087, "current_win_rate": 0.0, "previous_avg_pnl": 0.1031, "previous_win_rate": 25.0, "win_rate_delta": -25.0}, "FAILED_AUCTION_RECLAIM": {"avg_pnl_delta": -1.0932, "current_avg_pnl": -0.6082, "current_win_rate": 18.2, "previous_avg_pnl": 0.485, "previous_win_rate": 50.0, "win_rate_delta": -31.8}, "MOVER_AVWAP_SCALP": {"avg_pnl_delta": -0.6147, "current_avg_pnl": 0.5813, "current_win_rate": 66.7, "previous_avg_pnl": 1.196, "previous_win_rate": 55.6, "win_rate_delta": 11.1}, "MOVER_TREND_PULLBACK": {"avg_pnl_delta": 1.1652, "current_avg_pnl": 0.8364, "current_win_rate": 37.9, "previous_avg_pnl": -0.3288, "previous_win_rate": 23.8, "win_rate_delta": 14.1}, "QUIET_COMPRESSION_BREAK": {"avg_pnl_delta": -1.0766, "current_avg_pnl": -0.3047, "current_win_rate": 25.0, "previous_avg_pnl": 0.7719, "previous_win_rate": 44.4, "win_rate_delta": -19.4}}`
- Post-correction setup deltas: `{"SR_FLIP_RETEST": {"emitted_delta": 2, "geometry_changed_delta": 0, "geometry_preserved_delta": -76, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": 0.0, "median_terminal_delta_sec": 0.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}, "TREND_PULLBACK_EMA": {"emitted_delta": 5, "geometry_changed_delta": 0, "geometry_preserved_delta": -223, "geometry_rejected_delta": 0, "median_first_breach_delta_sec": -897.0, "median_terminal_delta_sec": -897.0, "sl_rate_delta": 0.0, "win_rate_delta": 0.0}}`

## Recommended operator focus
- Most suspicious degradation: **MOVER_TREND_PULLBACK**
- Most promising healthy path: **MOVER_AVWAP_SCALP**
- Most likely bottleneck: **RANGE_FADE**
- Suggested next investigation target: **MOVER_TREND_PULLBACK**
