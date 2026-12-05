"""The diag channel's BRPOP consumer (2026-11-20).

The writer drained this queue on its ~15s cycle against a 25s API poll, and 2
of 3 analyst MCP calls timed out. The consumer answers on arrival and shares
the writer's handler, so the two cannot drift.
"""
from __future__ import annotations

import asyncio
import inspect
import json
import time

import pytest

from src import diag_consumer
from src.api import snapshot_store as _store


class _FakeRedis:
    def __init__(self, items=()):
        self.list = list(items)
        self.kv: dict[str, str] = {}

    async def brpop(self, _key, timeout=0):
        if self.list:
            return (_key, self.list.pop())
        await asyncio.sleep(0.01)
        return None

    async def set(self, key, val, ex=None):
        self.kv[key] = val


class _Bridge:
    def __init__(self, items=()):
        self.client = _FakeRedis(items)
        self.available = True


def _env(rid, key="read.scan_executor", age=0.0):
    return json.dumps({"request_id": rid, "key": key, "args": {}, "ts": time.time() - age})


async def _run_until_drained(consumer, bridge, n):
    task = asyncio.create_task(consumer.start())
    for _ in range(200):
        if len(bridge.client.kv) >= n:
            break
        await asyncio.sleep(0.01)
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task


async def test_a_queued_request_is_answered_without_waiting_for_a_writer_cycle():
    bridge = _Bridge([_env("a1")])
    c = diag_consumer.DiagConsumer(object(), bridge)
    await _run_until_drained(c, bridge, 1)
    out = json.loads(bridge.client.kv[_store.KEY_DIAG_RESULT_PREFIX + "a1"])
    assert out["ok"] is False and out["error"].startswith("unavailable:")
    assert c.served == 1


async def test_stale_and_malformed_envelopes_follow_the_shared_rules():
    bridge = _Bridge(["{not json", _env("old", age=_store.DIAG_CMD_STALE_S + 30)])
    c = diag_consumer.DiagConsumer(object(), bridge)
    await _run_until_drained(c, bridge, 1)
    out = json.loads(bridge.client.kv[_store.KEY_DIAG_RESULT_PREFIX + "old"])
    assert "stale" in out["error"]


def test_writer_and_consumer_share_one_handler():
    from src.api.snapshot_writer import SnapshotWriter
    src = inspect.getsource(SnapshotWriter._apply_pending_diag_cmds)
    assert "handle_envelope" in src and "diag_catalog.run" not in src


def test_consumer_is_started_in_isolated_mode_behind_its_switch():
    from config import DIAG_CONSUMER_ENABLED
    from src import bootstrap
    src = inspect.getsource(bootstrap)
    assert "DiagConsumer(engine, engine._redis_client).start()" in src
    assert DIAG_CONSUMER_ENABLED is True


# ── timing (2026-12-05) ─────────────────────────────────────────────────────

@pytest.fixture
def clean_timing():
    with diag_consumer._timing_lock:
        diag_consumer._by_key.clear()
        diag_consumer._slow.clear()
        diag_consumer._lag_ring.clear()
        diag_consumer._lag.update(samples=0, max_s=0.0, stalls=0, started_at=None)
    yield


async def test_each_request_is_timed_and_a_late_one_is_named(clean_timing):
    late_age = diag_consumer._poll_timeout() + 5      # the API has given up
    bridge = _Bridge([_env("fast"), _env("late", age=late_age)])
    c = diag_consumer.DiagConsumer(object(), bridge)
    await _run_until_drained(c, bridge, 2)
    snap = diag_consumer.timing_snapshot()
    k = snap["by_key"]["read.scan_executor"]
    assert k["n"] == 2 and k["late"] == 1
    assert k["max_wait_s"] >= late_age - 1
    assert [s["late"] for s in snap["slow"]] == [True], "only the late one is slow"
    out = json.loads(bridge.client.kv[_store.KEY_DIAG_RESULT_PREFIX + "fast"])
    assert "queue_wait_sec" in out and "loop_sec" in out


def test_an_envelope_with_no_queue_time_is_unknown_not_fast(clean_timing):
    diag_consumer.record_request("read.x", None, 0.01, 0.01, True)
    snap = diag_consumer.timing_snapshot()
    assert snap["slow"][0]["wait_s"] is None and snap["by_key"]["read.x"]["late"] == 0


async def test_the_lag_sampler_sees_a_blocked_loop(clean_timing, monkeypatch):
    # Scaled down so the suite stays fast: 20ms ticks, 100ms counts as a stall.
    monkeypatch.setattr(diag_consumer, "_LAG_TICK_S", 0.02)
    monkeypatch.setattr(diag_consumer, "LAG_RECORD_S", 0.1)
    task = asyncio.create_task(diag_consumer.loop_lag_sampler())
    await asyncio.sleep(0.05)
    time.sleep(0.3)                   # hold the loop, as a sync SQLite wait would
    await asyncio.sleep(0.05)
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task
    lag = diag_consumer.timing_snapshot()["loop_lag"]
    assert lag["running"] and lag["stalls"] >= 1 and lag["max_s"] >= 0.2
    assert lag["recent_stalls"][0]["lag_s"] >= 0.2


async def test_the_sampler_stops_with_the_consumer(clean_timing):
    bridge = _Bridge([])
    c = diag_consumer.DiagConsumer(object(), bridge)
    await _run_until_drained(c, bridge, 0)
    await asyncio.sleep(0)
    assert not [t for t in asyncio.all_tasks() if t.get_name() == "diag_loop_lag"]


def test_the_timing_read_is_in_the_catalog():
    from src import diag_catalog
    out = diag_catalog.run("read.diag_timing", object(), {})
    assert out["ok"] and "loop_lag" in out["result"] and "by_key" in out["result"]


# ── bounded concurrency (2026-12-05) ────────────────────────────────────────

def _fake_run(slow_s):
    async def run_async(key, engine, args=None):
        if key == "read.slow":
            await asyncio.sleep(slow_s)          # stands in for an offloaded read
        return {"ok": True, "key": key, "took_sec": 0.0, "loop_sec": 0.0}
    return run_async


async def _until(pred, limit=0.25):
    deadline = time.monotonic() + limit
    while time.monotonic() < deadline and not pred():
        await asyncio.sleep(0.005)
    return pred()


async def test_a_slow_request_does_not_hold_up_the_ones_behind_it(clean_timing, monkeypatch):
    """Live, 2026-12-05: read.analyst_outcomes took ~14s at the head of a
    serial queue and the chart and book calls behind it missed the 25s poll."""
    from src import diag_catalog
    monkeypatch.setattr(diag_catalog, "run_async", _fake_run(0.4))
    monkeypatch.setattr("config.DIAG_CONSUMER_CONCURRENCY", 4)
    # brpop pops from the end, so the slow request is served first.
    bridge = _Bridge([_env("fast", key="read.fast"), _env("slow", key="read.slow")])
    c = diag_consumer.DiagConsumer(object(), bridge)
    task = asyncio.create_task(c.start())
    kv = bridge.client.kv
    try:
        assert await _until(lambda: _store.KEY_DIAG_RESULT_PREFIX + "fast" in kv)
        assert _store.KEY_DIAG_RESULT_PREFIX + "slow" not in kv, "fast answered first"
        assert await _until(lambda: _store.KEY_DIAG_RESULT_PREFIX + "slow" in kv, 1.0)
    finally:
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task


async def test_concurrency_is_bounded(clean_timing, monkeypatch):
    from src import diag_catalog
    monkeypatch.setattr(diag_catalog, "run_async", _fake_run(0.4))
    monkeypatch.setattr("config.DIAG_CONSUMER_CONCURRENCY", 1)
    bridge = _Bridge([_env("fast", key="read.fast"), _env("slow", key="read.slow")])
    c = diag_consumer.DiagConsumer(object(), bridge)
    task = asyncio.create_task(c.start())
    try:
        assert not await _until(
            lambda: _store.KEY_DIAG_RESULT_PREFIX + "fast" in bridge.client.kv, 0.2), \
            "with a bound of 1 the fast request waits behind the slow one"
        assert bridge.client.list, "unserved requests stay in Redis, not in tasks"
    finally:
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
