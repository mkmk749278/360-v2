"""Bootstrap – engine boot, shutdown, and WebSocket initialisation.

Extracted from :class:`src.main.CryptoSignalEngine` for modularity.
The :class:`Bootstrap` class handles the engine startup sequence,
WebSocket connection setup, pre-flight checks, and graceful shutdown.
"""

from __future__ import annotations

import asyncio
import os
import time
from typing import Any, List

from config import (
    TELEGRAM_BOT_TOKEN,
    TOP50_FUTURES_ONLY,
    MOVER_IGNITION_ENABLED,
)
from src.ai_engine import close_shared_session
from src.binance import BinanceClient
from src.rate_limiter import futures_rate_limiter, spot_rate_limiter
from config import (
    AGGTRADE_MAX_SYMBOLS,
    AGGTRADE_STREAM_ENABLED,
    DEPTH_MAX_SYMBOLS,
    DEPTH_STREAM_ENABLED,
    DEPTH_STREAM_LEVELS,
    DEPTH_STREAM_SPEED_MS,
)
from src.binance_weights import weight_for
from src.depth_book import get_store as get_depth_store
from src.live_ticks import get_store as get_live_tick_store
from src.utils import get_logger
from src.websocket_manager import ROUTED_PATH_BOOK, WebSocketManager

log = get_logger("bootstrap")

# Higher weight budget during boot — no competing scan traffic yet, so we
# can safely use more of Binance's 6,000/min Spot allowance for fast seeding.
_BOOT_BUDGET: int = 5_500
# Normal steady-state Spot budget — leaves ~500 headroom for WS reconnects.
_STEADY_BUDGET: int = 5_500

# Futures budgets — Binance Futures hard cap is 2,400/min.
_BOOT_BUDGET_FUTURES: int = 2_200
_STEADY_BUDGET_FUTURES: int = 2_200


async def _resilient_monitor_loop(monitor) -> None:
    """Wrap TradeMonitor.start() so an unexpected exit triggers an automatic restart.

    Normal shutdown path: monitor.stop() sets _running=False, start() exits its
    while-loop normally, this wrapper sees _running=False and exits cleanly.

    Unexpected exit path (e.g. task cancelled during _check_all which is caught
    internally and breaks the loop, leaving _running=True): wrapper detects
    _running=True after start() returns, logs at ERROR level, and re-enters start()
    after a 5-second back-off.  This covers the case where the coroutine exits
    without an explicit stop() call — the root cause of the monitor_running=NO
    incident where a restart flow left the monitor dead with no watchdog.

    Task cancellation (explicit t.cancel()): CancelledError from asyncio.sleep
    inside start() propagates through this wrapper and the task is marked done.
    That is the correct path for admin-triggered restarts via _restart_tasks.
    """
    _BACKOFF_SEC = 5
    while True:
        try:
            await monitor.start()
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            log.error(
                "trade_monitor: start() raised unexpectedly: {}; restarting in {}s",
                exc,
                _BACKOFF_SEC,
            )
            await asyncio.sleep(_BACKOFF_SEC)
            continue
        if not monitor._running:
            break  # explicit stop() — clean shutdown
        log.error(
            "trade_monitor: exited while _running=True (unexpected); "
            "restarting in {}s",
            _BACKOFF_SEC,
        )
        await asyncio.sleep(_BACKOFF_SEC)


class Bootstrap:
    """Manages the engine lifecycle: boot, shutdown, and WebSocket setup.

    Parameters
    ----------
    engine:
        The :class:`src.main.CryptoSignalEngine` instance.  All state
        (pair_mgr, data_store, etc.) is accessed via this reference so
        that Bootstrap remains a thin coordinator and avoids circular
        import issues.
    """

    def __init__(self, engine: Any) -> None:
        self._engine = engine

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    async def preflight_check(self) -> bool:
        """Run pre-flight checks and return True if all critical checks pass."""
        engine = self._engine
        ok = True

        if not TELEGRAM_BOT_TOKEN:
            log.warning("Pre-flight: TELEGRAM_BOT_TOKEN is not set")
            ok = False

        if not engine.pair_mgr.pairs:
            log.warning("Pre-flight: pair_mgr has no pairs loaded")
            ok = False

        if not engine.data_store.has_data():
            log.warning("Pre-flight: data_store has no seeded data")
            ok = False

        ws_healthy = (engine._ws_futures.is_healthy if engine._ws_futures else True)
        if not ws_healthy:
            log.warning("Pre-flight: WebSocket managers are not all healthy")

        if not engine._redis_client.available:
            log.warning(
                "Pre-flight: Redis not available – using in-memory fallback"
            )

        try:
            _ping_client = BinanceClient("spot")
            ping_resp = await asyncio.wait_for(
                _ping_client._get("/api/v3/ping", weight=weight_for("/api/v3/ping")), timeout=5
            )
            await _ping_client.close()
            if ping_resp is None:
                log.warning("Pre-flight: Binance REST ping returned no data")
            else:
                log.info("Pre-flight: Binance REST ping OK")
        except Exception as exc:
            log.warning("Pre-flight: Binance REST ping failed: {}", exc)

        if ok:
            log.info("Pre-flight checks passed")
        return ok

    async def boot(self) -> None:
        """Execute the full engine boot sequence."""
        from config import validate_critical_env_vars

        engine = self._engine
        log.info("=== 360-Crypto-Eye-Scalping Engine BOOTING ===")
        engine._boot_time = time.monotonic()
        # Wall-clock equivalent for displaying boot timestamps (e.g. in
        # /diag's "Boot: <ISO>" line and in pre/post-deploy split logic).
        # ``_boot_time`` alone is a process-relative counter; subtracting
        # it from ``time.time()`` yields garbage (1970-ish dates).
        engine._boot_wall_time = time.time()

        # 0a. Validate critical env vars (FINDING-011)
        validate_critical_env_vars()

        # 0b. Connect to Redis (graceful fallback if unavailable)
        await engine._redis_client.connect()
        engine.telemetry.set_redis_client(engine._redis_client)

        # 0c. Restore circuit breaker state from Redis (FINDING-021)
        if hasattr(engine, "circuit_breaker"):
            restored = await engine.circuit_breaker.restore_state(engine._redis_client)
            if restored:
                log.info("Circuit breaker state restored from Redis")

        # 0e. Restore active-signal state — Redis if available, JSON fallback
        # otherwise.  Without this, every engine restart silently dropped
        # in-flight signals (owner reported "Engine shutting down with N
        # active signal(s)" admin alerts losing 3-4 trades per redeploy).
        if hasattr(engine, "router"):
            try:
                await engine.router.restore()
            except Exception as exc:
                log.warning("Failed to restore router state: {}", exc)
            # Drain any signal that was persisted mid-close.  The restore keeps
            # these out of the active book (they are finished) but no longer
            # discards them: without this the trade is archived nowhere and
            # never reaches the closed-signal record, which is how LITUSDT
            # closed BREAKEVEN_EXIT on 2026-08-22 and appears in none of the
            # record's 1,297 rows.
            try:
                engine.finalise_restored_terminals()
            except Exception as exc:
                log.warning("Failed to finalise restored terminal signals: {}", exc)

        # 0f. Restore OrderManager open-quantity tracking from Redis so DCA,
        # close_partial, and close_full work correctly for signals that were
        # open before the restart.  Without this, every redeploy wipes
        # _open_quantities and DCA is silently skipped for pre-existing
        # positions (owner observed "DCA in Telegram but not on Binance").
        if hasattr(engine, "_order_manager"):
            _om = engine._order_manager
            if hasattr(_om, "restore_open_quantities_from_redis"):
                try:
                    await _om.restore_open_quantities_from_redis()
                except Exception as exc:
                    log.warning("Failed to restore OrderManager qty state: {}", exc)

        # Wire API call tracking
        BinanceClient.on_api_call = engine.telemetry.record_api_call

        # 1. Fetch pairs
        if TOP50_FUTURES_ONLY:
            await engine.pair_mgr.refresh_top50_futures()
        else:
            await engine.pair_mgr.refresh_pairs()

        if not engine.pair_mgr.pairs:
            msg = "FATAL: No trading pairs loaded — cannot start engine."
            log.critical(msg)
            await engine.telegram.send_admin_alert(f"🛑 {msg}")
            raise RuntimeError(msg)

        # 2. Smart seed — temporarily raise the rate-limit budget since there
        #    is no competing scan traffic during boot.  Spot and Futures use
        #    separate budgets matching Binance's independent per-market caps.
        spot_rate_limiter.set_budget(_BOOT_BUDGET)
        futures_rate_limiter.set_budget(_BOOT_BUDGET_FUTURES)
        cached = engine.data_store.load_snapshot()
        if cached:
            log.info("Disk cache loaded — gap-filling missing data only")
            seeded = await engine.data_store.gap_fill(engine.pair_mgr)
        else:
            log.info("No disk cache found — performing full historical seed")
            seeded = await engine.data_store.seed_all(engine.pair_mgr)
        # Restore steady-state budgets now that seeding is complete.
        spot_rate_limiter.set_budget(_STEADY_BUDGET)
        futures_rate_limiter.set_budget(_STEADY_BUDGET_FUTURES)

        if seeded == 0:
            msg = (
                "FATAL: Historical data seeded for 0 pairs — "
                "cannot start scanner without candle data."
            )
            log.critical(msg)
            await engine.telegram.send_admin_alert(f"🛑 {msg}")
            raise RuntimeError(msg)

        # 2b. Pre-populate CVD from historical 1m klines so evaluators that
        #     gate on CVD divergence are immediately unblocked after restart.
        #     Without this, CVD needs ~100 min of live trade streaming before
        #     the 20-candle lookback is satisfied.
        _cvd_seeded = 0
        _cvd_15m_seeded = 0
        for _sym, _sym_candles in engine.data_store.candles.items():
            _kl_1m = _sym_candles.get("1m", {})
            _tbv = _kl_1m.get("taker_buy_vol_usd")
            _vusd = _kl_1m.get("volume_usd")
            if _tbv is not None and _vusd is not None and len(_tbv) > 0:
                engine._order_flow_store.seed_cvd_from_klines(_sym, _tbv, _vusd)
                _cvd_seeded += 1
            # 15m CVD seed (OWNER_BRIEF §3.4a — HTF Structure, LTF Entry).
            # Same taker_buy / total split as 1m, but on the 15m TF series so
            # downstream divergence detection on 15m bars is immediately
            # unblocked post-restart (avoids ~5h warmup at 20 × 15m).
            _kl_15m = _sym_candles.get("15m", {})
            _tbv_15m = _kl_15m.get("taker_buy_vol_usd")
            _vusd_15m = _kl_15m.get("volume_usd")
            if _tbv_15m is not None and _vusd_15m is not None and len(_tbv_15m) > 0:
                engine._order_flow_store.seed_cvd_15m_from_klines(_sym, _tbv_15m, _vusd_15m)
                _cvd_15m_seeded += 1
        log.info(
            "CVD boot seed complete: 1m=%d/%d, 15m=%d/%d pairs",
            _cvd_seeded, len(engine.data_store.candles),
            _cvd_15m_seeded, len(engine.data_store.candles),
        )

        # 3. Load predictive model
        await engine.predictive.load_model()

        # 4. Start WebSockets
        await self.start_websockets()

        # 4.5 Pre-flight checks
        if not await self.preflight_check():
            log.warning(
                "Pre-flight checks had warnings — engine will start but may be degraded"
            )

        # 5. Launch async tasks
        engine._tasks = self.launch_runtime_tasks()

        await engine.telegram.send_admin_alert("✅ Engine booted successfully")

        log.info("=== Engine RUNNING ===")

    def launch_runtime_tasks(self) -> list[asyncio.Task]:
        """Create the standard long-running tasks used after boot or restart.

        This helper is shared by the initial boot path and the admin-triggered
        restart flow so both launch the same runtime loops after one-time setup
        such as pair loading, historical seeding, and WebSocket startup.

        Returns
        -------
        list[asyncio.Task]
            The running task objects for the engine's background loops.
        """
        engine = self._engine
        tasks = [
            asyncio.create_task(engine.router.start()),
            asyncio.create_task(
                _resilient_monitor_loop(engine.monitor), name="trade_monitor"
            ),
            asyncio.create_task(engine.telemetry.start()),
            asyncio.create_task(engine._pair_refresh_loop()),
            asyncio.create_task(engine._scanner.scan_loop()),
            asyncio.create_task(engine.telegram.poll_commands(
                engine._handle_command,
                on_new_member=engine._welcome_new_member,
            )),
            asyncio.create_task(engine._snapshot_loop()),
            # Deferred persistence for the Layer-C edge matrix.  Without this
            # task ``persist=False`` in trade_monitor would mean "never saved
            # until the next maintenance cycle", so it ships in the same change
            # as the caller that depends on it — a flush with no caller is the
            # defect this repo has already paid for twice.
            asyncio.create_task(
                engine._strategy_edge_flush_loop(), name="strategy_edge_flush"
            ),
            asyncio.create_task(engine._invalidation_audit_loop()),
            # Unlock-short dark lane: public data in, one ledger out; nothing
            # here reaches a subscriber or an order. Own task so its daily
            # calendar read never delays the maintenance loop's lanes.
            asyncio.create_task(engine._unlock_shorts_loop(), name="unlock_shorts"),
            asyncio.create_task(engine._deriv_recorder_loop(), name="deriv_recorder"),
            asyncio.create_task(engine._macro_watchdog.start()),
            asyncio.create_task(engine._liquidation_flush_loop()),
            asyncio.create_task(engine._daily_performance_report_loop()),
            asyncio.create_task(engine._trade_observer.start()),
        ]

        # Market Alerts sweep (Pulse → Alerts feed + FCM) — own task so it
        # can never slow the scanner loop.
        from config import ALERTS_ENABLED
        if ALERTS_ENABLED and getattr(engine, "_alert_service", None) is not None:
            tasks.append(
                asyncio.create_task(engine._alert_service.start(), name="alert_service")
            )

        # OI poller – background REST polling for Binance Futures Open Interest
        if getattr(engine, "_oi_poller", None) is not None:
            tasks.append(asyncio.create_task(engine._oi_poller.start()))

        # Binance symbol-filter cache (2026-05-19) — populates the
        # LOT_SIZE.stepSize / PRICE_FILTER.tickSize / MIN_NOTIONAL
        # cache used by signal_dispatch to round qty to per-symbol
        # precision.  Without this every order on a non-major pair
        # gets rejected by Binance with -1111.
        from src.execution import symbol_filters as _symbol_filters

        async def _kick_off_symbol_filters() -> None:
            # Refresh once synchronously at boot so the cache is hot
            # before the first signal fires.  Then let the periodic
            # loop take over.
            try:
                count = await _symbol_filters.refresh_filters()
                log.info(
                    "Symbol-filter cache initialised: {} symbols", count,
                )
            except Exception as exc:
                log.warning(
                    "Symbol-filter initial refresh failed: {}; "
                    "periodic loop will retry",
                    exc,
                )
            await _symbol_filters.run_periodic_refresh()

        tasks.append(
            asyncio.create_task(
                _kick_off_symbol_filters(),
                name="symbol_filters_refresh",
            )
        )

        # Lumin app HTTP API — opt-in via API_ENABLED env var.  Imported
        # lazily so engines that don't enable it don't pay the import cost
        # of FastAPI / uvicorn / pydantic-v2.
        from config import (
            API_ALLOW_STATIC_TOKEN,
            API_AUTH_TOKEN,
            API_CORS_ORIGINS,
            API_ENABLED,
            API_HOST,
            API_JWT_SECRET,
            API_PORT,
            API_PROCESS_ISOLATED,
            BILLING_WEBHOOK_SECRET,
            GOOGLE_PLAY_BILLING_ENABLED,
            GOOGLE_PLAY_PACKAGE_NAME,
            GOOGLE_PLAY_PRODUCT_TIERS,
            GOOGLE_PLAY_RTDN_AUDIENCE,
            GOOGLE_PLAY_RTDN_PATH_SECRET,
            GOOGLE_PLAY_SERVICE_ACCOUNT_PATH,
            LUMIN_DB_PATH,
            OTP_MAX_ATTEMPTS_PER_CODE,
            OTP_MAX_ISSUES_PER_HOUR,
            OTP_TTL_SECONDS,
            OWNER_PHONE_E164,
            CONTROL_INDEX_REBUILD_SEC,
            POSITION_INDEX_RESYNC_SEC,
        )
        if API_ENABLED:
            from datetime import timedelta

            from src.api import serve_api
            from src.api import firebase_auth
            from src.api.billing_callback import BillingWebhookVerifier
            from src.api.otp import OtpStore
            from src.api.otp_delivery import build_provider_from_env
            from src.api import user_overrides as user_overrides_module
            from src.api.user_overrides import UserOverridesStore
            from src.api.users import UserStore

            origins = [o.strip() for o in API_CORS_ORIGINS.split(",") if o.strip()]

            # Phase-2 multi-user wiring.  UserStore opens (and creates if
            # absent) the SQLite file under data/.  Owner is bootstrapped
            # idempotently — only the first boot of an empty DB inserts.
            user_store = UserStore(LUMIN_DB_PATH)
            user_store.bootstrap_owner_if_empty(OWNER_PHONE_E164)
            # Module-level singleton so engine-side modules (tripwires, etc.)
            # can resolve firebase_uid → user_id without re-opening the DB.
            from src.api import users as users_module
            users_module.set_singleton(user_store)

            # Phase-4 Firebase Admin SDK — initialised after UserStore so
            # the request-time auth dependency can verify ID tokens.
            # Both env vars must be set; init failures (bad service-account
            # path, malformed JSON, network) are caught here so engine boot
            # continues via the legacy HS256 path.  Owner flips
            # ``FIREBASE_AUTH_ENABLED=true`` once the service-account JSON
            # is on disk and verified.
            firebase_project_id = os.environ.get("FIREBASE_PROJECT_ID", "")
            firebase_sa_path = os.environ.get("FIREBASE_SERVICE_ACCOUNT_PATH", "")
            if firebase_project_id and firebase_sa_path:
                try:
                    firebase_auth.init_firebase_admin(
                        service_account_path=firebase_sa_path,
                        project_id=firebase_project_id,
                    )
                    log.info(
                        "Firebase Admin initialised: project={}",
                        firebase_project_id,
                    )
                except Exception as exc:
                    log.warning(
                        "Firebase Admin init failed (engine will serve via HS256 path): {}",
                        exc,
                    )
            else:
                log.info("Firebase Admin skipped (env vars not set)")

            # Server-side execution custody scaffolding (PR-1 of the
            # 14-PR roadmap — OWNER_BRIEF §3.9 + B18).  Wires Cloud
            # KMS for envelope encryption and Firestore for encrypted
            # key-blob storage.  None of the boot-blocking paths
            # consume these yet — they're scaffolding that downstream
            # PRs (signing service, connect flow, Position FSM) call
            # into.  Init failures here are non-fatal: the engine
            # serves signals fine; only the server-side execution
            # subsystem (which doesn't ship until PR-6+) requires
            # these to be live.
            gcp_kms_project_id = os.environ.get("GCP_KMS_PROJECT_ID", "")
            gcp_kms_location = os.environ.get("GCP_KMS_LOCATION", "")
            gcp_kms_keyring = os.environ.get("GCP_KMS_KEYRING", "")
            gcp_kms_key_name = os.environ.get("GCP_KMS_KEY_NAME", "")
            if (
                gcp_kms_project_id
                and gcp_kms_location
                and gcp_kms_keyring
                and gcp_kms_key_name
            ):
                try:
                    from src.security import kms_client as _kms_client

                    _kms_client.init_kms_client(
                        project_id=gcp_kms_project_id,
                        location=gcp_kms_location,
                        keyring=gcp_kms_keyring,
                        key_name=gcp_kms_key_name,
                        service_account_path=firebase_sa_path or None,
                    )
                except Exception as exc:
                    log.warning(
                        "KMS client init failed (server-side execution disabled): {}",
                        exc,
                    )
            else:
                log.info("KMS client skipped (GCP_KMS_* env vars not set)")

            if firebase_project_id:
                try:
                    from src.security import firestore_keystore as _firestore_keystore

                    _firestore_keystore.init_keystore(
                        service_account_path=firebase_sa_path or None,
                    )
                except Exception as exc:
                    log.warning(
                        "Firestore keystore init failed "
                        "(server-side execution disabled): {}",
                        exc,
                    )
            else:
                log.info("Firestore keystore skipped (Firebase project not set)")

            # Server-side execution stack wiring — kill switch + per-
            # position state + telegram alerts.  Each init is wrapped
            # so a missing dep doesn't crash engine boot (the
            # subsystem just stays offline; signal serving still
            # works via the legacy client-side path).
            #
            # Order matters:
            # 1. KillSwitchClient (needs Firestore client, must init
            #    BEFORE place_signal can be called by anyone).
            # 2. position_state (Firestore CRUD for FSM state).
            # 3. TelegramAlerts (uses engine.telegram, must init
            #    BEFORE any tripwire trip fires alerts).
            if firebase_project_id:
                try:
                    from src.security import firestore_keystore as _firestore_keystore
                    from src.execution import kill_switch as _kill_switch
                    from src.execution import position_state as _position_state
                    from src.execution import telegram_alerts as _telegram_alerts

                    # Share the same Firestore client as the keystore
                    # — one client per process keeps the connection
                    # budget tidy and pools the gRPC stubs.
                    fs_db = _firestore_keystore._db
                    if fs_db is not None:
                        _kill_switch.init_kill_switch(fs_db)
                        log.info("Kill switch client initialised")
                        # Runtime tunables share the same client — the ops
                        # panel writes the doc, scan/monitor read it via the
                        # 5s-cached accessor (Cost Discipline).
                        from src import runtime_tunables as _runtime_tunables
                        _runtime_tunables.init_runtime_tunables(fs_db)
                    # position_state has its own init that re-uses
                    # the same SDK; share credentials via the SA path.
                    _position_state.init_position_state(
                        service_account_path=firebase_sa_path or None,
                    )
                    log.info("Position-state Firestore client initialised")
                    # Hydrate the in-memory live-position index so the
                    # engine serves its own position reads from memory
                    # instead of re-reading them from Firestore on every
                    # hot loop (the architecturally-correct end state of
                    # #609 / #623).  Engine process ONLY — the isolated
                    # api container never calls this.  On failure the
                    # index stays off and readers use the Firestore path.
                    _position_state.enable_position_index()
                    # Dispatch-event log — per-user history of every
                    # order-placement attempt (placed + rejected).
                    # Shares the same Firestore client as the keystore
                    # to save quota.  Soft-init: writes are no-ops if
                    # this stays None (subsystem offline).
                    from src.execution import dispatch_log as _dispatch_log
                    _dispatch_log.init_dispatch_log(fs_db)
                    log.info("Dispatch-event log Firestore client initialised")
                    # Telegram alerts dispatcher — engine.telegram is
                    # the long-lived TelegramBot already constructed
                    # in the boot path; we share that single instance.
                    _telegram_alerts.init_telegram_alerts(engine.telegram)
                    log.info("Telegram alerts dispatcher wired")
                except Exception as exc:
                    log.warning(
                        "Server-side execution stack init failed "
                        "(subsystem offline): {}",
                        exc,
                    )

            # Per-user PositionWorker lifecycle manager — starts one
            # PositionWorker per active live-mode user so ORDER_TRADE_UPDATE
            # events (entry fills, SL/TP fires, pre-TP fills) advance the
            # FSM in real time.  Also runs startup reconciliation on boot
            # to advance any PENDING positions whose entries filled while
            # the engine was down (Binance WS does not replay missed events;
            # without this, positions stay PENDING forever and the BE-shift
            # never fires after pre-TP).
            #
            # Wired here (after execution stack init at firebase_project_id
            # scope) so Firestore + signing service are already initialised
            # before the first positionRisk query goes out.
            if firebase_project_id:
                from src.execution import worker_manager as _wm
                from src.execution import reconciler as _rec_mod
                _rec = _rec_mod.Reconciler()
                _rec_mod.set_instance(_rec)
                tasks.append(
                    asyncio.create_task(
                        _wm.start_workers_for_active_users(),
                        name="worker_manager",
                    )
                )
                tasks.append(
                    asyncio.create_task(
                        _rec.run(),
                        name="reconciler",
                    )
                )

                # CoinDCX venue (2026-09-27).  The reconciler makes exchange
                # calls ONLY for users holding a live CoinDCX record, and such
                # a record can only exist after the owner armed
                # COINDCX_EXECUTION_ENABLED — so with the venue off this loop
                # reads one local SQLite query and writes the status file ops
                # renders, nothing else.  It runs regardless of the switch so
                # positions opened before a disarm keep their protection.
                try:
                    from config import COINDCX_STREAM_ENABLED as _dcx_stream_on
                    from src.venues.coindcx import keystore as _dcx_keys
                    from src.venues.coindcx import positions as _dcx_pos
                    from src.venues.coindcx import reconciler as _dcx_rec
                    from src.venues.coindcx import stream as _dcx_stream

                    _dcx_keys.register_generation_listeners()
                    _dcx_reconciler = _dcx_rec.get_reconciler()
                    tasks.append(
                        asyncio.create_task(_dcx_reconciler.run(), name="coindcx_reconciler")
                    )
                    if _dcx_stream_on:
                        _dcx_mgr = _dcx_stream.CoinDCXStreamManager(
                            _dcx_reconciler, _dcx_pos.get_store,
                        )
                        _dcx_rec.set_stream_manager(_dcx_mgr)
                        tasks.append(
                            asyncio.create_task(_dcx_mgr.run(), name="coindcx_stream")
                        )
                except Exception:
                    log.exception("CoinDCX venue tasks failed to start")

                # Defensive periodic resync of the in-memory position
                # index — bounds staleness from any write that ever
                # bypasses put_position / delete_position.  Off the event
                # loop so a slow Firestore round-trip can't stall the engine.
                # No-op while the index is inactive.
                #
                # Not "one read per interval": a collection-group query bills
                # one read per document RETURNED, so the old full scan here
                # cost every live position every 5 minutes (~864k/day at the
                # 1,000-member target).  It is count-gated now — see
                # ``position_state.resync_index`` (2026-09-24).
                if POSITION_INDEX_RESYNC_SEC > 0:
                    from src.execution import position_state as _ps_idx

                    async def _position_index_resync_loop() -> None:
                        while True:
                            await asyncio.sleep(POSITION_INDEX_RESYNC_SEC)
                            try:
                                await asyncio.to_thread(_ps_idx.resync_index)
                            except Exception as exc:
                                from src import fail_open as _fo_rs

                                _fo_rs.record("bootstrap.position_index_resync", exc)
                                log.exception(
                                    "position_index_resync: rebuild failed"
                                )

                    tasks.append(
                        asyncio.create_task(
                            _position_index_resync_loop(),
                            name="position_index_resync",
                        )
                    )

                # Control-index rebuild (2026-09-02).  Two indexes replaced
                # reads that grew linearly with subscribers — the active-key
                # roster (was a collection_group scan once a MINUTE, ~1.44M
                # reads/day projected at the 1,000-member target) and the
                # auto-disabled uid set (was one document per user per order).
                #
                # Both are amended in place by their writers, so this loop is
                # not how they stay correct in the ordinary case; it is what
                # bounds drift from anything that ever writes the underlying
                # field directly.  An index over a SAFETY gate that could
                # drift indefinitely would be worse than the reads it saves.
                #
                # Runs once at boot and then slowly.  Cost is one scan plus
                # one small query per interval, against the per-minute scan it
                # replaces.
                from src.execution import kill_switch as _ks_idx
                from src.security import firestore_keystore as _fk_idx

                async def _control_index_rebuild_loop() -> None:
                    while True:
                        try:
                            n = await asyncio.to_thread(
                                _fk_idx.rebuild_active_roster
                            )
                            log.info("active-key roster rebuilt: {} uids", n)
                        except Exception as exc:
                            # Raised on purpose when the scan fails (the
                            # roster is left as it was rather than written
                            # empty) — counted so a Firestore that keeps
                            # refusing the scan pages instead of logging.
                            from src import fail_open as _fo_idx

                            _fo_idx.record("bootstrap.roster_rebuild", exc)
                            log.exception("active-key roster rebuild failed")
                        try:
                            if _ks_idx.is_initialised():
                                d = await asyncio.to_thread(
                                    _ks_idx.get_client().rebuild_disabled_mirror
                                )
                                log.info(
                                    "auto-disabled mirror rebuilt: {} uids", d
                                )
                        except Exception:
                            log.exception("auto-disabled mirror rebuild failed")
                        await asyncio.sleep(CONTROL_INDEX_REBUILD_SEC)

                if CONTROL_INDEX_REBUILD_SEC > 0:
                    tasks.append(
                        asyncio.create_task(
                            _control_index_rebuild_loop(),
                            name="control_index_rebuild",
                        )
                    )

                # Account purge — finishes ``DELETE /api/account``.  The loop
                # always runs; ``account_purge_enabled`` (default OFF) is what
                # lets it delete anything.
                from src import account_purge as _acct_purge

                tasks.append(
                    asyncio.create_task(
                        _acct_purge.run_loop(engine), name="account_purge",
                    )
                )

            # Mark-price feed + pre-TP dispatcher — always started when
            # the execution stack is active (firebase_project_id set).
            # The feed is a public WS stream (no auth); the dispatcher
            # is idle until the FSM calls track() at position open.
            if firebase_project_id:
                from src.execution import mark_price_feed as _mpf
                from src.execution import pretp_dispatcher as _pd
                _feed = _mpf.MarkPriceFeed()
                _mpf.set_instance(_feed)
                _dispatcher = _pd.PretpDispatcher(_feed)
                _pd.set_instance(_dispatcher)
                tasks.append(
                    asyncio.create_task(
                        _feed.run(),
                        name="mark_price_feed",
                    )
                )

            # Funding-exit watcher — exits TRENDING_UP LONG positions
            # within PRE_FUNDING_EXIT_WINDOW_SEC of each 8h funding event
            # to avoid positive-funding-rate fee drag.  No-ops if the
            # config flag is 0.  Runs only when the execution stack is
            # active so it has access to Firestore + active UIDs.
            if firebase_project_id:
                from src.execution import funding_exit_watcher as _few
                _funding_watcher = _few.FundingExitWatcher()
                tasks.append(
                    asyncio.create_task(
                        _funding_watcher.run(),
                        name="funding_exit_watcher",
                    )
                )

            # Phase-2 per-user overrides — shares the same SQLite file
            # (WAL mode lets both connections coexist).  Tables are
            # added with CREATE TABLE IF NOT EXISTS, safe against any
            # pre-existing data.
            user_overrides = UserOverridesStore(LUMIN_DB_PATH)
            # Module-level singleton so engine-side modules (paper_order_manager,
            # etc.) can resolve operator overrides without a constructor-time
            # injection.  Mirrors the ``user_settings`` module-level pattern.
            user_overrides_module.set_singleton(user_overrides)
            otp_store = OtpStore(
                ttl=timedelta(seconds=OTP_TTL_SECONDS),
                max_attempts_per_code=OTP_MAX_ATTEMPTS_PER_CODE,
                max_issues_per_hour=OTP_MAX_ISSUES_PER_HOUR,
            )
            # Inject ``telegram_bot`` + ``user_store`` so the ``telegram``
            # OTP channel (OWNER_BRIEF B13) can DM users by chat_id.
            # Other channels (log/whatsapp/sms) ignore these args.
            otp_delivery = build_provider_from_env(
                telegram_bot=engine.telegram,
                user_store=user_store,
            )
            billing_verifier = BillingWebhookVerifier(BILLING_WEBHOOK_SECRET)

            # Google Play Billing (B16) — only constructed in single-process
            # mode (isolated mode serves HTTP from the api container, wired in
            # src/api/main.py).  Disabled cleanly when env unset.
            # Construct whenever a package is configured — the live on/off
            # decision is the runtime ops toggle (boot default
            # GOOGLE_PLAY_BILLING_ENABLED), checked per request in the
            # endpoints, so ops can flip billing without a redeploy.
            play_verifier = None
            play_purchases = None
            if GOOGLE_PLAY_PACKAGE_NAME:
                from src.api.billing_play import (
                    PlayBillingVerifier,
                    load_service_account_info,
                )
                from src.api.play_purchases import PlayPurchaseStore
                play_verifier = PlayBillingVerifier(
                    package_name=GOOGLE_PLAY_PACKAGE_NAME,
                    service_account_info=load_service_account_info(
                        GOOGLE_PLAY_SERVICE_ACCOUNT_PATH
                    ),
                    product_tiers=GOOGLE_PLAY_PRODUCT_TIERS,
                )
                play_purchases = PlayPurchaseStore(LUMIN_DB_PATH)
                log.info(
                    "Play billing wired: package={} configured={} default_enabled={}",
                    GOOGLE_PLAY_PACKAGE_NAME,
                    play_verifier.is_configured(),
                    GOOGLE_PLAY_BILLING_ENABLED,
                )

            # Stash on the engine so other subsystems (e.g. Phase-3
            # per-user paper P&L) can resolve the same singletons.
            engine.user_store = user_store
            engine.user_overrides = user_overrides

            if API_PROCESS_ISOLATED:
                # API runs in its own container (``python -m src.api.main``).
                # Engine side: launch SnapshotWriter so the API container has
                # fresh state from Redis every scan cycle.  Do NOT launch
                # serve_api here — that would put us back in the shared-loop
                # situation we're trying to escape.
                from src.api.snapshot_writer import SnapshotWriter
                _sw = SnapshotWriter(engine, engine._redis_client)
                # Reachable from the feature-liveness registry. Without this the
                # only signal that the writer has stalled is the keys vanishing
                # — and by then the api container is serving nothing and a
                # subscriber has already opened the app to "No signals yet".
                engine._snapshot_writer = _sw
                tasks.append(
                    asyncio.create_task(_sw.start(), name="snapshot_writer")
                )
                log.info(
                    "API_PROCESS_ISOLATED=true — SnapshotWriter started; "
                    "HTTP API served by the separate 'api' container"
                )
                # Manual-take consumer (owner-approved 2026-07-17) —
                # drains POST /api/auto-trade/take requests queued by the
                # api container.  Flag-gated so the disabled state is
                # fully inert (no Redis connection blocked on the queue);
                # the api route 503s when the flag is off, so nothing
                # accumulates either.
                from config import AUTO_TRADE_MANUAL_TAKE_ENABLED
                if AUTO_TRADE_MANUAL_TAKE_ENABLED:
                    from src.execution.manual_take import ManualTakeConsumer
                    _mtc = ManualTakeConsumer(engine, engine._redis_client)
                    tasks.append(
                        asyncio.create_task(
                            _mtc.start(), name="manual_take_consumer",
                        )
                    )
                    log.info("Manual-take consumer started (flag ON)")
                else:
                    log.info(
                        "Manual-take consumer NOT started "
                        "(AUTO_TRADE_MANUAL_TAKE_ENABLED=false)"
                    )

                # Safety-switch consumer — the engine end of
                # POST /api/kill-switch when the api container has no
                # Firestore client of its own.
                #
                # DELIBERATELY NOT FLAG-GATED, unlike the take consumer beside
                # it.  A flag on the emergency stop is a switch that can turn
                # the switch off, and the whole point of this channel is that
                # the owner can always halt auto-trade.  It is inert until
                # something is queued (a server-side BRPOP costs nothing while
                # idle), and what it can do is bounded by a four-name dispatch
                # table rather than by a toggle.
                from src.execution.safety_switch_bridge import (
                    SafetySwitchConsumer,
                )
                _ssc = SafetySwitchConsumer(engine._redis_client)
                tasks.append(
                    asyncio.create_task(
                        _ssc.start(), name="safety_switch_consumer",
                    )
                )
                log.info(
                    "Safety-switch consumer started — the kill switch is "
                    "throwable from the control plane even if the api "
                    "container loses its Firestore client"
                )

                # Diag channel — answer the ops console the
                # moment a request is queued, instead of on the writer's
                # ~15s cycle (2 of 3 calls timed out at 25s, 2026-11-20).
                # Inert while idle; DIAG_CONSUMER_ENABLED=false falls back to
                # the writer's drain, which is unchanged.
                from config import DIAG_CONSUMER_ENABLED
                if DIAG_CONSUMER_ENABLED:
                    from src.diag_consumer import DiagConsumer
                    tasks.append(asyncio.create_task(
                        DiagConsumer(engine, engine._redis_client).start(),
                        name="diag_consumer",
                    ))
                    log.info("Diag consumer started (BRPOP)")

                # Lifecycle alerts — the engine end of the four signup
                # moments the owner asked to be told about. Same reason as
                # the bridge above: those events happen in the api container
                # and the live TelegramBot exists only here, so a
                # send_admin_alert() at the insert site would be a silent
                # no-op in production.
                #
                # Flag-gated (unlike the safety switch): this is an alerting
                # convenience, not a control, so it is allowed to be turned
                # off. What it cannot do is run away — the per-minute vendor
                # cap lives inside the consumer, spent per event examined.
                import config as _cfg
                if _cfg.LIFECYCLE_ALERTS_ENABLED and engine.telegram is not None:
                    from src.execution.lifecycle_alert_bridge import (
                        LifecycleAlertConsumer,
                    )
                    _lac = LifecycleAlertConsumer(
                        engine._redis_client, engine.telegram,
                    )
                    tasks.append(
                        asyncio.create_task(
                            _lac.start(), name="lifecycle_alert_consumer",
                        )
                    )
                    log.info(
                        "Lifecycle alert consumer started — signup, "
                        "onboarding, key-connect and trial events will "
                        "reach the admin chat (cap {}/min)",
                        _cfg.LIFECYCLE_ALERT_MAX_PER_MIN,
                    )
            else:
                # Default: single-process mode — API shares the engine's event loop.
                tasks.append(
                    asyncio.create_task(
                        serve_api(
                            engine,
                            host=API_HOST,
                            port=API_PORT,
                            jwt_secret=API_JWT_SECRET,
                            static_token=API_AUTH_TOKEN,
                            allow_static=API_ALLOW_STATIC_TOKEN,
                            cors_origins=origins,
                            user_store=user_store,
                            user_overrides=user_overrides,
                            otp_store=otp_store,
                            otp_delivery=otp_delivery,
                            billing_verifier=billing_verifier,
                            play_verifier=play_verifier,
                            play_purchases=play_purchases,
                            play_rtdn_audience=GOOGLE_PLAY_RTDN_AUDIENCE,
                            play_rtdn_path_secret=GOOGLE_PLAY_RTDN_PATH_SECRET,
                        ),
                        name="api_server",
                    )
                )

        return tasks

    async def shutdown(self) -> None:
        """Gracefully shut down all engine components."""
        engine = self._engine
        log.info("Shutting down …")

        # Notify admin about active signals before cleanup (FINDING-013)
        active_count = len(engine.router.active_signals)
        if active_count > 0:
            try:
                await engine.telegram.send_admin_alert(
                    f"⚠️ Engine shutting down with {active_count} active signal(s).\n"
                    "State persisted — will resume on next boot."
                )
            except Exception as exc:
                log.warning("Failed to send shutdown alert: {}", exc)

        # Force a final synchronous persist of router state so the next boot
        # picks up every in-flight signal — even ones whose ``_schedule_persist``
        # task was still in-flight when the shutdown task started.
        try:
            await engine.router._persist_state()
        except Exception as exc:
            log.warning("Failed to persist router state on shutdown: {}", exc)

        # Persist circuit breaker state to Redis (FINDING-021)
        if hasattr(engine, "circuit_breaker"):
            try:
                await engine.circuit_breaker.save_state(engine._redis_client)
            except Exception as exc:
                log.warning("Failed to save circuit breaker state: {}", exc)

        tasks = list(engine._tasks)
        for t in tasks:
            t.cancel()
        await engine.router.stop()
        await engine.monitor.stop()
        await engine.telemetry.stop()
        if engine._ws_futures:
            await engine._ws_futures.stop()
        if getattr(engine, "_ws_futures_liq", None):
            await engine._ws_futures_liq.stop()
        if getattr(engine, "_ws_futures_mover", None):
            await engine._ws_futures_mover.stop()
        try:
            await engine.data_store.save_snapshot()
        except Exception as exc:
            log.error("Failed to save snapshot on shutdown: {}", exc)
        await engine.data_store.close()
        await engine.pair_mgr.close()
        await engine._exchange_mgr.close()
        if engine._scanner.spot_client:
            await engine._scanner.spot_client.close()
        try:
            await close_shared_session()
        except Exception as exc:
            log.warning("Failed to close AI engine shared session: {}", exc)
        if getattr(engine, "_openai_evaluator", None) is not None:
            try:
                await engine._openai_evaluator.close()
            except Exception as exc:
                log.warning("Failed to close OpenAI evaluator session: {}", exc)
        if getattr(engine, "_macro_watchdog", None) is not None:
            try:
                await engine._macro_watchdog.stop()
            except Exception as exc:
                log.warning("Failed to stop MacroWatchdog: {}", exc)
        if getattr(engine, "_trade_observer", None) is not None:
            try:
                await engine._trade_observer.stop()
            except Exception as exc:
                log.warning("Failed to stop TradeObserver: {}", exc)
        if getattr(engine, "_oi_poller", None) is not None:
            try:
                await engine._oi_poller.stop()
            except Exception as exc:
                log.warning("Failed to stop OIPoller: {}", exc)
        if getattr(engine, "_onchain_client", None) is not None:
            try:
                await engine._onchain_client.close()
            except Exception as exc:
                log.warning("Failed to close on-chain client session: {}", exc)
        await engine._redis_client.close()
        await engine.telegram.stop()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        engine._tasks = []
        log.info("Shutdown complete.")

    async def start_websockets(self) -> None:
        """Subscribe to WebSocket streams for Tier 1 (core) pairs only.

        Tier 2 and Tier 3 pairs use REST polling exclusively; subscribing them
        to WebSocket would exhaust the Binance stream limit and create event-loop
        pressure without proportional signal quality improvement.
        """
        engine = self._engine
        futures_kline_streams: List[str] = []
        futures_liq_streams: List[str] = []
        futures_aggtrade_streams: List[str] = []
        futures_depth_streams: List[str] = []

        # 2026-05-14: spot WS removed.  Engine is futures-only per CLAUDE.md
        # (75 USDT-M futures pairs scalped via SMC + order-flow logic).  The
        # spot WS manager was already dormant under ``TOP50_FUTURES_ONLY=true``
        # but the dead scaffolding added cognitive load during the WS bug
        # hunt.  The ``TOP50_FUTURES_ONLY`` flag is retained for now in case
        # an env-level rollback is needed; the corresponding pair_manager
        # paths still exist behind it.

        # Only Tier 1 futures symbols get WebSocket subscriptions
        tier1_futures = engine.pair_mgr.tier1_futures_symbols
        for sym in tier1_futures:
            s = sym.lower()
            futures_kline_streams.append(f"{s}@kline_1m")
            futures_kline_streams.append(f"{s}@kline_5m")
            # 15m was missing from this list until 2026-07-27, and nothing else
            # ever refreshed it for a core pair: ``seed_symbol`` runs on universe
            # entry (never, under TOP50_FUTURES_ONLY), ``WS_FALLBACK_POLL_INTERVALS``
            # is 1m/5m, and ``_gap_refill`` only refills subscribed streams.  Only
            # mover pairs — which are re-seeded every MOVER_CANDLE_REFRESH_SEC
            # precisely because they sit outside this subscription set — had live
            # 15m data.  So every core pair's 15m array was frozen at boot while
            # 15m ATR fed live SL/TP geometry, MTF weights, BTC-State, the BTC
            # regime kill switch and the SAR exit ledger.  Caught by replaying the
            # SAR ledger against real candles: 245 of 272 "RUNNING" rows had
            # already hit their trail (median 4.4h earlier), and resolution was
            # all-or-nothing per symbol — only the nine re-seeded movers ever
            # resolved.  Stamped SAR-alignment flags matched live data 96% on
            # those symbols and 60% (coin-flip) on every other.
            futures_kline_streams.append(f"{s}@kline_15m")
            futures_kline_streams.append(f"{s}@kline_1h")
            futures_kline_streams.append(f"{s}@kline_4h")
            # Separate @forceOrder (liquidation) streams into their own pool
            # to prevent liquidation cascades from starving kline connections.
            # During Extreme Fear events, the flood of forceOrder events across
            # 50 symbols creates event-loop pressure that delays last_pong
            # updates on kline connections, causing false staleness detections.
            futures_liq_streams.append(f"{s}@forceOrder")

        # ── Live aggressive trades (price-action program, Phase 2a) ────────
        # The engine has had a complete `trade` handler, a tick store, a cap,
        # five consumers and gate telemetry all along, and NO subscription —
        # so `data_store.ticks` served a seed-time REST snapshot and five call
        # sites read it as live. This is the subscription.
        #
        # Its own pool, for the same reason forceOrder has one: aggTrade is the
        # highest-rate stream we take, and a burst on it must not starve the
        # kline connections whose staleness detection the whole scan depends on.
        #
        # Bounded by AGGTRADE_MAX_SYMBOLS. WebSocket market streams cost no
        # REQUEST_WEIGHT at any rate, so the bound is about our own read loop
        # and not the vendor's quota — and the whole-universe decision comes
        # from the measured message rate on /diagnostics/data-intake.
        if AGGTRADE_STREAM_ENABLED:
            agg_symbols = list(tier1_futures)[:max(0, AGGTRADE_MAX_SYMBOLS)]
            futures_aggtrade_streams.extend(
                f"{sym.lower()}@aggTrade" for sym in agg_symbols
            )
            get_live_tick_store().note_subscribed(agg_symbols)

        # ── Live order-book depth (price-action program, Phase 2c) ─────────
        # The other half of layer 4. aggTrade above is executed aggression;
        # this is resting size. Four consumers were written for a book and
        # have been reading the one-level bookTicker snapshot — including the
        # OBI execution gate, whose own OBI_DEFAULT_LEVELS is 20.
        #
        # Partial-depth (a full top-N snapshot every interval), never the diff
        # stream: a diff consumer that misses a resync does not fail, it drifts
        # and keeps answering with confident wrong numbers.
        if DEPTH_STREAM_ENABLED:
            depth_symbols = list(tier1_futures)[:max(0, DEPTH_MAX_SYMBOLS)]
            futures_depth_streams.extend(
                f"{sym.lower()}@depth{DEPTH_STREAM_LEVELS}@{DEPTH_STREAM_SPEED_MS}ms"
                for sym in depth_symbols
            )
            get_depth_store().note_subscribed(depth_symbols)

        engine._ws_futures = WebSocketManager(
            engine._on_ws_message,
            market="futures",
            admin_alert_callback=engine.telegram.send_admin_alert,
            data_store=engine.data_store,
        )
        # Dedicated liquidation WebSocket manager — uses a separate connection
        # pool so that forceOrder event floods cannot stall kline connections.
        # admin_alert_callback is intentionally None: drops on this manager are
        # expected during Extreme Fear liquidation cascades and should not spam
        # the admin with alerts.
        # forceOrder streams fire only during liquidations and can be silent for
        # hours in calm markets.  Use a much higher staleness multiplier so these
        # connections are not incorrectly flagged as unhealthy.
        engine._ws_futures_liq = WebSocketManager(
            engine._on_ws_message,
            market="futures",
            admin_alert_callback=None,
            data_store=engine.data_store,
            label="futures_liq",
            staleness_multiplier=100,
        )

        # aggTrade is the highest-rate stream we take. Its own pool for the
        # same reason forceOrder has one — a burst must not stall the kline
        # connections whose staleness detection the whole scan depends on.
        # admin_alert_callback is None: this feed is a measurement lane, and a
        # drop on it degrades a panel rather than the money path.
        if futures_aggtrade_streams:
            engine._ws_futures_aggtrade = WebSocketManager(
                engine._on_ws_message,
                market="futures",
                admin_alert_callback=None,
                data_store=engine.data_store,
                label="futures_aggtrade",
            )

        # Depth gets its own pool rather than sharing the aggTrade one. Not for
        # rate — at 500ms x 40 symbols it is ~80 msg/s against aggTrade's
        # thousands — but because the two are graded on different clocks: an
        # aggTrade symbol may legitimately be silent for a minute, while depth
        # publishes unconditionally and silence on it is always a fault. Shared
        # pools would mean one staleness rule over two different meanings of
        # quiet, and independent rollback is the point of a separate phase.
        if futures_depth_streams:
            engine._ws_futures_depth = WebSocketManager(
                engine._on_ws_message,
                market="futures",
                admin_alert_callback=None,
                data_store=engine.data_store,
                label="futures_depth",
                # Depth is served on `/stream`, NOT on the `/market/stream`
                # path every other pool uses — Binance splits book data from
                # trade data and the two are mutually exclusive. The first cut
                # of this pool inherited `/market/stream` and shipped 40
                # streams, 40 silent, pool HEALTHY, store empty.
                routed_path=ROUTED_PATH_BOOK,
            )

        if futures_kline_streams:
            await engine._ws_futures.start(futures_kline_streams)
        if futures_liq_streams:
            await engine._ws_futures_liq.start(futures_liq_streams)
        if futures_aggtrade_streams and getattr(engine, "_ws_futures_aggtrade", None):
            await engine._ws_futures_aggtrade.start(futures_aggtrade_streams)
        if futures_depth_streams and getattr(engine, "_ws_futures_depth", None):
            await engine._ws_futures_depth.start(futures_depth_streams)

        # Real-time mover-ignition feed: the single all-market ticker array
        # stream `!ticker@arr` (every changed symbol, 1/sec) on its own
        # connection pool so its frame size can't stall klines. Drives the
        # ignition detector that promotes movers at minute-zero, replacing the
        # lagging 24h-%change trigger. One stream, no REST, no Firestore.
        if MOVER_IGNITION_ENABLED:
            engine._ws_futures_mover = WebSocketManager(
                engine._on_ws_message,
                market="futures",
                admin_alert_callback=None,
                data_store=engine.data_store,
                label="futures_mover",
            )
            await engine._ws_futures_mover.start(["!ticker@arr"])
            # Share the pending-ignition dict by reference: the WS handler fills
            # engine._mover_ignition_pending; the scanner drains it via this alias.
            engine._scanner.mover_ignition_pending = engine._mover_ignition_pending
            # The detector itself — its !ticker@arr meta is the only full-universe
            # (~600 pairs) mover source, so the scanner reads it to admit movers
            # outside the top-75 pair_mgr scan set.
            engine._scanner.mover_ignition_detector = engine._mover_ignition

        # Set critical pairs for REST fallback during WS outages
        top_futures = tier1_futures[:10]
        if engine._ws_futures and top_futures:
            engine._ws_futures.set_critical_pairs(top_futures)

        # Wire WS manager into the scanner
        engine._scanner.ws_futures = engine._ws_futures

        # Register Tier 1 futures symbols with the OI poller so it knows what to poll
        if getattr(engine, "_oi_poller", None) is not None:
            engine._oi_poller.set_symbols(list(tier1_futures))
