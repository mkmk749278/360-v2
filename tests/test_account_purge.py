"""The account purge, driven through the real stores.

Firestore and Firebase Auth are the only fakes.  The position index, the paper
registry, the CoinDCX store, the user store and the kill switch are the
production classes, because the danger here is one of them writing the data back
or losing somebody else's.
"""
from __future__ import annotations

import time
from types import SimpleNamespace

import pytest

from src import account_purge as ap
from src.api import firebase_auth, users
from src.auto_trade import pnl_history, trade_records
from src.execution import kill_switch, position_state
from src.execution.paper_book_registry import PaperBookFanout, PaperBookRegistry
from src.security import firestore_keystore
from src.venues.coindcx import positions as dcx

DAY = 86400.0


class _Snap:
    def __init__(self, ref):
        self.reference, self.id = ref, ref.path[-1]
        self.exists = ref.path in ref.db.docs

    def to_dict(self):
        return dict(self.reference.db.docs.get(self.reference.path, {}))


class _Doc:
    def __init__(self, db, path):
        self.db, self.path = db, path

    def collection(self, name):
        return _Coll(self.db, (*self.path, name))

    def collections(self):
        n = len(self.path)
        names = {p[n] for p in self.db.docs if len(p) > n and p[:n] == self.path}
        return [self.collection(x) for x in sorted(names)]

    def get(self):
        return _Snap(self)

    def set(self, data, merge=False):
        self.db.docs[self.path] = {**(self.db.docs.get(self.path, {}) if merge else {}), **data}

    def delete(self):
        self.db.docs.pop(self.path, None)


class _Coll:
    def __init__(self, db, path, limit=None):
        self.db, self.path, self.id, self._limit = db, path, path[-1], limit

    def document(self, name):
        return _Doc(self.db, (*self.path, name))

    def limit(self, n):
        return _Coll(self.db, self.path, n)

    def stream(self):
        hits = [p for p in self.db.docs if p[:-1] == self.path][: self._limit]
        self.db.reads += len(hits)
        return iter([_Snap(_Doc(self.db, p)) for p in hits])


class _Db:
    def __init__(self):
        self.docs, self.reads = {}, 0

    def collection(self, name):
        return _Coll(self, (name,))

    def batch(self):
        ops = []
        return SimpleNamespace(
            delete=ops.append, commit=lambda: [r.delete() for r in ops])


def _position(uid, sid, state):
    return position_state.Position(
        signal_id=sid, firebase_uid=uid, symbol="BTCUSDT", side="LONG",
        entry_price_target=100.0, sl_price=99.0, tp1_price=101.0,
        tp2_price=102.0, tp3_price=103.0, total_qty=1.0, state=state,
        entry_price_filled=100.0, tp1_qty=0.3, tp2_qty=0.3, tp3_qty=0.4)


def _dcx_position(uid):
    return dcx.CoinDCXPosition(
        uid=uid, signal_id="s", symbol="BTCUSDT", pair="B-BTC_USDT", side="LONG",
        state=dcx.CLOSED, margin_currency="INR", leverage=2, qty=1,
        entry_target=1, sl_price=1, tp_price=1)


@pytest.fixture
def world(tmp_path, monkeypatch):
    db = _Db()
    monkeypatch.setenv("PNL_HISTORY_PATH", str(tmp_path / "pnl.json"))
    monkeypatch.setattr("config.PAPER_BOOKS_DIR", str(tmp_path / "books"))
    monkeypatch.setattr(ap, "enabled", lambda: True)
    monkeypatch.setattr(firestore_keystore, "_db", db)
    monkeypatch.setattr(kill_switch, "_client", kill_switch.KillSwitchClient(db))
    monkeypatch.setattr(dcx, "_STORE", dcx.CoinDCXPositionStore(":memory:"))
    position_state.reset_for_test()
    monkeypatch.setattr(position_state, "_db", db)
    monkeypatch.setattr(position_state, "_index_active", True)
    user_store = users.UserStore(tmp_path / "lumin.sqlite")
    users.set_singleton(user_store)
    store = ap.DeletionStore(tmp_path / "lumin.sqlite")
    ap.set_store(store)

    auth = {"gone": None}   # uid -> last sign-in epoch
    deleted = []
    monkeypatch.setattr(firebase_auth, "is_initialised", lambda: True)
    monkeypatch.setattr(firebase_auth, "last_sign_in_at", auth.get)
    monkeypatch.setattr(
        firebase_auth, "delete_user",
        lambda uid: bool(deleted.append(uid) or auth.pop(uid, None)))

    registry = PaperBookRegistry(books_dir=tmp_path / "books")
    fanout = PaperBookFanout(registry)
    engine = SimpleNamespace(
        _paper_book_registry=registry, monitor=SimpleNamespace(_order_manager=fanout))
    w = SimpleNamespace(
        db=db, store=store, users=user_store, auth=auth, deleted=deleted,
        engine=engine, registry=registry, fanout=fanout, books=tmp_path / "books",
        later=time.time() + 2 * DAY)
    yield w
    trade_records.reset_for_test()
    position_state.reset_for_test()
    ap.set_store(None)
    store.close()
    users.reset_for_test()


def _seed(w, uid, user_id):
    for sid, state in (("open", position_state.PositionState.OPEN),
                       ("old", position_state.PositionState.CLOSED)):
        position_state.put_position(_position(uid, sid, state))
    w.db.docs[("users", uid, "dispatch_events", "e1")] = {"x": 1}
    w.db.docs[("users", uid)] = {"auto_trade_disabled": True}
    dcx.get_store().put(_dcx_position(uid))
    w.registry.get(user_id)
    w.fanout._holders.setdefault("sig", {})[user_id] = "full"
    w.books.mkdir(exist_ok=True)
    (w.books / f"paper_pnl_user_{user_id}.json").write_text("{}")
    trade_records._get_conn(w.registry._trades_db_path_for(user_id))
    pnl_history.record_close(f"paper:{user_id}", 1.0)


async def test_everything_goes_and_nobody_else_is_touched(world):
    w = world
    _seed(w, "gone", 7)
    _seed(w, "stays", 8)
    w.db.docs[("control", "disabled_uids")] = {"uids": ["gone", "stays"]}
    w.store.prepare("gone", 7)
    w.store.confirm("gone")

    assert (await ap.run_cycle(w.engine, now=w.later))["done"] == 1

    assert not [p for p in w.db.docs if "gone" in p]
    assert position_state.list_positions_for_user("gone") == []
    assert position_state.take_forgotten_uids() == {"gone"}
    assert "gone" not in position_state.take_dirty_uids()
    assert dcx.get_store().for_user("gone") == []
    assert w.registry.get_if_exists(7) is None
    assert w.fanout._holders == {"sig": {8: "full"}}
    assert not list(w.books.glob("*user_7*"))
    assert w.deleted == ["gone"]

    assert len([p for p in w.db.docs if "stays" in p]) == 4
    assert len(position_state.list_positions_for_user("stays")) == 1
    assert len(dcx.get_store().for_user("stays")) == 1
    assert len(list(w.books.glob("paper_*_user_8.*"))) >= 2
    assert set(pnl_history._load_history()) == {"paper:8"}
    assert w.db.docs[("control", "disabled_uids")]["uids"] == ["stays"]

    row = w.store._conn.execute("SELECT * FROM account_deletions").fetchone()
    assert (row["status"], row["firebase_uid"], row["user_id"]) == ("done", None, None)


async def test_off_or_too_recent_deletes_nothing(world, monkeypatch):
    w = world
    _seed(w, "gone", 7)
    w.store.prepare("gone", 7)
    w.store.confirm("gone")
    before = dict(w.db.docs)
    await ap.run_cycle(w.engine)                    # inside the 24h grace
    monkeypatch.setattr(ap, "enabled", lambda: False)
    await ap.run_cycle(w.engine, now=w.later)       # switched off
    assert w.db.docs == before
    assert w.deleted == []


@pytest.mark.parametrize("came_back", ["sign_in", "binance_key", "coindcx_key"])
async def test_an_account_in_use_again_is_never_purged(world, came_back):
    w = world
    _seed(w, "gone", 7)
    w.store.prepare("gone", 7)
    w.store.confirm("gone")
    if came_back == "sign_in":
        w.auth["gone"] = time.time() + 60
    else:
        w.db.docs[("users", "gone", came_back, "current")] = {"k": 1}
    before = dict(w.db.docs)
    assert (await ap.run_cycle(w.engine, now=w.later))["review"] == 1
    assert w.db.docs == before
    assert w.deleted == []
    assert ap.probe_overdue()[0] is False


async def test_a_sign_in_record_that_merely_survived_is_deleted(world):
    w = world
    w.auth["gone"] = time.time() - DAY
    w.store.prepare("gone", 7)
    w.store.confirm("gone")
    assert (await ap.run_cycle(w.engine, now=w.later))["done"] == 1
    assert w.auth == {}


async def test_the_read_budget_bounds_a_cycle_and_the_next_one_continues(world, monkeypatch):
    w = world
    monkeypatch.setattr("config.ACCOUNT_PURGE_MAX_DOCS", 10)
    for i in range(25):
        w.db.docs[("users", "gone", "dispatch_events", str(i))] = {}
    w.store.prepare("gone", 7)
    w.store.confirm("gone")
    assert (await ap.run_cycle(w.engine, now=w.later))["partial"] == 1
    assert w.db.reads == 10
    for _ in range(4):
        await ap.run_cycle(w.engine, now=w.later)
    assert not w.db.docs
    assert w.store.report()["by_status"] == {"done": 1}


async def test_nothing_pending_costs_no_firestore_read(world):
    await ap.run_cycle(world.engine, now=world.later)
    assert world.db.reads == 0


async def test_a_deletion_that_failed_at_the_row_is_cancelled(world):
    """The person was told it failed and still has the account."""
    w = world
    user = w.users.get_or_create_by_firebase_uid("gone", "+15550001111")
    w.store.prepare("gone", user.user_id)
    w.db.docs[("users", "gone", "positions", "a")] = {}
    assert (await ap.run_cycle(w.engine, now=w.later))["cancelled"] == 1
    assert w.db.docs and w.users.get_by_firebase_uid("gone")


async def test_a_row_recreated_by_a_live_token_is_removed(world):
    w = world
    w.store.prepare("gone", 9999)       # confirm() never ran either
    w.users.get_or_create_by_firebase_uid("gone", "+15550001111")
    assert (await ap.run_cycle(w.engine, now=w.later))["done"] == 1
    assert w.users.get_by_firebase_uid("gone") is None


async def test_one_failing_request_is_kept_and_does_not_block_the_next(world, monkeypatch):
    w = world
    for uid, n in (("bad", 1), ("good", 2)):
        w.store.prepare(uid, n)
        w.store.confirm(uid)

    def last(uid):
        if uid == "bad":
            raise RuntimeError("firebase down")

    monkeypatch.setattr(firebase_auth, "last_sign_in_at", last)
    out = await ap.run_cycle(w.engine, now=w.later)
    assert (out["failed"], out["done"]) == (1, 1)
    (left,) = w.store.report()["unfinished"]
    assert "firebase down" in left["detail"]


def test_an_unreadable_disabled_mirror_is_left_alone(world):
    """Rewriting it from nothing would re-enable every tripped user."""
    kill_switch.get_client().forget_user("gone")
    assert ("control", "disabled_uids") not in world.db.docs


def test_the_probe_pages_on_an_overdue_request_even_when_off(world, monkeypatch):
    monkeypatch.setattr(ap, "enabled", lambda: False)
    world.store.prepare("gone", 7)
    assert ap.probe_overdue()[0] is True
    world.store._conn.execute("UPDATE account_deletions SET requested_at = ?",
                              (time.time() - 15 * DAY,))
    ok, msg = ap.probe_overdue()
    assert ok is False and "OFF" in msg


def test_the_diag_entry_shows_no_identity(world):
    from src import diag_catalog

    world.store.prepare("secret-uid", 4242)
    out = diag_catalog.run("read.account_deletions", engine=None)
    assert out["ok"] and out["result"]["unfinished"]
    assert "secret-uid" not in str(out) and "4242" not in str(out)


def test_the_purge_ships_switched_off():
    import config

    assert config.ACCOUNT_PURGE_ENABLED is False


async def test_the_writer_removes_the_published_book():
    """The Redis hash has no expiry, so an emptied book is not a removed one."""
    import inspect

    from src.api import snapshot_writer

    src = inspect.getsource(snapshot_writer)
    assert src.index("take_forgotten_uids()") < src.index("client.hdel(")
