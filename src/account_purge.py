"""Finish deleting an account: everything ``DELETE /api/account`` cannot do inline.

Why this exists (2026-12-24).  The route revoked the exchange keys and deleted
the SQLite user row, and nothing else.  The Firebase sign-in record, every trade
and dispatch event under ``users/{uid}`` in Firestore, the CoinDCX records and
the per-user paper book stayed forever.  The privacy policy promises they go, so
this module makes that sentence true.

How it works:

* The route writes a REQUEST to ``account_deletions`` (same SQLite file as the
  user row) before it deletes the row, because the row is the only place the
  uid and ``user_id`` appear together and both are needed later.  It confirms
  the request after the row is gone.
* :func:`run_cycle` runs in the ENGINE process, which owns the in-memory
  position index and the paper books.  Deleting the documents from the api
  process would leave the engine's copies to be written back.
* A request waits :data:`ACCOUNT_PURGE_GRACE_SEC` first.  A Firebase ID token
  stays valid for up to an hour after the account is gone and the position
  worker needs a minute to stop, so an immediate purge could be undone by a
  late write.
* When every store reports nothing left, the uid and ``user_id`` are blanked on
  the request.  What remains is a date and some counts.

**It never purges an account that is in use.**  If deleting the sign-in record
failed and the person signed in again, or an exchange key exists again, the
request is parked as ``review`` and nothing is touched.

**It never talks to an exchange.**  A trade still open at deletion keeps the
stop and target that rest on the exchange; the key is already gone, so the
engine could not manage it either way.

Cost: with nothing pending a cycle is one local SQLite query.  With requests
pending it is bounded by ``ACCOUNT_PURGE_MAX_DOCS`` Firestore documents per
cycle, spent before each delete batch, and ``ACCOUNT_PURGE_MAX_JOBS`` requests.

Not deleted, by the published policy: ``play_purchases`` and
``referral_commissions`` (tax, refunds, fraud) and encrypted backups.
"""

from __future__ import annotations

import asyncio
import json
import sqlite3
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from src.utils import get_logger

log = get_logger("account_purge")

PREPARING = "preparing"   # the route has started; the user row may still exist
CONFIRMED = "confirmed"   # the user row is gone; the rest is owed
REVIEW = "review"         # the account is in use again; a person must decide
DONE = "done"

#: Key collections under ``users/{uid}``.  The route deletes both before it
#: confirms, so either one existing here means the account is in use again.
_KEY_COLLECTIONS = ("binance_key", "coindcx_key")

#: Unfinished past this many days pages.  The published limit is 30.
OVERDUE_DAYS = 14.0

_SCHEMA = """
CREATE TABLE IF NOT EXISTS account_deletions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    firebase_uid    TEXT,
    user_id         INTEGER,
    status          TEXT    NOT NULL,
    requested_at    REAL    NOT NULL,
    last_attempt_at REAL    NOT NULL DEFAULT 0,
    completed_at    REAL,
    detail          TEXT    NOT NULL DEFAULT '',
    removed         TEXT    NOT NULL DEFAULT '{}',
    UNIQUE (firebase_uid, user_id)
);
"""


class AccountInUse(Exception):
    """The account came back after the request.  Purging it would destroy it."""


@dataclass
class Request:
    id: int
    firebase_uid: str
    user_id: int          # 0 when there was no user row at request time
    status: str
    requested_at: float
    removed: Dict[str, int]


class DeletionStore:
    """The request ledger.  One connection per process, WAL, same file as users."""

    def __init__(self, path: Path | str) -> None:
        self._lock = threading.RLock()
        if str(path) != ":memory:":
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(
            str(path), check_same_thread=False, isolation_level=None,
        )
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA busy_timeout=5000")
        self._conn.executescript(_SCHEMA)

    def prepare(self, firebase_uid: str, user_id: int = 0) -> None:
        """Record the request.  A repeat restarts it (and its clock)."""
        with self._lock:
            self._conn.execute(
                "INSERT INTO account_deletions "
                "(firebase_uid, user_id, status, requested_at) VALUES (?,?,?,?) "
                "ON CONFLICT (firebase_uid, user_id) DO UPDATE SET "
                "status = excluded.status, requested_at = excluded.requested_at, "
                "detail = ''",
                (firebase_uid, int(user_id), PREPARING, time.time()),
            )

    def confirm(self, firebase_uid: str) -> None:
        """The user row is gone: every request for this uid is now owed."""
        with self._lock:
            self._conn.execute(
                "UPDATE account_deletions SET status = ? "
                "WHERE firebase_uid = ? AND status = ?",
                (CONFIRMED, firebase_uid, PREPARING),
            )

    def due(self, *, before: float, limit: int) -> List[Request]:
        """Requests old enough to purge, least recently attempted first, so one
        that keeps failing cannot starve the rest."""
        with self._lock:
            rows = self._conn.execute(
                "SELECT * FROM account_deletions WHERE status IN (?, ?) "
                "AND requested_at <= ? ORDER BY last_attempt_at, requested_at LIMIT ?",
                (CONFIRMED, PREPARING, before, int(limit)),
            ).fetchall()
        return [
            Request(
                id=r["id"], firebase_uid=r["firebase_uid"],
                user_id=int(r["user_id"] or 0), status=r["status"],
                requested_at=r["requested_at"], removed=json.loads(r["removed"]),
            )
            for r in rows
        ]

    def record(self, req: Request, *, status: str, detail: str = "") -> None:
        now = time.time()
        with self._lock:
            if status == DONE:
                self._conn.execute(
                    "UPDATE account_deletions SET firebase_uid = NULL, user_id = NULL, "
                    "status = ?, last_attempt_at = ?, completed_at = ?, detail = '', "
                    "removed = ? WHERE id = ?",
                    (DONE, now, now, json.dumps(req.removed), req.id),
                )
            else:
                self._conn.execute(
                    "UPDATE account_deletions SET status = ?, last_attempt_at = ?, "
                    "detail = ?, removed = ? WHERE id = ?",
                    (status, now, detail[:300], json.dumps(req.removed), req.id),
                )

    def cancel(self, req: Request) -> None:
        """Drop a request whose user row was never deleted."""
        with self._lock:
            self._conn.execute("DELETE FROM account_deletions WHERE id = ?", (req.id,))

    def report(self) -> Dict[str, Any]:
        """Counts and unfinished requests.  Carries no uid and no user id."""
        now = time.time()
        with self._lock:
            by_status = {
                r["status"]: r["n"] for r in self._conn.execute(
                    "SELECT status, COUNT(*) AS n FROM account_deletions GROUP BY status"
                )
            }
            rows = self._conn.execute(
                "SELECT * FROM account_deletions WHERE status != ? "
                "ORDER BY requested_at LIMIT 50", (DONE,),
            ).fetchall()
        return {
            "by_status": by_status,
            "unfinished": [
                {
                    "request": r["id"], "status": r["status"],
                    "age_days": round((now - r["requested_at"]) / 86400, 2),
                    "attempted": bool(r["last_attempt_at"]),
                    "detail": r["detail"], "removed": json.loads(r["removed"]),
                }
                for r in rows
            ],
        }

    def close(self) -> None:
        with self._lock:
            self._conn.close()


_store: Optional[DeletionStore] = None
_store_lock = threading.Lock()


def get_store() -> DeletionStore:
    """The process-wide store, opened on first use so no boot path can forget it."""
    global _store
    with _store_lock:
        if _store is None:
            from config import LUMIN_DB_PATH

            _store = DeletionStore(LUMIN_DB_PATH)
        return _store


def set_store(store: Optional[DeletionStore]) -> None:
    global _store
    with _store_lock:
        _store = store


def enabled() -> bool:
    from src import runtime_tunables

    return bool(runtime_tunables.get("account_purge_enabled"))


# ---------------------------------------------------------------------------
# The purge
# ---------------------------------------------------------------------------


def _check_not_in_use(db: Any, req: Request) -> None:
    """Raise :class:`AccountInUse` unless the account is still deleted.

    A sign-in record that merely survived is deleted here; one that was signed
    in to after the request is not ours to delete.
    """
    from src.api import firebase_auth

    if not firebase_auth.is_initialised():
        raise RuntimeError("firebase auth not initialised in this process")
    last_sign_in = firebase_auth.last_sign_in_at(req.firebase_uid)
    if last_sign_in is not None and last_sign_in > req.requested_at:
        raise AccountInUse("signed in again after the request")
    user_doc = db.collection("users").document(req.firebase_uid)
    for name in _KEY_COLLECTIONS:
        if any(True for _ in user_doc.collection(name).limit(1).stream()):
            raise AccountInUse(f"{name} exists again")
    if firebase_auth.delete_user(req.firebase_uid):
        req.removed["sign_in"] = req.removed.get("sign_in", 0) + 1


def _purge_firestore(db: Any, req: Request, budget: int) -> Tuple[int, bool]:
    """Delete everything under ``users/{uid}``.  ``(budget left, finished)``.

    The subcollections are asked for, not listed here, so one added later is
    covered without anyone remembering this file.
    """
    from src import firestore_reads as _reads
    from src.execution import kill_switch

    user_doc = db.collection("users").document(req.firebase_uid)
    for coll in user_doc.collections():
        while True:
            if budget <= 0:
                return 0, False
            page = min(budget, 100)
            budget -= page
            docs = list(coll.limit(page).stream())
            _reads.record("account_purge.list", max(len(docs), 1))
            if docs:
                batch = db.batch()
                for doc in docs:
                    batch.delete(doc.reference)
                batch.commit()
                req.removed[coll.id] = req.removed.get(coll.id, 0) + len(docs)
            if len(docs) < page:
                break
    # The user document holds the breaker flag, which is mirrored on a shared
    # safety document.  The kill switch owns both.
    if kill_switch.is_initialised():
        kill_switch.get_client().forget_user(req.firebase_uid)
    else:
        user_doc.delete()
    return budget, True


def _purge_sqlite(req: Request) -> List[int]:
    """CoinDCX records, plus any user row a still-valid token recreated.
    Returns the user ids whose paper books must go."""
    from src.api import users
    from src.venues.coindcx import positions as dcx_positions

    n = dcx_positions.get_store().delete_for_user(req.firebase_uid)
    if n:
        req.removed["coindcx_positions"] = req.removed.get("coindcx_positions", 0) + n
    user_ids = [req.user_id] if req.user_id else []
    user_store = users.get_singleton()
    if user_store is None:
        raise RuntimeError("user store not registered")
    ghost = user_store.get_by_firebase_uid(req.firebase_uid)
    if ghost is not None:
        user_store.delete_by_id(ghost.user_id)
        user_ids.append(ghost.user_id)
    return user_ids


async def _purge_one(db: Any, req: Request, budget: int, engine: Any) -> Tuple[int, bool]:
    from src.execution import exchange_positions, position_state

    await asyncio.to_thread(_check_not_in_use, db, req)
    # Memory first: a document deleted while the engine still holds the position
    # would be written back by the position's next event.
    position_state.forget_user(req.firebase_uid)
    exchange_positions.forget_user(req.firebase_uid)
    budget, finished = await asyncio.to_thread(_purge_firestore, db, req, budget)
    if not finished:
        return budget, False
    user_ids = await asyncio.to_thread(_purge_sqlite, req)

    # On the loop: the paper books and the daily-PnL file are only ever touched
    # from here, so no lock is needed.
    from config import PAPER_BOOKS_DIR
    from src.execution.paper_book_registry import delete_book_files

    manager = getattr(getattr(engine, "monitor", None), "_order_manager", None)
    for user_id in user_ids:
        registry = getattr(engine, "_paper_book_registry", None)
        if registry is not None:
            registry.forget(user_id)
        if manager is not None and hasattr(manager, "forget_user"):
            manager.forget_user(user_id)
        n = delete_book_files(PAPER_BOOKS_DIR, user_id)
        if n:
            req.removed["paper_files"] = req.removed.get("paper_files", 0) + n
    return budget, True


async def run_cycle(engine: Any, *, now: Optional[float] = None) -> Dict[str, int]:
    """One pass over the due requests.  Never raises for a single request."""
    from config import (
        ACCOUNT_PURGE_GRACE_SEC, ACCOUNT_PURGE_MAX_DOCS, ACCOUNT_PURGE_MAX_JOBS,
    )
    from src import fail_open
    from src.api import users
    from src.security import firestore_keystore

    counts = {"done": 0, "partial": 0, "review": 0, "failed": 0, "cancelled": 0}
    if not enabled():
        return counts
    store = get_store()
    before = (time.time() if now is None else now) - ACCOUNT_PURGE_GRACE_SEC
    due = await asyncio.to_thread(
        store.due, before=before, limit=ACCOUNT_PURGE_MAX_JOBS
    )
    if not due:
        return counts
    db = firestore_keystore._db
    budget = ACCOUNT_PURGE_MAX_DOCS
    for req in due:
        try:
            if db is None:
                raise RuntimeError("firestore not initialised in this process")
            if req.status == PREPARING:
                # The route stopped between recording and confirming.  If the
                # row is still there, the person was told it failed.
                user_store = users.get_singleton()
                if user_store is None:
                    raise RuntimeError("user store not registered")
                row = await asyncio.to_thread(
                    user_store.get_by_firebase_uid, req.firebase_uid
                )
                # A row with a NEW id was recreated by a still-valid token after
                # the deletion went through; only the original row means it did not.
                if row is not None and int(row.user_id) == req.user_id:
                    store.cancel(req)
                    counts["cancelled"] += 1
                    continue
            if budget <= 0:
                break
            budget, finished = await _purge_one(db, req, budget, engine)
            store.record(req, status=DONE if finished else CONFIRMED,
                         detail="" if finished else "more left, continues next cycle")
            counts["done" if finished else "partial"] += 1
        except AccountInUse as exc:
            log.warning("account purge: request {} parked for review: {}", req.id, exc)
            store.record(req, status=REVIEW, detail=str(exc))
            counts["review"] += 1
        except Exception as exc:  # noqa: BLE001 — one request must not stop the rest
            fail_open.record("account_purge.request", exc)
            log.exception("account purge: request {} failed, will retry", req.id)
            store.record(req, status=req.status, detail=f"{type(exc).__name__}: {exc}")
            counts["failed"] += 1
    log.info("account purge cycle: {}", counts)
    return counts


async def run_loop(engine: Any) -> None:
    from config import ACCOUNT_PURGE_INTERVAL_SEC
    from src import fail_open

    while True:
        await asyncio.sleep(max(60, ACCOUNT_PURGE_INTERVAL_SEC))
        try:
            await run_cycle(engine)
        except Exception as exc:  # noqa: BLE001
            fail_open.record("account_purge.cycle", exc)
            log.exception("account purge cycle failed")


# ---------------------------------------------------------------------------
# Observability
# ---------------------------------------------------------------------------


def report() -> Dict[str, Any]:
    return {"enabled": enabled(), "overdue_after_days": OVERDUE_DAYS,
            "published_limit_days": 30, **get_store().report()}


def probe_overdue() -> Tuple[bool, str]:
    """Liveness probe.  Runs whether or not the purge is switched on: a promise
    going stale behind an off switch is the case that must page."""
    rep = report()
    state = "on" if rep["enabled"] else "OFF"
    open_ = rep["unfinished"]
    late = [r for r in open_ if r["age_days"] > OVERDUE_DAYS]
    parked = [r for r in open_ if r["status"] == REVIEW]
    if late or parked:
        return False, (
            f"account deletion: {len(late)} unfinished past {OVERDUE_DAYS:.0f} days "
            f"(published limit 30), {len(parked)} need a decision; purge is {state}"
        )
    return True, f"{len(open_)} account deletion(s) in progress, purge is {state}"
