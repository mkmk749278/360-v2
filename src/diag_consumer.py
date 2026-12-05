"""Diagnostic-catalog channel consumer — BRPOP, not the writer's cycle (2026-11-20).

The diag channel (``snapshot:cmd:diag``) was drained only inside
``SnapshotWriter``'s loop, which runs every ~15s and longer when a cycle
overruns. The API side polls for the answer for ``DIAG_POLL_TIMEOUT_SEC``
(25s), so a slow writer cycle made a call time out with "the engine did not
answer". On 2026-11-20 that was **2 of 3 calls** through the analyst's MCP
tools, the surface the hourly analyst depends on. CLAUDE.md had named the
fix and left it unbuilt: drain the queue on its own BRPOP task, as the kill
switch (``safety_switch_bridge``) and the manual-take queue already do.

This is that task. A blocked BRPOP costs nothing while idle. It runs the
**same** handler the writer uses (:func:`handle_envelope`), so the stale-request
refusal, the catalog's allow-list and the result TTL are identical whichever
consumer pops a request. The writer's bounded drain stays as a fallback: if
this task ever dies, requests are still served, just at the old latency.
Both consumers pop atomically, so no request runs twice.

What may run is decided by ``src/diag_catalog.py`` alone. This module chooses
nothing, and action entries still obey ``DIAG_ACTIONS_ENABLED``.
"""
from __future__ import annotations

import asyncio
import collections
import json
import threading
import time
from typing import Any, Deque, Dict, List, Optional

from src.api import snapshot_store as _store
from src.utils import get_logger

log = get_logger("diag_consumer")

_BRPOP_TIMEOUT_S = 5
_ERROR_BACKOFF_S = 3.0

# ── timing (2026-12-05) ──────────────────────────────────────────────────────
# The hourly analyst saw 5 of 9 parallel calls time out at 25s, then the same
# calls answered in ~3s an hour later, and nothing recorded which request was
# slow or whether the event loop was held. Every request is now timed in three
# parts (queue wait, time holding the loop, time in a worker thread), and a
# loop-lag sampler records any stall of the loop itself, whatever caused it.

#: A request whose queue wait + run exceeds this is recorded in the slow ring.
SLOW_TOTAL_S = 10.0
#: A loop stall at least this long is recorded in the lag ring.
LAG_RECORD_S = 1.0
_LAG_TICK_S = 0.5
_RING = 30

_timing_lock = threading.Lock()
_by_key: Dict[str, Dict[str, Any]] = {}
_slow: Deque[Dict[str, Any]] = collections.deque(maxlen=_RING)
_lag: Dict[str, Any] = {"samples": 0, "max_s": 0.0, "stalls": 0,
                        "started_at": None}
_lag_ring: Deque[Dict[str, Any]] = collections.deque(maxlen=_RING)


def _poll_timeout() -> float:
    try:
        from config import DIAG_POLL_TIMEOUT_SEC
        return float(DIAG_POLL_TIMEOUT_SEC)
    except Exception:  # noqa: BLE001 — a missing config is a default, not a fault
        return 25.0


def record_request(key: str, wait_s: Optional[float], loop_s: Optional[float],
                   took_s: Optional[float], ok: bool, *,
                   now: Optional[float] = None) -> None:
    """Count one served request. ``wait_s`` is None when the envelope carried
    no queue timestamp: unknown, never zero."""
    now = time.time() if now is None else now
    total = (wait_s or 0.0) + (took_s or 0.0)
    late = wait_s is not None and total > _poll_timeout()
    with _timing_lock:
        k = _by_key.setdefault(key, {"n": 0, "failed": 0, "late": 0,
                                     "max_wait_s": 0.0, "max_loop_s": 0.0,
                                     "max_took_s": 0.0, "sum_took_s": 0.0})
        k["n"] += 1
        k["failed"] += 0 if ok else 1
        k["late"] += 1 if late else 0
        k["max_wait_s"] = max(k["max_wait_s"], wait_s or 0.0)
        k["max_loop_s"] = max(k["max_loop_s"], loop_s or 0.0)
        k["max_took_s"] = max(k["max_took_s"], took_s or 0.0)
        k["sum_took_s"] += took_s or 0.0
        if wait_s is None or total >= SLOW_TOTAL_S or late:
            _slow.append({"at": round(now, 1), "key": key,
                          "wait_s": None if wait_s is None else round(wait_s, 2),
                          "loop_s": None if loop_s is None else round(loop_s, 3),
                          "took_s": None if took_s is None else round(took_s, 3),
                          "late": late, "ok": ok})


def record_lag(lag_s: float, *, now: Optional[float] = None) -> None:
    now = time.time() if now is None else now
    with _timing_lock:
        _lag["samples"] += 1
        _lag["max_s"] = max(_lag["max_s"], lag_s)
        if lag_s >= LAG_RECORD_S:
            _lag["stalls"] += 1
            _lag_ring.append({"at": round(now, 1), "lag_s": round(lag_s, 2)})


async def loop_lag_sampler() -> None:
    """Sleep ``_LAG_TICK_S`` and measure the overshoot: time the loop was held."""
    with _timing_lock:
        _lag["started_at"] = time.time()
    while True:
        t0 = time.perf_counter()
        await asyncio.sleep(_LAG_TICK_S)
        record_lag(max(0.0, time.perf_counter() - t0 - _LAG_TICK_S))


def timing_snapshot() -> Dict[str, Any]:
    """What ``read.diag_timing`` returns."""
    with _timing_lock:
        by_key = {k: {**v, "mean_took_s": round(v["sum_took_s"] / v["n"], 3) if v["n"] else None}
                  for k, v in _by_key.items()}
        for v in by_key.values():
            v.pop("sum_took_s", None)
            for f in ("max_wait_s", "max_loop_s", "max_took_s"):
                v[f] = round(v[f], 3)
        slow: List[Dict[str, Any]] = list(_slow)[::-1]
        lag = dict(_lag)
        lag["max_s"] = round(lag["max_s"], 3)
        lag_ring = list(_lag_ring)[::-1]
    return {
        "readable": True,
        "poll_timeout_s": _poll_timeout(),
        "slow_total_s": SLOW_TOTAL_S,
        "by_key": dict(sorted(by_key.items(), key=lambda kv: -kv[1]["max_took_s"])),
        "slow": slow,
        "loop_lag": {**lag, "running": lag["started_at"] is not None,
                     "record_threshold_s": LAG_RECORD_S, "recent_stalls": lag_ring},
        "note": ("Since this engine process started. wait_s is time in the queue "
                 "before a consumer picked the request up; loop_s is time the entry "
                 "held the event loop (everything else in the engine waits on it); "
                 "took_s includes any worker-thread part. 'late' means the API had "
                 "already given up (wait + took > poll_timeout_s). loop_lag is "
                 "measured independently of any request, so a stall caused by "
                 "something else still shows. Counts reset on restart."),
    }


async def handle_envelope(raw: Any, engine: Any, redis_client: Any) -> bool:
    """Run one queued diag request and publish its result. True if published.

    Shared by this consumer and ``SnapshotWriter._apply_pending_diag_cmds``,
    so the two drains cannot drift apart.
    """
    from src import diag_catalog

    try:
        env = json.loads(raw)
        req_id = str(env.get("request_id") or "")
        key = str(env.get("key") or "")
        args = env.get("args") if isinstance(env.get("args"), dict) else {}
        queued_at = float(env.get("ts") or 0.0)
    except Exception:
        log.warning("diag: unparseable envelope, dropped")
        return False
    if not req_id:
        return False
    # A stale envelope is one the caller stopped waiting for: running it spends
    # engine time on an answer nobody will read, and for an action it applies a
    # change whose requester is long gone.
    popped = time.time()
    wait_s = (popped - queued_at) if queued_at else None
    if wait_s is not None and wait_s > _store.DIAG_CMD_STALE_S:
        out = {"ok": False, "key": key, "error": "stale request — not run"}
    else:
        out = await diag_catalog.run_async(key, engine, args)
    if wait_s is not None:
        out["queue_wait_sec"] = round(wait_s, 3)
    record_request(key, wait_s, out.get("loop_sec"), out.get("took_sec"),
                   bool(out.get("ok")))
    try:
        await redis_client.client.set(
            _store.KEY_DIAG_RESULT_PREFIX + req_id,
            json.dumps(out, default=str),
            ex=_store.TTL_DIAG_RESULT,
        )
        return True
    except Exception:
        log.exception("diag: could not publish result")
        return False


class DiagConsumer:
    """Blocks on ``snapshot:cmd:diag`` and answers each request immediately."""

    def __init__(self, engine: Any, redis_client: Any) -> None:
        self._engine = engine
        self._redis = redis_client
        self.served = 0
        self.errors = 0

    async def start(self) -> None:
        log.info("DiagConsumer started — draining {} (brpop {}s)",
                 _store.KEY_CMD_DIAG, _BRPOP_TIMEOUT_S)
        # Tied to this task's lifetime: cancelled with it, never orphaned.
        lag_task = asyncio.create_task(loop_lag_sampler(), name="diag_loop_lag")
        try:
            await self._serve()
        finally:
            lag_task.cancel()

    async def _serve(self) -> None:
        from config import DIAG_CONSUMER_CONCURRENCY

        # Bounded concurrency (2026-12-05). Served one at a time, a slow
        # offloaded read at the head of the queue timed out every request
        # behind it. The semaphore is acquired BEFORE popping, so at the bound
        # requests stay in Redis rather than piling up as tasks here.
        sem = asyncio.Semaphore(max(1, int(DIAG_CONSUMER_CONCURRENCY)))
        inflight: set = set()
        try:
            while True:
                await sem.acquire()
                popped = False
                try:
                    if not self._redis.available:
                        await asyncio.sleep(_ERROR_BACKOFF_S)
                        continue
                    item = await self._redis.client.brpop(
                        _store.KEY_CMD_DIAG, timeout=_BRPOP_TIMEOUT_S)
                    if item is None:
                        continue
                    _key, raw = item
                    task = asyncio.create_task(self._handle(raw, sem))
                    popped = True
                    inflight.add(task)
                    task.add_done_callback(inflight.discard)
                except asyncio.CancelledError:
                    log.info("DiagConsumer stopped")
                    raise
                except Exception as exc:  # noqa: BLE001 — the consumer must survive
                    self.errors += 1
                    from src import fail_open
                    fail_open.record("diag_consumer.cycle", exc)
                    await asyncio.sleep(_ERROR_BACKOFF_S)
                finally:
                    if not popped:
                        sem.release()
        finally:
            for t in inflight:
                t.cancel()

    async def _handle(self, raw: Any, sem: asyncio.Semaphore) -> None:
        try:
            if await handle_envelope(raw, self._engine, self._redis):
                self.served += 1
        except Exception as exc:  # noqa: BLE001 — one request must not kill the consumer
            self.errors += 1
            from src import fail_open
            fail_open.record("diag_consumer.request", exc)
        finally:
            sem.release()
