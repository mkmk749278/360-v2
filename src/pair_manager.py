"""Dynamic pair management – auto-fetch top Spot & Futures pairs from Binance.

Pairs are refreshed every ``PAIR_FETCH_INTERVAL_HOURS`` using public REST
endpoints.  New pairs start with a reduced confidence cap until enough
historical data has been accumulated.  The pair universe is partitioned into
three tiers:

* **Tier 1** — Core (top ``TIER1_PAIR_COUNT`` by volume): full scan every
  cycle, all channels, WebSocket + order book.
* **Tier 2** — Discovery (rank ``TIER1_PAIR_COUNT``–``TIER2_PAIR_COUNT`` by
  volume): scan every N cycles, SWING + SPOT channels only, REST klines.
* **Tier 3** — Full Universe (all remaining USDT pairs): lightweight volume /
  momentum scan on a time-gated interval; auto-promoted to Tier 2 on volume
  surges.
"""

from __future__ import annotations

import asyncio
import itertools
from dataclasses import dataclass, field
from enum import Enum
from typing import AbstractSet, Dict, List, Optional, Tuple

import time

from config import (
    PAIR_FETCH_INTERVAL_HOURS,
    PAIR_OVERRIDES,
    PAIR_PROFILES,
    PAIR_PRUNE_ENABLED,
    PAIR_TIER_MAP,
    PairProfile,
    TIER1_PAIR_COUNT,
    TIER2_PAIR_COUNT,
    TIER3_VOLUME_SURGE_MULTIPLIER,
    TOP_PAIRS_COUNT,
    TOP50_FUTURES_COUNT,
    TOP50_FUTURES_ONLY,
    TOP50_UPDATE_INTERVAL_SECONDS,
)
from src.binance import BinanceClient
from src.execution.symbol_filters import is_tradfi_perp
from src.binance_weights import weight_for
from src.utils import get_logger

log = get_logger("pair_manager")

# Stablecoin-vs-stablecoin pairs produce no tradeable signal: the spread
# alone exceeds the entire TP range.  These pairs appear near the top of
# volume rankings so they must be explicitly excluded.
_STABLECOIN_BLACKLIST: frozenset = frozenset({
    "USDCUSDT", "BUSDUSDT", "TUSDUSDT", "USDPUSDT", "FDUSDUSDT",
    # (EURUSDT is FX, not a stablecoin — it lives in _NON_CRYPTO_BLACKLIST
    # below.  It was listed in both sets, which the union hid.)
    "USD1USDT", "DAIUSDT", "USDCBUSD", "USDTDAI",
    # USD-pegged stablecoins that produce untradeable signals against USDT
    "RLUSDUSDT", "PYUSDUSDT", "USDDUSDT", "GUSDUSDT",
    "FRAXUSDT", "LUSDUSDT", "SUSDUSDT", "CUSDUSDT",
})

# Commodity / non-crypto perpetual pairs.  Binance lists synthetic
# tokenised gold, silver, oil, equity-index and FX perpetuals that share
# our /USDT margin pool but trade on traditional-market dynamics — gold
# 24/5 with London/NY session liquidity, FX driven by macro releases,
# equity indices following stock-market hours.  Our scoring + chartist-
# eye stack assumes 24/7 crypto microstructure; these pairs systematically
# mis-score and produce sub-quality signals.  Excluded from every fetch
# path so they never enter the scanning universe regardless of volume.
_NON_CRYPTO_BLACKLIST: frozenset = frozenset({
    # Tokenised precious metals
    "XAUUSDT", "XAGUSDT", "PAXGUSDT",
    # Tokenised oil / commodities
    "WTIUSDT", "BRENTUSDT", "USOILUSDT",
    # Tokenised FX (carry traditional-market dynamics)
    "EURUSDT", "GBPUSDT", "JPYUSDT", "AUDUSDT", "CHFUSDT",
    # Tokenised equity indices / stocks
    "SPXUSDT", "NDXUSDT", "DJIAUSDT", "TSLAUSDT", "AAPLUSDT",
    "GOOGLUSDT", "MSFTUSDT", "AMZNUSDT", "NVDAUSDT", "METAUSDT",
    # Tokenised stocks / ETFs observed in the live top-75 universe
    # (monitor-logs, 2026-06). Excluded at SELECTION time — not just at
    # scan time — so they don't consume top-N slots and leave the engine
    # scanning fewer than TOP50_FUTURES_COUNT real crypto pairs.  See
    # docs/SYMBOL_CLASS_RESEARCH_2026_05_23.md (Class C).
    "QQQUSDT",                              # Nasdaq-100 ETF
    "AVGOUSDT", "INTCUSDT", "MUUSDT", "SKHYNIXUSDT", "DRAMUSDT",  # semis
    "CRCLUSDT", "CLUSDT",                   # Circle, Colgate
    "EWYUSDT",                              # iShares MSCI South Korea ETF
    # Tokenised stocks observed entering via MOVER PROMOTION (#666 admits
    # from the whole !ticker@arr board) in the 2026-07-01..03 signal book —
    # emitted to the paid channel and dominating the EXPIRED_NO_FILL sweep.
    "SAMSUNGUSDT",                          # Samsung Electronics
    "HOODUSDT",                             # Robinhood
    "COINUSDT",                             # Coinbase
    "QCOMUSDT",                             # Qualcomm
    "PLTRUSDT",                             # Palantir
    "SNDKUSDT",                             # SanDisk
    "RKLBUSDT",                             # Rocket Lab
    "ASTSUSDT",                             # AST SpaceMobile
    "AXTIUSDT",                             # AXT Inc
    "LITEUSDT",                             # Lumentum (NYSE: LITE)
    "ARMUSDT",                              # Arm Holdings
    "MRVLUSDT",                             # Marvell
    "XPTUSDT",                              # tokenised platinum (metal)
    # 2026-07-18: Western Digital stock perp reached a paid user's
    # auto-trade (Binance -4411 "sign TradFi-Perps agreement").  Kept
    # here as an immediate floor; the structural TRADIFI_PERPETUAL
    # filter (see is_tradfi_perp below) is what stops the next new
    # stock perp without a human editing this list.
    "WDCUSDT",                              # Western Digital
    # 2026-07-30: five more stock/ETF perps found in the LIVE delivered
    # signal book (monitor-logs signals_last100), every one admitted through
    # MOVER PROMOTION, which never called ``is_tradfi_perp`` at all.  Seven
    # delivered signals, mean −1.50%, zero TP hits, all seven stopped out.
    # The structural gate (``symbol_filters.crypto_perp_admission``) is what
    # now stops the next one; these stay as the documented floor.
    "SMCIUSDT",                             # Super Micro Computer
    "SOXSUSDT",                             # Direxion Daily Semiconductor Bear 3X
    "IBMUSDT",                              # IBM
    "NOKUSDT",                              # Nokia
    "LRCXUSDT",                             # Lam Research
})

# Combined blacklist used by every fetch path.  Easier to reason about
# one set than to remember to extend two filters at every call site.
_PAIR_BLACKLIST: frozenset = _STABLECOIN_BLACKLIST | _NON_CRYPTO_BLACKLIST

# The static blacklist above is a name-by-name floor; it silently admits
# any NEW stock perp Binance lists until a human adds the ticker.  The
# durable filter is structural: ``symbol_filters.is_tradfi_perp`` reads
# Binance's own ``contractType == TRADIFI_PERPETUAL`` marker, captured on
# the exchangeInfo refresh that module already runs.  That refresh is
# kicked off at boot by the bootstrap, but a pair fetch can race ahead of
# it — so when the metadata cache is still empty we populate it once here
# (reusing our own futures client; the result is process-global and shared
# with the order path, so it's the same single exchangeInfo pull, not a
# per-cycle duplicate).  Retries are guarded to this cadence so an empty /
# failing exchangeInfo never re-fetches on every 90s top-50 cycle.
_SYMBOL_META_RETRY_S: int = 6 * 3600


def _signed_change_pct(ticker: Dict) -> Optional[float]:
    """Return Binance's ``priceChangePercent`` **with its sign**, or ``None``.

    Absence and zero are different facts — a ticker that did not report the
    field is not a pair that moved 0.00% — so this refuses rather than
    defaulting.  Its absolute value is what ``volatility_24h`` keeps, for the
    rank score and the mover threshold; this keeps the half those two throw
    away, which is the half every display consumer actually wants.
    """
    raw = ticker.get("priceChangePercent")
    if raw is None or raw == "":
        return None
    try:
        return float(raw)
    except (TypeError, ValueError):
        return None


def classify_pair_tier(symbol: str, volume_24h_usd: float = 0.0) -> PairProfile:
    """Return the PairProfile for a given symbol.

    Falls back to volume-based heuristic for unlisted pairs:
    - volume >= $500M/day → MAJOR
    - volume >= $50M/day  → MIDCAP
    - otherwise           → ALTCOIN

    Symbol-specific overrides from ``PAIR_OVERRIDES`` are merged on top
    of the tier baseline so that individual pairs can have custom
    thresholds while inheriting defaults from their tier.
    """
    tier = PAIR_TIER_MAP.get(symbol.upper())
    if tier is None:
        if volume_24h_usd >= 500_000_000:
            tier = "MAJOR"
        elif volume_24h_usd >= 50_000_000:
            tier = "MIDCAP"
        else:
            tier = "ALTCOIN"

    base = PAIR_PROFILES[tier]
    overrides = PAIR_OVERRIDES.get(symbol.upper())
    if not overrides:
        return base

    # Merge symbol-specific overrides on top of the tier baseline.
    merged = {f.name: getattr(base, f.name) for f in base.__dataclass_fields__.values()}
    merged.update(overrides)
    return PairProfile(**merged)


class PairTier(str, Enum):
    """Volume-ranked tier classification for the active pair universe."""
    TIER1 = "TIER1"  # Core — full scan every cycle, all channels, WS + OB
    TIER2 = "TIER2"  # Discovery — periodic scan, SWING+SPOT only, REST
    TIER3 = "TIER3"  # Universe — lightweight scan, auto-promote on volume surge


@dataclass
class PairInfo:
    symbol: str
    market: str  # "spot" or "futures"
    base_asset: str = ""
    quote_asset: str = ""
    volume_24h_usd: float = 0.0
    is_new: bool = True
    candle_counts: Dict[str, int] = field(default_factory=dict)
    tier: PairTier = PairTier.TIER1
    volatility_24h: float = 0.0       # 24h price change % (absolute)
    #: The same 24h move **with its sign**, or ``None`` where the source did not
    #: report one.  ``volatility_24h`` is deliberately absolute — the rank score
    #: normalises by it and the mover threshold compares ``>= MIN_PCT`` against
    #: it, and both are magnitude questions.  But every *display* consumer wants
    #: the sign, and taking ``abs()`` at the only place it exists means no
    #: surface downstream can tell a pair up 30% from one down 30%: ops rendered
    #: a signed promotion stamp beside this field's absolute value, both labelled
    #: "24h Δ%", so one row read "top loser −15.3%" next to "15.3%".  Three
    #: states, never two: ``None`` is "not reported", never 0.0.
    change_24h_signed_pct: Optional[float] = None
    spread_avg: float = 0.0           # Average bid-ask spread %
    rank_score: float = 0.0           # Composite ranking score


class PairManager:
    """Fetches and maintains the active pair universe."""

    def __init__(self) -> None:
        self.pairs: Dict[str, PairInfo] = {}
        self._spot_client = BinanceClient("spot")
        self._futures_client = BinanceClient("futures")
        # Previous 24h volume per symbol — used for Tier 3 volume surge detection.
        self._prev_volumes: Dict[str, float] = {}
        # Historical pair metrics for analytics.
        self._pair_metrics_history: Dict[str, List[Dict]] = {}
        # Top-50 futures cache (PR1): cached list + last refresh timestamp.
        self._top50_futures_cache: List[str] = []
        self._top50_last_refresh: float = 0.0
        # Last time we self-populated exchangeInfo metadata (TradFi-Perps
        # deny-set + per-symbol filters) because the bootstrap refresh
        # hadn't run yet.  Guards the retry cadence (see _SYMBOL_META_RETRY_S).
        self._symbol_meta_last_attempt: Optional[float] = None
        # Symbols another subsystem has explicitly parked in this universe and
        # is still using — see :meth:`hold_symbol`.  Never pruned.
        self._held_symbols: AbstractSet[str] = set()

    # ------------------------------------------------------------------
    # Externally-held symbols (scanner mover promotions)
    # ------------------------------------------------------------------
    #
    # The scanner admits movers from OUTSIDE the top-N (``!ticker@arr`` sees
    # the whole board) by synthesising a TIER3 ``PairInfo`` straight into
    # ``self.pairs``, and holds them for ``MOVER_PROMOTION_TTL_SEC`` (6 h).
    # Every prune path here walked ``self.pairs`` and deleted anything absent
    # from the fresh top-N — with no idea those entries were on loan.  The
    # refresh cadence is ALSO 6 h (``PAIR_FETCH_INTERVAL_HOURS``), so a mover
    # promoted at a uniformly random point in the cycle lost a mean ~50% of
    # its window, and the loss was silent by construction: the scanner kept
    # the symbol in ``_mover_promoted_pairs`` (so it never re-admitted it,
    # and it kept consuming promotion budget) while the scan-set builder
    # dropped it on a ``pair_mgr.pairs.get(...) is not None`` guard with no
    # else-branch (2026-07-30).
    #
    # A hold is a claim, not a hint: the holder owns release.

    #: Class-level default so "is this symbol held?" is answerable on **any**
    #: instance, including the ``__new__``-constructed ones in the test suite.
    #: A prune predicate that can raise ``AttributeError`` is not a predicate —
    #: and this one guards the money path's scan set.
    _held_symbols: AbstractSet[str] = frozenset()

    def hold_symbol(self, symbol: str) -> None:
        """Protect *symbol* from every prune path until released."""
        held = self.__dict__.get("_held_symbols")
        if not isinstance(held, set):
            held = set(self._held_symbols)
            self._held_symbols = held  # type: ignore[assignment]
        held.add(symbol)

    def release_symbol(self, symbol: str) -> None:
        """Drop the prune protection previously taken by :meth:`hold_symbol`."""
        held = self.__dict__.get("_held_symbols")
        if isinstance(held, set):
            held.discard(symbol)

    def held_symbols(self) -> List[str]:
        """Sorted snapshot of currently-held symbols (diagnostics + probes)."""
        return sorted(self._held_symbols)

    # ------------------------------------------------------------------
    # Public helpers
    # ------------------------------------------------------------------

    @property
    def symbols(self) -> List[str]:
        return list(self.pairs.keys())

    @property
    def spot_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.market == "spot"]

    @property
    def futures_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.market == "futures"]

    @property
    def tier1_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.tier == PairTier.TIER1]

    @property
    def tier2_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.tier == PairTier.TIER2]

    @property
    def tier3_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.tier == PairTier.TIER3]

    def get_tiered_pairs(self) -> Dict[str, List[str]]:
        """Return pairs categorized into scanning tiers.

        Returns
        -------
        Dict[str, List[str]]
            Dictionary with keys ``"tier1"``, ``"tier2"``, ``"tier3"`` mapping
            to lists of symbols in each scanning tier.
        """
        return {
            "tier1": self.tier1_symbols,
            "tier2": self.tier2_symbols,
            "tier3": self.tier3_symbols,
        }

    @property
    def tier1_spot_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.tier == PairTier.TIER1 and p.market == "spot"]

    @property
    def tier1_futures_symbols(self) -> List[str]:
        return [s for s, p in self.pairs.items() if p.tier == PairTier.TIER1 and p.market == "futures"]

    def has_enough_history(self, symbol: str, min_candles: int = 500) -> bool:
        info = self.pairs.get(symbol)
        if info is None:
            return False
        return all(v >= min_candles for v in info.candle_counts.values()) if info.candle_counts else False

    def record_candles(self, symbol: str, timeframe: str, count: int) -> None:
        if symbol in self.pairs:
            self.pairs[symbol].candle_counts[timeframe] = count
            total = sum(self.pairs[symbol].candle_counts.values())
            if total >= 500:
                self.pairs[symbol].is_new = False

    # ------------------------------------------------------------------
    # Fetch from Binance
    # ------------------------------------------------------------------

    async def _ensure_symbol_metadata(self) -> None:
        """Guarantee exchangeInfo-derived symbol metadata is loaded before
        we build the universe.

        The ``/fapi/v1/ticker/24hr`` payload every fetch path uses carries
        no ``contractType``, so the TradFi-Perps deny-set comes from
        ``symbol_filters`` (which pulls ``/fapi/v1/exchangeInfo``).  The
        bootstrap kicks that off at boot, but a pair fetch can race ahead
        of it; when the cache is still empty we populate it once here using
        our own futures client.  Cheap and cached — a real fetch happens at
        most once per ``_SYMBOL_META_RETRY_S`` from this path, and normally
        never, because the bootstrap task wins the race.  Never raises."""
        from src.execution import symbol_filters
        if symbol_filters.all_cached_symbols():
            return
        # Only self-drive an exchangeInfo fetch behind a real client.  Unit
        # tests inject a MagicMock and pre-seed symbol_filters directly, so
        # there's nothing to fetch and a mock ``fetch_exchange_info`` isn't
        # awaitable.
        if not isinstance(self._futures_client, BinanceClient):
            return
        now = time.monotonic()
        # ``None``, never 0.0: monotonic() is host uptime, so on a box that has
        # just rebooted "now - 0" is under six hours and this returned without
        # ever asking. 2026-12-21: the universe was built blind and ten stock
        # and commodity perps were scanned until the next refresh.
        last = self._symbol_meta_last_attempt
        if last is not None and (now - last) < _SYMBOL_META_RETRY_S:
            return
        self._symbol_meta_last_attempt = now
        try:
            await symbol_filters.refresh_filters(self._futures_client)
        except Exception as exc:
            log.warning("pair_manager: exchangeInfo metadata refresh failed: %s", exc)

    async def fetch_top_spot_pairs(self, limit: int = TOP_PAIRS_COUNT) -> List[PairInfo]:
        """Fetch top *limit* USDT spot pairs by 24h volume."""
        pairs: List[PairInfo] = []
        await self._ensure_symbol_metadata()
        try:
            data = await self._spot_client._get("/api/v3/ticker/24hr", weight=weight_for("/api/v3/ticker/24hr"))
            if data is None:
                log.warning("Spot ticker fetch returned no data")
                return pairs

            usdt_pairs = [
                t for t in data
                if t.get("symbol", "").endswith("USDT")
                and t.get("symbol", "") not in _PAIR_BLACKLIST
                and not is_tradfi_perp(t.get("symbol", ""))
                and float(t.get("quoteVolume", 0)) > 0
            ]
            usdt_pairs.sort(key=lambda t: float(t["quoteVolume"]), reverse=True)

            for t in usdt_pairs[:limit]:
                sym = t["symbol"]
                pairs.append(PairInfo(
                    symbol=sym,
                    market="spot",
                    base_asset=sym.replace("USDT", ""),
                    quote_asset="USDT",
                    volume_24h_usd=float(t.get("quoteVolume", 0)),
                ))
        except Exception as exc:
            log.error("fetch_top_spot_pairs error: %s", exc)
        return pairs

    async def fetch_top_futures_pairs(self, limit: int = TOP_PAIRS_COUNT) -> List[PairInfo]:
        """Fetch top *limit* USDT-M futures pairs by 24h volume."""
        pairs: List[PairInfo] = []
        await self._ensure_symbol_metadata()
        try:
            data = await self._futures_client._get("/fapi/v1/ticker/24hr", weight=weight_for("/fapi/v1/ticker/24hr"))
            if data is None:
                log.warning("Futures ticker fetch returned no data")
                return pairs

            usdt_pairs = [
                t for t in data
                if t.get("symbol", "").endswith("USDT")
                and t.get("symbol", "") not in _PAIR_BLACKLIST
                and not is_tradfi_perp(t.get("symbol", ""))
                and float(t.get("quoteVolume", 0)) > 0
            ]
            usdt_pairs.sort(key=lambda t: float(t["quoteVolume"]), reverse=True)

            for t in usdt_pairs[:limit]:
                sym = t["symbol"]
                pairs.append(PairInfo(
                    symbol=sym,
                    market="futures",
                    base_asset=sym.replace("USDT", ""),
                    quote_asset="USDT",
                    volume_24h_usd=float(t.get("quoteVolume", 0)),
                    volatility_24h=abs(float(t.get("priceChangePercent", 0))),
                    change_24h_signed_pct=_signed_change_pct(t),
                ))
        except Exception as exc:
            log.error("fetch_top_futures_pairs error: %s", exc)
        return pairs

    async def fetch_all_spot_pairs(self) -> List[PairInfo]:
        """Fetch **all** USDT spot pairs by 24h volume (no limit slice).

        Unlike :meth:`fetch_top_spot_pairs`, this method returns the complete
        sorted list so that the tier classification can assign every pair a
        volume rank.  It is used exclusively by :meth:`refresh_pairs`.
        """
        pairs: List[PairInfo] = []
        await self._ensure_symbol_metadata()
        try:
            data = await self._spot_client._get("/api/v3/ticker/24hr", weight=weight_for("/api/v3/ticker/24hr"))
            if data is None:
                log.warning("Spot ticker fetch returned no data")
                return pairs

            usdt_pairs = [
                t for t in data
                if t.get("symbol", "").endswith("USDT")
                and t.get("symbol", "") not in _PAIR_BLACKLIST
                and not is_tradfi_perp(t.get("symbol", ""))
                and float(t.get("quoteVolume", 0)) > 0
            ]
            usdt_pairs.sort(key=lambda t: float(t["quoteVolume"]), reverse=True)

            for t in usdt_pairs:
                sym = t["symbol"]
                pairs.append(PairInfo(
                    symbol=sym,
                    market="spot",
                    base_asset=sym.replace("USDT", ""),
                    quote_asset="USDT",
                    volume_24h_usd=float(t.get("quoteVolume", 0)),
                ))
        except Exception as exc:
            log.error("fetch_all_spot_pairs error: %s", exc)
        return pairs

    async def fetch_all_futures_pairs(self) -> List[PairInfo]:
        """Fetch **all** USDT-M futures pairs by 24h volume (no limit slice).

        Like :meth:`fetch_all_spot_pairs`, this returns every pair so that
        :meth:`refresh_pairs` can classify the full universe into tiers.
        """
        pairs: List[PairInfo] = []
        await self._ensure_symbol_metadata()
        try:
            data = await self._futures_client._get("/fapi/v1/ticker/24hr", weight=weight_for("/fapi/v1/ticker/24hr"))
            if data is None:
                log.warning("Futures ticker fetch returned no data")
                return pairs

            usdt_pairs = [
                t for t in data
                if t.get("symbol", "").endswith("USDT")
                and t.get("symbol", "") not in _PAIR_BLACKLIST
                and not is_tradfi_perp(t.get("symbol", ""))
                and float(t.get("quoteVolume", 0)) > 0
            ]
            usdt_pairs.sort(key=lambda t: float(t["quoteVolume"]), reverse=True)

            for t in usdt_pairs:
                sym = t["symbol"]
                pairs.append(PairInfo(
                    symbol=sym,
                    market="futures",
                    base_asset=sym.replace("USDT", ""),
                    quote_asset="USDT",
                    volume_24h_usd=float(t.get("quoteVolume", 0)),
                    volatility_24h=abs(float(t.get("priceChangePercent", 0))),
                    change_24h_signed_pct=_signed_change_pct(t),
                ))
        except Exception as exc:
            log.error("fetch_all_futures_pairs error: %s", exc)
        return pairs

    async def refresh_pairs(
        self,
        market: Optional[str] = None,
        count: Optional[int] = None,
    ) -> Tuple[List[str], List[str]]:
        """Refresh the active pair universe with tiered classification.

        Fetches **all** available USDT pairs from Binance, classifies them
        into three tiers based on 24h volume ranking, and optionally prunes
        pairs that are no longer present on the exchange.

        Parameters
        ----------
        market:
            ``"spot"``, ``"futures"``, or ``None`` (both).
        count:
            Unused — kept for backward API compatibility.  Tier boundaries are
            now controlled by ``TIER1_PAIR_COUNT`` and ``TIER2_PAIR_COUNT``.

        Returns
        -------
        Tuple[List[str], List[str]]
            ``(new_symbols, removed_symbols)`` where *new_symbols* are symbols
            added to the universe this refresh cycle and *removed_symbols* are
            symbols that were pruned because they no longer appear in the
            exchange response (requires ``PAIR_PRUNE_ENABLED=true``).
        """
        log.info("Refreshing pair universe (market=%s) …", market)

        # When TOP50_FUTURES_ONLY, only fetch and register top-50 futures
        if TOP50_FUTURES_ONLY:
            await self.refresh_top50_futures()
            return ([], [])

        if market == "spot":
            spot_raw = await self.fetch_all_spot_pairs()
            futures_raw: List[PairInfo] = []
        elif market == "futures":
            spot_raw = []
            futures_raw = await self.fetch_all_futures_pairs()
        else:
            spot_raw, futures_raw = await asyncio.gather(
                self.fetch_all_spot_pairs(),
                self.fetch_all_futures_pairs(),
            )

        # Build a rank-ordered list of ALL fetched symbols for tier assignment.
        # Futures are given priority over spot at the same volume rank so that
        # perpetual contracts (higher OI data availability) reach Tier 1.
        all_fetched: List[PairInfo] = []
        seen_in_fetch: set = set()

        # Merge: futures first (higher data quality), then spot
        # Merge: futures first (higher data quality), then spot
        for p in itertools.chain(futures_raw, spot_raw):
            if p.symbol not in seen_in_fetch:
                seen_in_fetch.add(p.symbol)
                all_fetched.append(p)

        # Classify tiers by volume rank.
        for rank, p in enumerate(all_fetched):
            if rank < TIER1_PAIR_COUNT:
                p.tier = PairTier.TIER1
            elif rank < TIER2_PAIR_COUNT:
                p.tier = PairTier.TIER2
            else:
                p.tier = PairTier.TIER3

        # --- Update the active pair universe ---
        new_symbols: List[str] = []
        for p in all_fetched:
            if p.symbol not in self.pairs:
                new_symbols.append(p.symbol)
                self.pairs[p.symbol] = p
            else:
                # Update mutable fields; preserve historical tracking fields.
                self._prev_volumes[p.symbol] = self.pairs[p.symbol].volume_24h_usd
                self.pairs[p.symbol].volume_24h_usd = p.volume_24h_usd
                self.pairs[p.symbol].tier = p.tier

        # --- Prune delisted / dropped pairs ---
        removed_symbols: List[str] = []
        if PAIR_PRUNE_ENABLED and seen_in_fetch:
            stale = [
                sym for sym in self.pairs
                if sym not in seen_in_fetch and sym not in self._held_symbols
            ]
            for sym in stale:
                removed_symbols.append(sym)
                del self.pairs[sym]
                self._prev_volumes.pop(sym, None)
            if removed_symbols:
                log.info(
                    "Pruned %d stale pairs: %s%s",
                    len(removed_symbols),
                    removed_symbols[:10],
                    " …" if len(removed_symbols) > 10 else "",
                )

        tier_counts = {
            PairTier.TIER1: sum(1 for p in self.pairs.values() if p.tier == PairTier.TIER1),
            PairTier.TIER2: sum(1 for p in self.pairs.values() if p.tier == PairTier.TIER2),
            PairTier.TIER3: sum(1 for p in self.pairs.values() if p.tier == PairTier.TIER3),
        }
        log.info(
            "Pair refresh done – total %d pairs (%d new, %d removed) "
            "[T1=%d T2=%d T3=%d]",
            len(self.pairs), len(new_symbols), len(removed_symbols),
            tier_counts[PairTier.TIER1], tier_counts[PairTier.TIER2], tier_counts[PairTier.TIER3],
        )
        return new_symbols, removed_symbols

    def check_promotions(self) -> List[str]:
        """Check Tier 3 pairs for volume surges and promote them to Tier 2.

        A pair is promoted when its current 24h volume exceeds
        ``TIER3_VOLUME_SURGE_MULTIPLIER`` × its recorded previous volume.
        Promoted pairs are immediately assigned :attr:`PairTier.TIER2` so that
        the scanner picks them up on the next Tier 2 scan cycle.

        Returns
        -------
        List[str]
            Symbols that were promoted from Tier 3 → Tier 2.
        """
        promoted: List[str] = []
        for sym, info in self.pairs.items():
            if info.tier != PairTier.TIER3:
                continue
            prev_vol = self._prev_volumes.get(sym, 0.0)
            if prev_vol > 0 and info.volume_24h_usd >= prev_vol * TIER3_VOLUME_SURGE_MULTIPLIER:
                info.tier = PairTier.TIER2
                promoted.append(sym)
                log.info(
                    "Promoted %s Tier 3 → Tier 2 (vol surge: $%,.0f → $%,.0f, ×%.1f)",
                    sym, prev_vol, info.volume_24h_usd,
                    info.volume_24h_usd / prev_vol,
                )
        return promoted

    async def run_periodic_refresh(self) -> None:
        """Infinite loop that refreshes pairs every N hours."""
        while True:
            await self.refresh_pairs()
            await asyncio.sleep(PAIR_FETCH_INTERVAL_HOURS * 3600)

    # ------------------------------------------------------------------
    # Dynamic pair ranking and scoring
    # ------------------------------------------------------------------

    def rank_pairs(
        self,
        volume_weight: float = 0.5,
        volatility_weight: float = 0.3,
        liquidity_weight: float = 0.2,
    ) -> List[str]:
        """Rank all active pairs by a composite score of volume, volatility, and liquidity.

        Higher scores indicate pairs that are more suitable for scalping:
        high volume (tight spreads), moderate volatility (tradeable moves),
        and good liquidity (execution quality).

        Parameters
        ----------
        volume_weight:
            Weight for the volume component (0–1).
        volatility_weight:
            Weight for the volatility component (0–1).
        liquidity_weight:
            Weight for the liquidity / spread component (0–1).

        Returns
        -------
        List[str]
            Symbols sorted by rank score (best first).
        """
        if not self.pairs:
            return []

        max_vol = max((p.volume_24h_usd for p in self.pairs.values()), default=1.0)
        max_vol = max(max_vol, 1.0)
        max_volatility = max(
            (p.volatility_24h for p in self.pairs.values()), default=1.0
        )
        max_volatility = max(max_volatility, 0.01)

        for info in self.pairs.values():
            vol_score = info.volume_24h_usd / max_vol
            # Moderate volatility is best: penalise both extremes
            if max_volatility > 0:
                vol_norm = info.volatility_24h / max_volatility
                volatility_score = 1.0 - abs(vol_norm - 0.5) * 2.0
            else:
                volatility_score = 0.5
            # Lower spread = better liquidity
            liq_score = max(0.0, 1.0 - info.spread_avg * 100.0) if info.spread_avg > 0 else 0.5

            info.rank_score = (
                vol_score * volume_weight
                + volatility_score * volatility_weight
                + liq_score * liquidity_weight
            )

        ranked = sorted(self.pairs.keys(), key=lambda s: self.pairs[s].rank_score, reverse=True)
        return ranked

    def get_top_ranked_pairs(self, n: int = 20) -> List[str]:
        """Return the top *n* pairs by composite rank score.

        Calls :meth:`rank_pairs` internally to recompute scores.
        """
        ranked = self.rank_pairs()
        return ranked[:n]

    def update_pair_volatility(self, symbol: str, volatility_24h: float) -> None:
        """Update the 24h volatility for a specific pair.

        Parameters
        ----------
        symbol:
            Trading pair.
        volatility_24h:
            Absolute 24h price change percentage.
        """
        if symbol in self.pairs:
            self.pairs[symbol].volatility_24h = volatility_24h

    def update_pair_spread(self, symbol: str, spread_avg: float) -> None:
        """Update the average spread for a specific pair.

        Parameters
        ----------
        symbol:
            Trading pair.
        spread_avg:
            Average bid-ask spread as a decimal (e.g. 0.001 = 0.1%).
        """
        if symbol in self.pairs:
            self.pairs[symbol].spread_avg = spread_avg

    def record_pair_metrics(self, symbol: str) -> None:
        """Snapshot current metrics for a pair into the history store.

        Used for analytics and historical analysis of pair behaviour.
        """
        info = self.pairs.get(symbol)
        if info is None:
            return
        snapshot = {
            "timestamp": time.time(),
            "volume_24h_usd": info.volume_24h_usd,
            "volatility_24h": info.volatility_24h,
            "spread_avg": info.spread_avg,
            "tier": info.tier.value,
            "rank_score": info.rank_score,
        }
        self._pair_metrics_history.setdefault(symbol, []).append(snapshot)
        # Cap history at 500 entries per pair
        if len(self._pair_metrics_history[symbol]) > 500:
            self._pair_metrics_history[symbol] = self._pair_metrics_history[symbol][-500:]

    def get_pair_metrics_history(self, symbol: str) -> List[Dict]:
        """Return the stored metric snapshots for a pair."""
        return list(self._pair_metrics_history.get(symbol, []))

    def detect_volume_spikes(self, multiplier: float = 3.0) -> List[str]:
        """Detect pairs with sudden volume spikes.

        A pair is flagged when its current 24h volume exceeds
        *multiplier* × its previous recorded volume.

        Parameters
        ----------
        multiplier:
            Volume increase factor to trigger a spike detection.

        Returns
        -------
        List[str]
            Symbols with detected volume spikes.
        """
        spiked: List[str] = []
        for sym, info in self.pairs.items():
            prev = self._prev_volumes.get(sym, 0.0)
            if prev > 0 and info.volume_24h_usd >= prev * multiplier:
                spiked.append(sym)
                log.info(
                    "Volume spike detected: %s ($%,.0f → $%,.0f, ×%.1f)",
                    sym, prev, info.volume_24h_usd,
                    info.volume_24h_usd / prev,
                )
        return spiked

    # ------------------------------------------------------------------
    # Integrated watchlist management (PR: Dynamic Pair Selection)
    # ------------------------------------------------------------------

    def update_watchlist(
        self,
        top_n: int = 50,
        volume_spike_multiplier: float = 3.0,
    ) -> Dict[str, List[str]]:
        """Update the active watchlist by combining ranking and volume spikes.

        This method integrates multiple pair selection signals:
        1. Top N pairs by composite rank score (volume + volatility + liquidity)
        2. Pairs with sudden volume spikes (regardless of rank)
        3. De-duplicated combined list

        Parameters
        ----------
        top_n:
            Number of top-ranked pairs to include.
        volume_spike_multiplier:
            Volume surge factor for spike detection.

        Returns
        -------
        Dict with keys:
            ``"top_ranked"``: Top N pairs by score.
            ``"volume_spikes"``: Pairs with volume spikes.
            ``"watchlist"``: Combined de-duplicated watchlist.
        """
        top_ranked = self.get_top_ranked_pairs(n=top_n)
        spiked = self.detect_volume_spikes(multiplier=volume_spike_multiplier)

        # Combine and de-duplicate: ranked pairs first, then spike additions
        seen = set(top_ranked)
        combined = list(top_ranked)
        for sym in spiked:
            if sym not in seen:
                combined.append(sym)
                seen.add(sym)

        log.info(
            "Watchlist updated: %d top-ranked + %d volume spikes = %d total",
            len(top_ranked), len(spiked), len(combined),
        )

        return {
            "top_ranked": top_ranked,
            "volume_spikes": spiked,
            "watchlist": combined,
        }

    def suppress_low_quality_signals(
        self,
        symbol: str,
        confidence: float = 0.0,
        min_volume_usd: float = 1_000_000.0,
        min_confidence: float = 55.0,
        min_rank_score: float = 0.1,
    ) -> Tuple[bool, str]:
        """Check whether a signal on a pair should be suppressed.

        A signal is suppressed when the pair fails quality checks:
        - Volume below minimum threshold
        - Confidence below minimum threshold
        - Rank score below minimum (pair not in active watchlist)

        Parameters
        ----------
        symbol:
            Trading pair to check.
        confidence:
            Signal confidence score (0–100).
        min_volume_usd:
            Minimum 24h volume threshold in USD.
        min_confidence:
            Minimum confidence threshold.
        min_rank_score:
            Minimum composite rank score.

        Returns
        -------
        Tuple[bool, str]
            ``(suppressed, reason)`` where suppressed is True when the
            signal should be dropped, and reason explains why.
        """
        info = self.pairs.get(symbol)

        if info is None:
            return True, f"Pair {symbol} not in active universe"

        if info.volume_24h_usd < min_volume_usd:
            return True, (
                f"Low volume: ${info.volume_24h_usd:,.0f} < "
                f"${min_volume_usd:,.0f}"
            )

        if confidence < min_confidence:
            return True, (
                f"Low confidence: {confidence:.1f} < {min_confidence:.1f}"
            )

        if 0 < info.rank_score < min_rank_score:
            return True, (
                f"Low rank score: {info.rank_score:.3f} < {min_rank_score:.3f}"
            )

        return False, ""

    def get_watchlist_summary(self) -> Dict[str, object]:
        """Return a summary of the current pair universe for analytics.

        Returns
        -------
        Dict
            Contains tier counts, top pairs, volume stats.
        """
        if not self.pairs:
            return {
                "total_pairs": 0,
                "tier_counts": {},
                "top_5_by_volume": [],
                "avg_volume_usd": 0.0,
            }

        tier_counts: Dict[str, int] = {}
        for p in self.pairs.values():
            tier_counts[p.tier.value] = tier_counts.get(p.tier.value, 0) + 1

        sorted_by_vol = sorted(
            self.pairs.values(),
            key=lambda p: p.volume_24h_usd,
            reverse=True,
        )
        top_5 = [
            {"symbol": p.symbol, "volume_24h_usd": p.volume_24h_usd, "tier": p.tier.value}
            for p in sorted_by_vol[:5]
        ]
        avg_vol = (
            sum(p.volume_24h_usd for p in self.pairs.values()) / len(self.pairs)
            if self.pairs
            else 0.0
        )

        return {
            "total_pairs": len(self.pairs),
            "tier_counts": tier_counts,
            "top_5_by_volume": top_5,
            "avg_volume_usd": avg_vol,
        }

    # ------------------------------------------------------------------
    # Top-50 futures-only API (PR1)
    # ------------------------------------------------------------------

    def is_top50_futures(self, symbol: str) -> bool:
        """Return True when *symbol* is in the current top-50 futures list.

        Uses the most recent result of :meth:`get_top50_futures_pairs` (or the
        cached snapshot if the refresh interval has not elapsed).  Returns
        ``False`` when the cache is empty (not yet populated).
        """
        return symbol in self._top50_futures_cache

    def get_top50_futures_pairs(self) -> List[str]:
        """Return the cached list of top-50 futures pairs (does not refresh).

        Call :meth:`refresh_top50_futures` to populate / update the cache.
        """
        return list(self._top50_futures_cache)

    async def refresh_top50_futures(
        self,
        count: Optional[int] = None,
        force: bool = False,
    ) -> List[str]:
        """Refresh and return the top-*count* USDT-M futures pairs by volume.

        The result is cached and the method is rate-limited to at most one
        real fetch per ``TOP50_UPDATE_INTERVAL_SECONDS`` seconds (default
        3600s).  Pass ``force=True`` to bypass the interval guard.

        **The live cadence is not that interval.**  The only caller in the
        running engine is ``main._pair_refresh_loop``, which fires every
        ``PAIR_FETCH_INTERVAL_HOURS`` (6 h) with ``force=True`` — so the
        interval guard only ever applies to the bootstrap's un-forced call.
        This docstring previously advertised "default 90s", a third number
        matching neither; corrected 2026-07-30.

        Parameters
        ----------
        count:
            Number of top futures pairs to keep.  Defaults to
            ``TOP50_FUTURES_COUNT`` (env ``TOP50_FUTURES_COUNT``, default 50).
        force:
            Skip the minimum-interval guard and always fetch.

        Returns
        -------
        List[str]
            Symbols of the top-*count* futures pairs, ordered by 24h volume
            descending.
        """
        count = count or TOP50_FUTURES_COUNT
        now = time.monotonic()
        last_refresh = getattr(self, "_top50_last_refresh", 0.0)
        # Always fetch when the cache is empty (first call) regardless of
        # the interval guard.  On a freshly booted system time.monotonic()
        # can be less than TOP50_UPDATE_INTERVAL_SECONDS, which would cause
        # the guard to return the empty cache and leave the engine with 0 pairs.
        if not force and self._top50_futures_cache and (now - last_refresh) < TOP50_UPDATE_INTERVAL_SECONDS:
            log.debug(
                "refresh_top50_futures: interval not elapsed (%.0fs < %ds), "
                "returning cached list of %d pairs",
                now - last_refresh,
                TOP50_UPDATE_INTERVAL_SECONDS,
                len(self._top50_futures_cache),
            )
            return list(self._top50_futures_cache)

        futures_pairs = await self.fetch_top_futures_pairs(limit=count)
        self._top50_futures_cache = [p.symbol for p in futures_pairs[:count]]
        self._top50_last_refresh = time.monotonic()
        log.info(
            "Top-50 futures refreshed: %d pairs (requested=%d)",
            len(self._top50_futures_cache), count,
        )
        # Ensure all top-50 futures are registered in self.pairs so the
        # scanner and AI engine can look them up by symbol.
        top_symbols = set()
        for p in futures_pairs[:count]:
            top_symbols.add(p.symbol)
            if p.symbol not in self.pairs:
                p.tier = PairTier.TIER1
                self.pairs[p.symbol] = p
            else:
                self._prev_volumes[p.symbol] = self.pairs[p.symbol].volume_24h_usd
                self.pairs[p.symbol].volume_24h_usd = p.volume_24h_usd
                self.pairs[p.symbol].tier = PairTier.TIER1

        # Prune pairs that have dropped out of the top-N so that
        # self.pairs only contains the active scanning universe.  Held
        # symbols (scanner mover promotions) are on loan to another
        # subsystem and are never pruned — see :meth:`hold_symbol`.
        stale = [
            sym for sym in self.pairs
            if sym not in top_symbols and sym not in self._held_symbols
        ]
        for sym in stale:
            del self.pairs[sym]
            self._prev_volumes.pop(sym, None)
        if stale:
            log.info("Top-50 pruned %d stale pairs: %s%s",
                     len(stale), stale[:10],
                     " …" if len(stale) > 10 else "")

        return list(self._top50_futures_cache)

    # NOTE (2026-07-30): ``run_periodic_top50_refresh`` was deleted here.  It
    # was wired to nothing — ``main._pair_refresh_loop`` is the sole driver of
    # the top-N refresh — so it advertised a 90s/1h rotation the engine never
    # performed and sent three sessions looking for a cadence that did not
    # exist.  Dead code that describes behaviour is worse than dead code.

    async def close(self) -> None:
        await self._spot_client.close()
        await self._futures_client.close()


# ---------------------------------------------------------------------------
# Module-level singleton accessor (2026-05-19 — PR G).
#
# Mirrors the ``user_settings`` / ``user_overrides`` module-level
# singleton pattern so engine-side modules (tripwires, etc.) can read
# the live pair universe without an engine-handle dependency.  The
# bootstrap registers ``engine.pair_mgr`` once after construction;
# tripwires queries the singleton at call time and gets the current
# universe (which evolves as PairManager promotes / demotes pairs over
# the engine's lifetime).
#
# Why this matters for B18 doctrine: the engine-wide symbol allowlist
# was previously env-driven static, which produced stale gaps whenever
# the engine's pair universe drifted from what the operator last
# wrote to ``.env``.  After this PR, when the env is unset, the
# allowlist auto-tracks the engine's universe; when the env IS set,
# operator hard-narrow still takes precedence (doctrine-strict mode
# for paranoid deployments).
# ---------------------------------------------------------------------------


_PAIR_MANAGER_SINGLETON: Optional["PairManager"] = None


def set_singleton(pair_mgr: "PairManager") -> None:
    global _PAIR_MANAGER_SINGLETON
    _PAIR_MANAGER_SINGLETON = pair_mgr


def get_singleton() -> Optional["PairManager"]:
    return _PAIR_MANAGER_SINGLETON


def clear_singleton() -> None:
    global _PAIR_MANAGER_SINGLETON
    _PAIR_MANAGER_SINGLETON = None
