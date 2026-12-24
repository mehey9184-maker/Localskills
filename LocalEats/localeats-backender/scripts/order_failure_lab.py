#!/usr/bin/env python3
"""Synthetic SQLite rehearsal. No network, business records, provider or deployment.
Run python order_failure_lab.py; --legacy demonstrates deliberately broken patterns.
SQLite's serialized writers are not proof of production PostgreSQL concurrency.
"""
import argparse
import concurrent.futures
from contextlib import closing
import sqlite3
import tempfile
import threading
import unittest
from pathlib import Path

class Conflict(Exception): pass
class LostResponse(Exception): pass
class Interrupted(Exception): pass

class Model:
    def __init__(self, path, legacy=False):
        self.path, self.legacy = path, legacy
        with closing(self.connect()) as db, db:
            db.executescript("""
                CREATE TABLE menu(item TEXT PRIMARY KEY, cents INTEGER NOT NULL, revision INTEGER NOT NULL);
                INSERT INTO menu VALUES ('fictional-kota',2500,7);
                CREATE TABLE orders(id INTEGER PRIMARY KEY, uid TEXT NOT NULL, intent TEXT NOT NULL,
                  item TEXT NOT NULL, cents INTEGER NOT NULL, menu_revision INTEGER NOT NULL,
                  stage TEXT NOT NULL DEFAULT 'pending', revision INTEGER NOT NULL DEFAULT 0,
                  paid INTEGER NOT NULL DEFAULT 0, shop TEXT NOT NULL DEFAULT 'fictional-shop');
                CREATE TABLE outbox(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL, event TEXT NOT NULL,
                  revision INTEGER NOT NULL, handled INTEGER NOT NULL DEFAULT 0);
                CREATE TABLE inbox(event_id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL);
            """)
            if not legacy:
                db.execute("CREATE UNIQUE INDEX intent_scope ON orders(uid,intent)")
                db.execute("CREATE UNIQUE INDEX event_scope ON outbox(order_id,event,revision)")
    def connect(self):
        return sqlite3.connect(self.path, timeout=5)
    def submit(self, uid, intent, item, displayed_cents, menu_revision, failure=None):
        db = self.connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            if not self.legacy:
                prev = db.execute("SELECT id,item,cents,menu_revision FROM orders WHERE uid=? AND intent=?",(uid,intent)).fetchone()
                if prev:
                    if tuple(prev[1:]) != (item,displayed_cents,menu_revision):
                        raise Conflict("attempt reused with different intent")
                    db.commit()
                    return prev[0]
            current = db.execute("SELECT cents,revision FROM menu WHERE item=?",(item,)).fetchone()
            if current is None or (not self.legacy and current != (displayed_cents,menu_revision)):
                raise Conflict("price or revision changed; review again")
            order_id = db.execute("INSERT INTO orders(uid,intent,item,cents,menu_revision) VALUES (?,?,?,?,?)",
                                  (uid,intent,item,displayed_cents if self.legacy else current[0],menu_revision)).lastrowid
            if failure == "before_event":
                if self.legacy: db.commit()
                raise Interrupted("process interruption")
            db.execute("INSERT INTO outbox(order_id,event,revision) VALUES (?,?,0)", (order_id,"pending"))
            db.commit()
            if failure == "response_lost":
                raise LostResponse("committed but client did not receive reply")
            return order_id
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
    def set_price(self, cents):
        with closing(self.connect()) as db, db:
            db.execute("UPDATE menu SET cents=?,revision=revision+1",(cents,))
    def transition(self, order_id, shop, expected_revision, target):
        db = self.connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT stage,revision,paid FROM orders WHERE id=? AND shop=?",(order_id,shop)).fetchone()
            if row is None: raise Conflict("not found")
            stage, rev, paid = row
            if not self.legacy and (rev != expected_revision or
               (stage,target) not in {("pending","preparing"),("preparing","ready"),("ready","collected")} or
               (target=="collected" and not paid)):
                raise Conflict("invalid or stale transition")
            # This toy transaction serializes writers; production must enforce
            # the exact expected revision/state at the authoritative boundary.
            db.execute("UPDATE orders SET stage=?,revision=revision+1 WHERE id=? AND shop=?", (target,order_id,shop))
            db.execute("INSERT INTO outbox(order_id,event,revision) VALUES (?,?,?)",(order_id,target,rev+1))
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
    def project_event(self, event_id):
        with closing(self.connect()) as db, db:
            event = db.execute("SELECT order_id FROM outbox WHERE id=?", (event_id,)).fetchone()
            if event is None: raise Conflict("unknown event")
            # Projection is an internal DB side effect, not external push delivery.
            db.execute("INSERT OR IGNORE INTO inbox(event_id,order_id) VALUES (?,?)",(event_id,event[0]))
            db.execute("UPDATE outbox SET handled=1 WHERE id=?",(event_id,))
    def rows(self, table):
        assert table in {"orders","outbox","inbox"}
        with closing(self.connect()) as db, db:
            return db.execute(f"SELECT * FROM {table}").fetchall()

class ReviewLab(unittest.TestCase):
    legacy = False
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.m = Model(Path(self.tmp.name)/"demo.sqlite",self.legacy)
    def submit(self, uid="fictional-a", intent="attempt-1", **kw):
        return self.m.submit(uid,intent,"fictional-kota",kw.pop("displayed_cents",2500),kw.pop("menu_revision",7),**kw)
    def test_lost_response_reuses_one_order_and_event(self):
        with self.assertRaises(LostResponse): self.submit(failure="response_lost")
        first = self.m.rows("orders")[0][0]
        self.assertEqual(self.submit(), first)
        self.assertEqual(len(self.m.rows("orders")),1)
        self.assertEqual(len(self.m.rows("outbox")),1)
    def test_intent_payload_conflict(self):
        self.submit()
        with self.assertRaises(Conflict): self.submit(displayed_cents=2600)
        self.assertEqual(len(self.m.rows("orders")),1)
    def test_different_accounts_do_not_share_idempotency(self):
        self.assertNotEqual(self.submit(),self.submit(uid="fictional-b"))
    def test_changed_price_needs_review_before_write(self):
        self.m.set_price(3000)
        with self.assertRaises(Conflict): self.submit()
        self.assertEqual(self.m.rows("orders"),[])
        self.assertEqual(self.m.rows("outbox"),[])
        self.assertIsInstance(self.submit(displayed_cents=3000,menu_revision=8),int)
    def test_interruption_before_outbox_is_atomic(self):
        with self.assertRaises(Interrupted): self.submit(failure="before_event")
        self.assertEqual(self.m.rows("orders"),[])
        self.assertEqual(self.m.rows("outbox"),[])
    def test_parallel_same_intent_single_commit(self):
        barrier = threading.Barrier(2)
        def worker():
            barrier.wait(timeout=3)
            return self.submit()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            a,b=[f.result() for f in (pool.submit(worker),pool.submit(worker))]
        self.assertEqual(a,b)
        self.assertEqual(len(self.m.rows("orders")),1)
    def test_two_merchant_tabs_one_revision_winner(self):
        order=self.submit()
        barrier=threading.Barrier(2)
        def worker():
            barrier.wait(timeout=3)
            try:
                self.m.transition(order,"fictional-shop",0,"preparing")
                return True
            except Conflict:
                return False
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            result=[f.result() for f in (pool.submit(worker),pool.submit(worker))]
        self.assertEqual(sorted(result),[False,True])
        self.assertEqual(len(self.m.rows("outbox")),2)
    def test_no_collection_or_payment_from_ready(self):
        order=self.submit()
        self.m.transition(order,"fictional-shop",0,"preparing")
        self.m.transition(order,"fictional-shop",1,"ready")
        with self.assertRaises(Conflict): self.m.transition(order,"fictional-shop",2,"collected")
    def test_duplicate_internal_projection_is_idempotent(self):
        self.submit()
        event_id=self.m.rows("outbox")[0][0]
        self.m.project_event(event_id)
        self.m.project_event(event_id)
        self.assertEqual(len(self.m.rows("inbox")),1)
    def test_wrong_shop_cannot_transition(self):
        order=self.submit()
        with self.assertRaises(Conflict): self.m.transition(order,"other-fictional-shop",0,"preparing")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy",action="store_true",help="run intentionally defective teaching model; failures expected")
    options=parser.parse_args()
    ReviewLab.legacy=options.legacy
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(ReviewLab)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
