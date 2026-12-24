"""Base channel strategy and signal model."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional

from config import DYNAMIC_SL_TP_ENABLED, TP_QUIET_COMPRESSION_FACTOR, ChannelConfig, PairProfile
from src.channels.signal_params import lookup_signal_params
from src.dca import compute_dca_zone
from src.filters import check_spread, check_volume
from src.smc import Direction

# Default RSI and BB values used when no PairProfile is available.
_DEFAULT_RSI_OB: float = 75.0
_DEFAULT_RSI_OS: float = 25.0
_DEFAULT_BB_TOUCH_PCT: float = 0.002
from src.utils import utcnow  # noqa: E402

# ---------------------------------------------------------------------------
# Volatility-adaptive TP ratio constants
# ---------------------------------------------------------------------------
# When BB width exceeds this threshold, the environment is considered high-vol
# and TP targets are stretched to capture larger moves.
_HIGH_VOL_BB_WIDTH: float = 5.0  # percent

# When BB width is below this threshold, the environment is low-vol and
# compressed TP targets prevent capital sitting idle in unreached positions.
_LOW_VOL_BB_WIDTH: float = 1.5  # percent

# Multipliers applied to each TP ratio when volatility regime is detected.
_VOL_STRETCH_FACTOR: float = 1.3   # High-vol: stretch TP targets
_VOL_COMPRESS_FACTOR: float = 0.7  # Low-vol: compress TP targets

# Fallback TP3 ratio used when adj_ratios has fewer than 3 elements.
_DEFAULT_TP3_RATIO: float = 2.0

# ---------------------------------------------------------------------------
# Signal lifecycle vocabulary — ONE definition, every reader imports it
# ---------------------------------------------------------------------------
#
# ``Signal.status`` is read by the monitor (may I still evaluate this?), by the
# router's restore (may I bring this back?) and by the API snapshot (is this
# open?).  Each of those had, or was about to grow, its own hand-written copy of
# the answer -- ``trade_monitor._TERMINAL_STATUSES`` and
# ``api.snapshot._TERMINAL_STATUSES`` were already two copies of the same nine
# strings, agreeing only because nobody had edited one of them yet.  The fix for
# a drifting mirror is not a second mirror: both now import these, and
# ``tests/test_signal_status_vocabulary.py`` fails if a third copy appears.

#: Fully closed. The lifecycle is over: record the outcome and drop the signal.
TERMINAL_STATUSES: frozenset = frozenset({
    "SL_HIT",
    "BREAKEVEN_EXIT",
    "PROFIT_LOCKED",
    "INVALIDATED",
    "EXPIRED",
    "CANCELLED",
    "FULL_TP_HIT",
    "TP3_HIT",
    "CLOSED",
})

#: Still running, and therefore still owed monitoring and a restore across a
#: restart.  ``TP1_HIT`` / ``TP2_HIT`` are deliberately here and NOT terminal:
#: the position is live and progressing toward TP2 / TP3.  The router's restore
#: used to test ``status != "ACTIVE"``, which discarded exactly these -- a
#: signal that had banked TP1 vanished on every engine restart, was never
#: recorded, and its remaining legs never fired.
LIVE_STATUSES: frozenset = frozenset({
    "ACTIVE",
    "TP1_HIT",
    "TP2_HIT",
})


def _default_trailing_desc(trailing_atr_mult: float) -> str:
    """Return a standardised trailing stop description string."""
    return (
        f"Stage 1: {trailing_atr_mult}×ATR | "
        f"Post-TP1: 1×ATR (BE) | Post-TP2: 0.5×ATR (tight)"
    )


@dataclass
class TrailingStopState:
    """Encapsulates the dynamic trailing stop configuration for a live signal.

    Used by the trade monitor to compute the current trailing stop level.
    """
    initial_atr: float                # ATR at signal creation
    current_atr: float = 0.0         # ATR from most recent lifecycle check
    stage: int = 0                   # 0=entry, 1=TP1 hit, 2=TP2 hit
    breakeven_set: bool = False      # Whether SL has been moved to breakeven
    tight_trail_active: bool = False # Whether the tight 0.5× ATR trail is active

    @property
    def effective_mult(self) -> float:
        """ATR multiple for the current stage."""
        if self.stage == 2:
            return 0.5     # Post-TP2: tight trail
        if self.stage == 1:
            return 1.0     # Post-TP1: intermediate trail
        return 2.0         # Entry: standard trail

    @property
    def trail_distance(self) -> float:
        """Absolute trailing distance using current ATR."""
        atr = self.current_atr if self.current_atr > 0 else self.initial_atr
        return atr * self.effective_mult


@dataclass
class Signal:
    """Represents a single trade signal."""
    channel: str
    symbol: str
    direction: Direction
    entry: float
    stop_loss: float
    tp1: float
    tp2: float
    tp3: Optional[float] = None
    trailing_active: bool = True
    trailing_desc: str = ""
    trailing_atr_mult_effective: float = 0.0   # Current trailing ATR multiple (updates during trade)
    trailing_stage: int = 0                     # 0=initial, 1=TP1_hit (breakeven), 2=TP2_hit (tight trail)
    partial_close_pct: float = 0.0             # Fraction of position notionally closed
    confidence: float = 0.0
    ai_sentiment_label: str = "Neutral"
    ai_sentiment_summary: str = ""
    risk_label: str = ""
    market_phase: str = "N/A"
    liquidity_info: str = "Standard"
    setup_class: str = "UNCLASSIFIED"
    # Scanner-stamped immutable origin identity used for end-to-end
    # lifecycle attribution even if setup_class is later transformed.
    origin_setup_class: str = ""
    origin_setup_family: str = ""
    quality_tier: str = "B"
    entry_zone: str = ""
    invalidation_summary: str = ""
    analyst_reason: str = ""
    execution_note: str = ""
    component_scores: Dict[str, float] = field(default_factory=dict)
    pair_quality_score: float = 0.0
    pair_quality_label: str = "UNRATED"
    pre_ai_confidence: float = 0.0
    post_ai_confidence: float = 0.0
    timestamp: datetime = field(default_factory=utcnow)
    dispatch_timestamp: Optional[datetime] = None
    first_sl_touch_timestamp: Optional[datetime] = None
    first_tp_touch_timestamp: Optional[datetime] = None
    terminal_outcome_timestamp: Optional[datetime] = None
    # State for monitoring
    signal_id: str = ""
    status: str = "ACTIVE"  # ACTIVE, TP1_HIT, TP2_HIT, SL_HIT, BREAKEVEN_EXIT, PROFIT_LOCKED, FULL_TP_HIT, CANCELLED
    current_price: float = 0.0
    pnl_pct: float = 0.0
    max_favorable_excursion_pct: float = 0.0
    max_adverse_excursion_pct: float = 0.0
    # Unclamped excursions, seeded from the FIRST observation rather than from
    # zero (2026-09-07).  The two fields above start at 0.0 and only ratchet
    # (``max``/``min``), so they cannot be negative: a trade whose best moment
    # was −0.4% records ``max_favorable_excursion_pct == 0.0``, identically to
    # one that printed exactly its entry and to one nobody ever priced.  That
    # is a floor wearing a measurement's caption, and the closed book shows it
    # as a floor rather than a market — 24.4% of stop-outs sit exactly on 0.00
    # against 3.0% in the 0.00–0.05 bucket beside it, with the mirror on the
    # winners' MAE (30.0% against 2.8%).
    #
    # These are ADDITIVE and the originals keep their exact meaning, so every
    # existing consumer, every persisted row and every arm threshold reads the
    # same number it always did.  ``None`` means never measured, which is a
    # third state the clamped pair cannot express.
    peak_pnl_pct: Optional[float] = None
    trough_pnl_pct: Optional[float] = None
    # The price that actually existed when the monitor first priced this signal
    # — as opposed to ``entry``, which is the close of the candle the evaluator
    # triggered on and is not a price the trade started at.  See
    # ``src/entry_fidelity.py`` for the measurement that produced these.
    #
    # ``first_observed_stale`` is load-bearing and is why the source travels
    # with the price: a symbol that has left the scan universe serves a frozen
    # candle close, and rebasing onto a frozen price manufactures a drift that
    # is a fact about our feed rather than about the market.
    first_observed_price: float = 0.0
    first_observed_at: Optional[datetime] = None
    first_observed_source: str = ""
    first_observed_stale: bool = False
    # Original SL distance at signal creation (used by trailing stop logic so that
    # the trailing buffer doesn't collapse to zero after TP2 moves SL to break-even)
    original_sl_distance: float = 0.0
    # Scanner-enriched market context (set before enqueuing)
    spread_pct: float = 0.0
    volume_24h_usd: float = 0.0
    # Level-2 order book snapshot attached by the scanner for OBI filtering.
    # Format: {"bids": [[price, qty], ...], "asks": [[price, qty], ...]}
    order_book: Optional[Dict[str, List[Any]]] = None
    # ---- Structural path metadata (path-specific anchors) ----
    # SR_FLIP_RETEST: the flipped S/R level that was broken and retested.
    sr_flip_level: Optional[float] = None
    # SR_FLIP_RETEST level-quality telemetry (Item #7 audit fix).
    # One of "CLUSTERED" (multi-touch structural), "VP_ANCHORED" (volume-profile
    # node), "SCALAR_FALLBACK" (single 41-bar extremum — weakest), or None.
    sr_flip_level_quality: Optional[str] = None
    # Number of prior pivot touches that defined the level (1 for fallback, >=2 for CLUSTERED).
    sr_flip_level_touches: int = 0
    # POST_DISPLACEMENT_CONTINUATION: the consolidation high (LONG) or low (SHORT)
    # that price broke above/below to confirm re-acceleration.
    pdc_breakout_level: Optional[float] = None
    # FAILED_AUCTION_RECLAIM: the struct level (prior swing high/low) that was
    # broken-then-recovered; used as the structural anchor by execution quality checks.
    far_reclaim_level: Optional[float] = None
    # MEAN_REVERT: the 20-bar rolling mean the fade targets (== TP1 at
    # creation); used as the structural anchor by execution quality checks —
    # a counter-trend fade cannot be judged against the generic EMA
    # trend-alignment anchor.
    mean_revert_mean: Optional[float] = None
    # RANGE_FADE: the range mid the fade targets (== TP1 at creation); the
    # structural anchor for execution quality checks — a counter-trend fade
    # cannot be judged against the generic EMA trend-alignment anchor.
    range_fade_mid: Optional[float] = None
    # Best TP level reached during this signal's lifetime (0 = none, 1 = TP1, 2 = TP2)
    best_tp_hit: int = 0
    # PnL % frozen at the moment the highest TP was hit (used for signal quality stats)
    best_tp_pnl_pct: float = 0.0

    # ---- Pre-TP grab (Phase A) ----
    # Set to True once a small early-profit threshold (PRE_TP_THRESHOLD_PCT)
    # has been reached.  Post-PR-#411 (2026-05-17 doctrine reset) this also
    # triggers a REAL partial close on the broker — the residual continues
    # under BE-stop while ``partial_close_pct`` and ``pre_tp_pct`` together
    # carry enough information for terminal-PnL reconstruction (see
    # ``TradeMonitor._set_realized_pnl``).
    pre_tp_hit: bool = False
    # Raw favourable price move % at the time pre-TP fired.
    pre_tp_pct: float = 0.0

    # ---- Mover runner exit (dark flag, 2026-07-09) ----
    # Fraction of the ORIGINAL position banked at TP levels under the mover
    # runner exit (see src/execution/runner_policy.py), and the size-weighted
    # PnL contribution of those banked slices (sum of fraction × move%, in %
    # of full-position terms).  Both stay 0.0 for every non-runner signal so
    # ``TradeMonitor._set_realized_pnl`` computes exactly as before.  Kept
    # separate from ``partial_close_pct``/``pre_tp_pct`` (pre-TP grab
    # bookkeeping) so the two partial mechanisms compose without aliasing.
    runner_banked_fraction: float = 0.0
    runner_banked_pnl_pct: float = 0.0
    # Wall-clock timestamp at which pre-TP fired (used for telemetry).
    pre_tp_timestamp: Optional[datetime] = None
    # Resolved pre-TP threshold stamped at dispatch time (B11 fee-aware).
    # Locks the trigger so the displayed price in the Telegram post matches
    # the price that actually fires pre-TP — without stamping, ATR drift
    # between dispatch and fire makes the threshold a moving target.
    # Zero means "not stamped / not eligible / pre-TP disabled".
    pre_tp_threshold_pct: float = 0.0
    # Absolute price the engine watches for pre-TP fire.  Computed at
    # dispatch as entry × (1 ± threshold/100) using the resolved threshold.
    # Zero means "not stamped".  Subscriber-visible in the signal post.
    pre_tp_trigger_price: float = 0.0
    # ATR value at dispatch time — kept on the signal so downstream consumers
    # (pre-TP backfill, monitor, persistence) don't need to refetch
    # indicators.  Zero when ATR was unavailable at dispatch.
    atr_val: float = 0.0

    # ---- Soft-penalty gate tracking ----
    soft_penalty_total: float = 0.0           # Accumulated soft-gate confidence deduction
    regime_penalty_multiplier: float = 1.0    # Regime multiplier applied to base penalties
    soft_gate_flags: str = ""                 # Comma-separated list of soft gates that fired

    # Validated breakout/breakdown-candle volume ÷ rolling avg, stamped by the
    # surge evaluators (VSB/BDS).  The scoring engine scores the volume
    # dimension off THIS for surge setups — the entry candle is a low-volume
    # pullback/bounce, so the live surge lives on the prior breakout candle.
    breakout_volume_ratio: float = 0.0

    # Set by trend-continuation evaluators (TREND_PULLBACK_EMA) when the trend
    # was identified on the higher timeframe (1H EMA21/50 alignment+slope) and
    # the entry is timed on the LTF.  Multi-timeframe doctrine: trend is
    # HTF-defined, entry is LTF — so the 5m regime label (which reads
    # RANGING/QUIET during the pullback) is the wrong thing to score regime on.
    # The scorer awards full regime affinity when this is set.
    htf_trend_aligned: bool = False

    # Sub-trigger tag for evaluators that fire on more than one entry shape
    # (MOVER_TREND_PULLBACK: fast_pullback / deep_pullback / consol_break).
    # Carried into dispatch_log / signal_history so per-trigger win-rate is
    # measurable and an underperforming trigger can be disabled independently.
    entry_trigger: str = ""

    # ---- Multi-TF Level Book confluence (PR-6) ----
    # Number of distinct multi-TF S/R levels (incl. round numbers) within
    # CONFLUENCE_QUERY_TOLERANCE_PCT of entry.  ≥2 earns a soft-penalty bonus.
    confluence_count: int = 0

    # ---- Graded BTC-State soft-confirmation (src/btc_state.py) ----
    # Stamped by the scanner at scoring time (BTC_STATE_ENABLED).  `btc_state` b is
    # how hostile BTC is now (−1 falling … +1 rising); `btc_downside_coupling` w_pair
    # is how hard THIS pair follows BTC down (0 decoupled … 1 fully BTC-led);
    # `btc_state_factor` is the would-be confidence multiplier (1.0 = no haircut).
    # Applied to confidence only when BTC_STATE_HAIRCUT_ENABLED; otherwise stamp +
    # shadow-log only (dark-first).  Defaults are the inert no-op (0/0/1.0).
    btc_state: float = 0.0
    btc_downside_coupling: float = 0.0
    btc_state_factor: float = 1.0

    # ---- Signal tier (set by scanner after confidence scoring) ----
    signal_tier: str = "B"  # "A+" (80-100), "B" (65-79), "FILTERED" (<65)

    # ---- DCA (Double Entry) fields ----
    entry_2: Optional[float] = None           # 2nd entry price
    entry_2_filled: bool = False              # Whether 2nd entry was taken
    avg_entry: float = 0.0                    # Weighted average entry
    position_weight_1: float = 0.6            # Weight of Entry 1 (default 60%)
    position_weight_2: float = 0.4            # Weight of Entry 2 (default 40%)
    dca_zone_lower: float = 0.0               # Lower bound of DCA zone
    dca_zone_upper: float = 0.0               # Upper bound of DCA zone
    dca_timestamp: Optional[datetime] = None  # When DCA Entry 2 was filled

    # The levels this signal was DISPATCHED with, written by
    # ``dca.recalculate_after_dca`` just before it overwrites them. 0.0 = never
    # averaged. ``original_*`` below cannot serve: the builder pre-fills them
    # with the evaluator's own levels, so the "persist originals" step in
    # ``dca`` never fires.
    first_entry_price: float = 0.0
    first_tp1_price: float = 0.0

    # ---- Original TP/Entry values (before DCA recalc) ----
    original_entry: float = 0.0               # Entry 1 price before averaging
    original_tp1: float = 0.0
    original_tp2: float = 0.0
    original_tp3: Optional[float] = None

    # ---- Entry zone for limit-order execution ----
    # Users should place limit orders within this zone rather than chasing
    # the exact entry price.  Populated by each channel's evaluate() method.
    entry_zone_low: Optional[float] = None    # Lower bound of limit order zone
    entry_zone_high: Optional[float] = None   # Upper bound of limit order zone
    # Whether price has actually visited the [entry_zone_low, entry_zone_high]
    # band since dispatch.  ``trade_monitor`` flips this to True the first
    # time a 1m candle's range overlaps the zone; SL/TP monitoring is
    # gated on this so an "instant SL hit" can't trigger before the
    # subscriber's limit order would have realistically filled.  Falls
    # back to True when entry_zone_low/high aren't populated (market-order
    # signals that always count as filled at dispatch).
    entry_zone_filled: bool = False

    @property
    def entry_never_filled(self) -> bool:
        """True when this limit-zone signal's entry was never visited.

        A signal in this state has no position — neither the engine book
        nor a subscriber following the signal ever filled.  Terminal
        accounting (expiry sweeps, perf records, the invalidation audit)
        must treat it as a non-trade: recording mark-vs-entry P&L for it
        fabricates the outcome of a position that never existed.  Always
        False for market-order signals (no entry zone populated).
        """
        return (
            self.entry_zone_low is not None
            and self.entry_zone_high is not None
            and not self.entry_zone_filled
        )

    # How long (minutes) the setup remains actionable.  After this window
    # the signal should no longer be entered even if price is still in zone.
    # 0 means "not yet set by an evaluator" — the scanner will apply the
    # per-channel SIGNAL_VALID_FOR_MINUTES fallback during context population.
    valid_for_minutes: int = 0
    # Tells the user what order type to use (e.g. "LIMIT_ZONE", "MARKET")
    execution_type: str = "LIMIT_ZONE"

    # ---- Cohort edge observability (STEP 1 shadow — observe only, no live decisions) ----
    # Stamped by the scanner at emit. The cohort ranker reads this window for STEP 2.
    # cohort_edge_key: "SETUP_CLASS/SIDE/REGIME_FAMILY/MACRO_DIR" composite key.
    # cohort_edge_expectancy: Wilson-lower-bounded expectancy (% per trade); None = no history.
    # cohort_edge_samples: count of resolved outcomes in this cohort at emit time.
    cohort_edge_key: str = ""
    cohort_edge_expectancy: Optional[float] = None
    cohort_edge_samples: int = 0

    # ---- Noise-floor stop stamps (owner-approved ACTIVE, 2026-07-07) ----
    # noise_floor_pct: the pair's 1h-ATR noise band as % of entry at emit
    #   (0 = could not be measured; noise floor not applied).
    # noise_floor_widen_factor: effective_sl_dist / structural_sl_dist. 1.0 =
    #   evaluator geometry already cleared the floor. Dispatch divides the
    #   auto-trade notional by this factor so capital-at-risk per trade is
    #   IDENTICAL to the un-widened trade (risk-constant sizing).
    # sl_distance_pct_at_entry: the shipped stop distance (% of entry) after
    #   any widening — the trade's true initial R unit for BE-arm math.
    noise_floor_pct: float = 0.0
    noise_floor_widen_factor: float = 1.0
    sl_distance_pct_at_entry: float = 0.0

    # ---- Delivery retry tracking (router-internal, not shown to users) ----
    _delivery_retries: int = 0

    # ---- Consecutive momentum invalidation counter ----
    # Tracks how many consecutive poll cycles momentum has been below the
    # invalidation threshold.  Resets to 0 when momentum recovers above it.
    # Used by _check_invalidation() to require multiple consecutive readings
    # before declaring momentum exhaustion (reduces false kills from 1m pauses).
    momentum_invalidation_count: int = 0

    # ---- Signal Lifecycle Monitor state ----
    # Populated after the signal is posted to Telegram so the lifecycle
    # monitor has a baseline for regime/momentum comparisons.
    entry_regime: str = ""                        # 5m market regime when signal was opened
    entry_regime_15m: str = ""                    # 15m (higher-TF) regime at entry — exit-runner gate
    # How this pair got into the scan set at the moment the signal fired
    # (2026-07-30).  One of ``CORE`` (top-N by volume), ``MOVER_IGNITION``
    # (real-time !ticker@arr burst), ``MOVER_TOP24H`` (sustained 24h %-move),
    # ``SURGE`` (volume-surge promotion), or ``""`` when unknown.
    #
    # Why this is a field and not a lookup: promoted pairs produced 73 of the
    # last 100 delivered signals, and NOTHING recorded that they were promoted.
    # The closed-signal record carried 38 fields and not one of them could
    # answer "was this a core pair or a mover we admitted for six hours?" —
    # so the highest-volume path in the book could only be analysed through
    # setup_class as a proxy.  Admission is knowable exactly once, at scan
    # time, and the promotion has evicted itself long before the signal
    # closes; there is no honest backfill, so pre-fix records stay "".
    pair_admission: str = ""
    # Shadow would-rejects from ``dispatch_refinement`` (comma-separated rule
    # keys), stamped at the enqueue choke point. ``None`` = never evaluated
    # (a signal built before the stamp shipped); ``""`` = evaluated, nothing
    # flagged. The two must not share a value, or "never asked" reads as a
    # clean pass in the rule's outcome table.
    refine_flags: Optional[str] = None
    # Seconds between the pair's promotion and this signal — where in the hold
    # we entered.  ``-1.0`` means the pair was not a held mover (a core pair,
    # or a record written before this field existed); ``0.0`` is a real value
    # meaning the signal fired at the top of the hold, so the two must not
    # share a sentinel.  See scanner's stamp site for why there is no backfill.
    promotion_age_sec: float = -1.0
    # Which KIND of mover admitted the pair: signed 24h % change at promotion.
    # `None` = not a held mover, or the detector could not report it. The
    # promotion path stores `abs(change_pct)`, so this is the only carrier of
    # the sign — and a top gainer and a top loser are different trades.
    promotion_change_pct: Optional[float] = None
    atr_percentile_at_entry: float = 50.0         # ATR percentile (0-100) at entry — trail-width input
    atr_value_at_entry: float = 0.0               # Absolute ATR(14) value at entry — converts percentile to Binance callbackRate
    entry_momentum_slope: float = 0.0             # EMA slope at entry (% diff)
    last_lifecycle_check: Optional[datetime] = None  # UTC timestamp of last check
    lifecycle_alert_level: str = "GREEN"          # GREEN, YELLOW, RED

    # ---- Market-Context vector (src/market_context.py, Layer A) ----
    # Stamped by the scanner on every signal (observe-only in Phase 1): the
    # "what regime is it now" vector the Strategy×Context edge matrix and the
    # autonomous allocator route on.  Off the money path — nothing consumes
    # these to change live output yet.  Stringly-typed for clean serialisation.
    mc_session: str = ""                          # OVERLAP/NY/LONDON/ASIA/OFF_HOURS
    mc_is_weekend: bool = False
    mc_session_quality: float = 0.0               # 0-1 liquidity/edge proxy
    mc_phase: str = ""                            # Wyckoff: MARKUP/MARKDOWN/ACCUMULATION/...
    mc_volatility: str = ""                       # COMPRESSED/NORMAL/EXPANDED/CASCADE
    mc_funding: str = ""                          # NEUTRAL/CROWDED_*/EXTREME_*
    mc_rotation: str = ""                         # BTC_RISING/BTC_FALLING/BTC_NEUTRAL
    mc_btc_led: bool = False
    mc_cascade_active: bool = False
    mc_context_key: str = ""                      # composite key for the edge matrix
    mc_pair_cohort: str = ""                       # liquidity cohort (MAJOR/MIDCAP/ALTCOIN) for the Phase-5 cohort matrix

    # ---- Stop-geometry A/B stamp (src/geometry_ab.py, observe-only) ----
    # The would-be ATR/structure stop for this candidate — stamped so the
    # doctrine's geometry fix is measured on every signal before it is ever
    # applied.  Nothing consumes this to change the live stop (B7).
    geo_atr_stop: float = 0.0

    # ---- MTF confluence score (0-1, populated by scanner) ----
    mtf_score: float = 0.0

    # ---- Chart pattern names that confirmed the signal direction ----
    chart_pattern_names: str = ""

    # ---- Serialised regime context (ATR%ile, volume profile, ADX slope) ----
    regime_context: str = ""   # Serialised regime context for logging

    # ---- Latency tracking ----
    # detected_at: time.time() when channel.evaluate() first returned a non-None signal.
    # posted_at: time.time() when the signal was successfully delivered to Telegram.
    # enrichment_latency_ms: difference (ms) between detection and posting.
    detected_at: Optional[float] = None
    posted_at: Optional[float] = None
    enrichment_latency_ms: Optional[float] = None

    # ---- Confidence decay rate (item 19) ----
    # Set at signal creation based on regime. Used by confidence_decay.py.
    # 2.0 = volatile (goes stale quickly), 0.5 = quiet (holds longer), 1.0 = default
    confidence_decay_rate: float = 1.0

    @property
    def r_multiple(self) -> float:
        risk = abs(self.entry - self.stop_loss)
        if risk == 0:
            return 0.0
        return abs(self.tp1 - self.entry) / risk


class BaseChannel:
    """Abstract base for channel-specific strategy logic."""

    def __init__(self, config: ChannelConfig) -> None:
        self.config = config

    def _pass_basic_filters(self, spread_pct: float, volume_24h_usd: float) -> bool:
        """Return True if basic spread/volume filters pass."""
        return (
            check_spread(spread_pct, self.config.spread_max)
            and check_volume(volume_24h_usd, self.config.min_volume)
        )

    def _get_pair_adjusted_thresholds(
        self,
        profile: Optional[PairProfile],
    ) -> dict:
        """Return channel thresholds adjusted by a PairProfile.

        Applies the previously unused PairProfile multipliers (spread_max_mult,
        volume_min_mult, adx_min_mult) and per-pair RSI levels on top of the
        channel config defaults.  (Rec 2)

        Returns
        -------
        dict with ``spread_max``, ``min_volume``, ``adx_min``, ``rsi_ob``,
        ``rsi_os``, ``bb_touch_pct``.
        """
        cfg = self.config
        spread_max = cfg.spread_max
        min_volume = cfg.min_volume
        adx_min = cfg.adx_min
        rsi_ob = _DEFAULT_RSI_OB
        rsi_os = _DEFAULT_RSI_OS
        bb_touch_pct = _DEFAULT_BB_TOUCH_PCT

        if profile is not None:
            spread_max *= profile.spread_max_mult
            min_volume *= profile.volume_min_mult
            adx_min *= profile.adx_min_mult
            rsi_ob = profile.rsi_ob_level
            rsi_os = profile.rsi_os_level
            bb_touch_pct = profile.bb_touch_pct

        return {
            "spread_max": spread_max,
            "min_volume": min_volume,
            "adx_min": adx_min,
            "rsi_ob": rsi_ob,
            "rsi_os": rsi_os,
            "bb_touch_pct": bb_touch_pct,
        }

    def evaluate(
        self,
        symbol: str,
        candles: Dict[str, dict],
        indicators: Dict[str, dict],
        smc_data: dict,
        spread_pct: float,
        volume_24h_usd: float,
        regime: str = "",  # MarketRegime value string, e.g. "TRENDING_UP"
    ) -> Optional[Signal]:
        """Evaluate whether to emit a signal. Override in subclasses."""
        raise NotImplementedError


def compute_dynamic_sl_tp_ratios(
    base_tp_ratios: list,
    base_sl_mult: float,
    atr_percentile: float,
    regime: str,
    pair_tier: str = "MIDCAP",
) -> tuple:
    """Return (sl_multiplier, tp_ratios) adjusted for volatility, regime, and pair tier.

    Parameters
    ----------
    base_tp_ratios:
        Default TP ratios from channel config (e.g. [0.5, 1.0, 1.5]).
    base_sl_mult:
        Default SL multiplier (1.0 = no scaling).
    atr_percentile:
        Rolling ATR percentile 0–100 (from RegimeContext).
    regime:
        Current market regime string.
    pair_tier:
        "MAJOR", "MIDCAP", or "ALTCOIN".

    Returns
    -------
    (sl_multiplier, tp_ratios)
        sl_multiplier: float to multiply the ATR-based SL distance.
        tp_ratios: list of adjusted TP ratios.
    """
    # --- Volatility-percentile SL adjustment ---
    if atr_percentile >= 80:
        vol_sl_adj = 1.3    # Widen SL in high-vol environment
        vol_tp_adj = 1.25   # Wider TP targets too
    elif atr_percentile <= 20:
        vol_sl_adj = 0.8    # Tighter SL in low-vol
        vol_tp_adj = 0.75
    else:
        vol_sl_adj = 1.0
        vol_tp_adj = 1.0

    # --- Regime SL/TP adjustments ---
    regime_upper = regime.upper() if regime else ""
    regime_sl = {
        "TRENDING_UP": 1.0, "TRENDING_DOWN": 1.0,
        "RANGING": 0.9,      "QUIET": 0.85,
        "VOLATILE": 1.4,
    }.get(regime_upper, 1.0)

    # TP scaling: in trending regimes, boost TP3 (the runner target) by 20%.
    # In QUIET regime (~63% of cycles), use TP_QUIET_COMPRESSION_FACTOR (default
    # 0.6×) — per-signal data showed only 1% of signals hit TP1 with the prior
    # 0.9× compression, while 9 signals expired in profit at avg +1.39%. RANGING
    # retains the historical 0.9× compression.
    regime_tp = [1.0] * len(base_tp_ratios)
    if regime_upper in ("TRENDING_UP", "TRENDING_DOWN"):
        if len(regime_tp) >= 3:
            regime_tp[-1] = 1.2   # Boost only the runner TP
    elif regime_upper == "QUIET":
        regime_tp = [TP_QUIET_COMPRESSION_FACTOR] * len(base_tp_ratios)
    elif regime_upper == "RANGING":
        regime_tp = [0.9] * len(base_tp_ratios)
    elif regime_upper == "VOLATILE":
        regime_tp = [1.1] * len(base_tp_ratios)

    # --- Pair-tier SL widening ---
    tier_sl = {"MAJOR": 0.95, "MIDCAP": 1.0, "ALTCOIN": 1.20}.get(pair_tier, 1.0)

    # Combine all adjustments
    final_sl_mult = base_sl_mult * vol_sl_adj * regime_sl * tier_sl
    final_tp = [
        r * vol_tp_adj * regime_tp[i]
        for i, r in enumerate(base_tp_ratios)
    ]
    return final_sl_mult, final_tp


def build_channel_signal(
    config: ChannelConfig,
    symbol: str,
    direction: Direction,
    close: float,
    sl: float,
    tp1: float,
    tp2: float,
    tp3: float,
    sl_dist: float,
    id_prefix: str,
    atr_val: float = 0.0,
    vwap_price: float = 0.0,
    setup_class: str = "",
    bb_width_pct: Optional[float] = None,
    regime: str = "",
    atr_percentile: float = 50.0,
    pair_tier: str = "MIDCAP",
    candle_highs: Optional[list] = None,
    candle_lows: Optional[list] = None,
    candle_closes: Optional[list] = None,
) -> Optional[Signal]:
    """Shared signal construction for all scalp-family channels.

    Centralises Signal instantiation, DCA zone calculation, and direction-
    biased entry zone logic so that bug fixes propagate automatically to every
    channel that calls this helper.

    Parameters
    ----------
    bb_width_pct:
        Optional Bollinger Band width as a percentage of mid price.  Used only
        when ``DYNAMIC_SL_TP_ENABLED`` is ``False`` (legacy path) to stretch or
        compress TP ratios based on volatility regime.
    setup_class:
        Setup class string (e.g. "WHALE_MOMENTUM", "BREAKOUT_RETEST").  Used to
        set ``sig.setup_class`` and, together with ``regime``, to look up
        regime-aware signal parameters.
    regime:
        Market regime string (e.g. "TRENDING_UP", "RANGING", "VOLATILE").
        When provided alongside ``setup_class``, enables per-context signal
        parameter overrides via :func:`lookup_signal_params`.
    atr_percentile:
        Rolling ATR percentile 0–100 (from RegimeContext).  Used by the
        dynamic SL/TP computation path when ``DYNAMIC_SL_TP_ENABLED`` is
        ``True``.
    pair_tier:
        Pair classification tier: "MAJOR", "MIDCAP", or "ALTCOIN".  ALTCOIN
        pairs receive a wider SL multiplier to account for manipulation wicks.
    """
    if direction == Direction.LONG and sl >= close:
        return None
    if direction == Direction.SHORT and sl <= close:
        return None

    # Look up regime-aware parameters.  When setup_class or regime are empty
    # the lookup returns _DEFAULT which replicates the previous behaviour.
    params = lookup_signal_params(config.name, setup_class, regime)

    # Determine base TP ratios: use per-context override when available,
    # otherwise fall back to channel config.
    base_ratios = list(params.tp_ratios) if params.tp_ratios is not None else list(config.tp_ratios)

    if DYNAMIC_SL_TP_ENABLED:
        # Dynamic path: ATR-percentile + regime + pair-tier drive SL/TP adjustment.
        final_sl_mult, adj_ratios = compute_dynamic_sl_tp_ratios(
            base_ratios, params.sl_multiplier, atr_percentile, regime, pair_tier
        )
        sl_dist = sl_dist * final_sl_mult
    else:
        # Legacy path: apply static multiplier and bb_width adjustment.
        sl_dist = sl_dist * params.sl_multiplier
        if bb_width_pct is not None:
            if bb_width_pct > _HIGH_VOL_BB_WIDTH:
                adj_ratios = [r * params.vol_stretch_factor for r in base_ratios]
            elif bb_width_pct < _LOW_VOL_BB_WIDTH:
                adj_ratios = [r * params.vol_compress_factor for r in base_ratios]
            else:
                adj_ratios = list(base_ratios)
        else:
            adj_ratios = list(base_ratios)

    if direction == Direction.LONG:
        sl = close - sl_dist
    else:
        sl = close + sl_dist

    # Re-validate SL after applying multiplier.
    if direction == Direction.LONG and sl >= close:
        return None
    if direction == Direction.SHORT and sl <= close:
        return None

    # Compute TP levels from adj_ratios.
    # tp1/tp2/tp3 arguments are deprecated; TP is always computed from sl_dist here.
    if direction == Direction.LONG:
        tp1 = close + sl_dist * adj_ratios[0]
        tp2 = close + sl_dist * adj_ratios[1]
        tp3 = close + sl_dist * adj_ratios[2] if len(adj_ratios) > 2 else close + sl_dist * _DEFAULT_TP3_RATIO
    else:
        tp1 = close - sl_dist * adj_ratios[0]
        tp2 = close - sl_dist * adj_ratios[1]
        tp3 = close - sl_dist * adj_ratios[2] if len(adj_ratios) > 2 else close - sl_dist * _DEFAULT_TP3_RATIO

    # ── Structural SL/TP adjustment — MOVED, 2026-08-04 ──────────────────
    # A snap used to live here, guarded on ``candle_highs is not None``, under
    # a comment reading "this snap is shared by EVERY evaluator that passes
    # candle arrays".  No caller in the engine has ever passed that argument
    # (``grep -rn candle_highs src/`` matched only the parameter's own
    # definition), so the branch never executed — and it could not have helped
    # if it had: every evaluator overwrites ``sig.stop_loss`` / ``sig.tp1``
    # immediately after this function returns, so the snapped values would have
    # been discarded on the next line of the caller.
    #
    # It now runs in ``Scanner._enqueue_signal`` via ``src/structural_snap.py``,
    # which is the one point where the geometry is final — after the noise
    # floor, the predictive adjustment and the min-distance clamp.  The
    # ``candle_*`` parameters are retained because they are part of a public
    # signature, and are deliberately unused: there is one snap, and it is not
    # here.  See ``src/structural_snap.py`` for why.

    sig = Signal(
        channel=config.name,
        symbol=symbol,
        direction=direction,
        entry=close,
        stop_loss=round(sl, 8),
        tp1=round(tp1, 8),
        tp2=round(tp2, 8),
        tp3=round(tp3, 8),
        trailing_active=True,
        trailing_desc=_default_trailing_desc(config.trailing_atr_mult),
        confidence=0.0,
        ai_sentiment_label="",
        ai_sentiment_summary="",
        risk_label="Aggressive",
        timestamp=utcnow(),
        signal_id=f"{id_prefix}-{uuid.uuid4().hex[:8].upper()}",
        current_price=close,
        original_sl_distance=sl_dist,
    )

    if params.dca_enabled:
        dca_lower, dca_upper = compute_dca_zone(
            close, round(sl, 8), direction, config.dca_zone_range
        )
        sig.dca_zone_lower = dca_lower
        sig.dca_zone_upper = dca_upper
    sig.original_entry = close
    sig.original_tp1 = round(tp1, 8)
    sig.original_tp2 = round(tp2, 8)
    sig.original_tp3 = round(tp3, 8)
    sig.atr_val = atr_val
    if setup_class:
        sig.setup_class = setup_class

    # Override validity window when the params table specifies one.
    if params.validity_minutes is not None:
        sig.valid_for_minutes = params.validity_minutes

    # Direction-biased entry zone: LONGs bias below close (buy on dips),
    # SHORTs bias above close (sell on rallies).
    zone_width = (atr_val * 0.4) if atr_val > 0 else (sl_dist * 0.6)

    # Volume-weighted anchoring: blend zone centre toward VWAP when it is
    # close to the current price and available.
    if vwap_price > 0 and abs(vwap_price - close) < zone_width:
        zone_center = close * 0.6 + vwap_price * 0.4
    else:
        zone_center = close

    bias = params.entry_zone_bias
    if direction == Direction.LONG:
        sig.entry_zone_low = round(zone_center - zone_width * bias, 8)
        sig.entry_zone_high = round(zone_center + zone_width * (1.0 - bias), 8)
    else:
        sig.entry_zone_low = round(zone_center - zone_width * (1.0 - bias), 8)
        sig.entry_zone_high = round(zone_center + zone_width * bias, 8)

    # All evaluators pass close=current_price, so zone_center ≈ close and the
    # entry price is inside [zone_low, zone_high] by construction.  Mark as
    # filled immediately so auto-execute and SL/TP monitoring start from
    # dispatch rather than waiting for a candle-overlap check that races with
    # intrabar price movement.  Evaluators that genuinely need "wait for zone
    # fill" semantics (limit-order entry at a future level, entry != close)
    # must set entry_zone_filled = False explicitly after this call.
    sig.entry_zone_filled = True

    # Set confidence_decay_rate based on regime (item 19)
    regime_upper = regime.upper() if regime else ""
    if regime_upper == "VOLATILE":
        sig.confidence_decay_rate = 2.0  # Goes stale quickly
    elif regime_upper == "QUIET":
        sig.confidence_decay_rate = 0.5  # Holds longer
    else:
        sig.confidence_decay_rate = 1.0  # Default

    return sig
