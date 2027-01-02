"""Development counterexamples: SQLite and Python, not production engines."""
import asyncio
import sqlite3
import threading
import unittest


class Contracts(unittest.TestCase):
    def test_keyset_mutable_order(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE items(id INTEGER PRIMARY KEY, score INTEGER)')
            db.executemany('INSERT INTO items VALUES (?,?)', [(1,10),(2,20),(3,30)])
            first=db.execute('SELECT id,score FROM items ORDER BY score,id LIMIT 2').fetchall()
            db.execute('UPDATE items SET score=40 WHERE id=1')
            db.execute('UPDATE items SET score=5 WHERE id=3')
            second=db.execute('SELECT id FROM items WHERE (score,id)>(?,?) ORDER BY score,id', (first[-1][1],first[-1][0])).fetchall()
            self.assertEqual(second,[(1,)])  # seen row repeats, unseen row disappears

    def test_row_count_not_idempotency(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE facts(id INTEGER PRIMARY KEY, value INTEGER)')
            db.execute('INSERT INTO facts VALUES(1,10)')
            before=db.execute('SELECT * FROM facts').fetchall()
            db.execute('UPDATE facts SET value=value+10 WHERE id=1')
            after=db.execute('SELECT * FROM facts').fetchall()
            self.assertEqual(len(before),len(after))
            self.assertNotEqual(before,after)

    def test_transactional_outbox_and_consumer(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('CREATE TABLE orders(id INTEGER PRIMARY KEY); CREATE TABLE outbox(id TEXT PRIMARY KEY); CREATE TABLE inbox(id TEXT PRIMARY KEY); CREATE TABLE ledger(value INTEGER); INSERT INTO ledger VALUES(0);')
            with self.assertRaises(RuntimeError):
                with db:
                    db.execute('INSERT INTO orders VALUES(1)')
                    db.execute("INSERT INTO outbox VALUES('e1')")
                    raise RuntimeError('before commit')
            self.assertEqual(db.execute('SELECT * FROM orders').fetchall(),[])
            self.assertEqual(db.execute('SELECT * FROM outbox').fetchall(),[])
            with db:
                db.execute('INSERT INTO orders VALUES(1)')
                db.execute("INSERT INTO outbox VALUES('e1')")
            self.assertEqual(db.execute('SELECT * FROM outbox').fetchall(),[('e1',)])
            for _ in range(2):
                with db:
                    inserted=db.execute("INSERT OR IGNORE INTO inbox VALUES('e1')").rowcount
                    if inserted:
                        db.execute('UPDATE ledger SET value=value+1')
            self.assertEqual(db.execute('SELECT value FROM ledger').fetchone(),(1,))

    def test_rollback_does_not_undo_external_effect(self):
        effects=[]
        with sqlite3.connect(':memory:') as db:
            db.create_function('external_effect',0,lambda: effects.append('sent') or 1)
            db.execute('CREATE TABLE t(v INTEGER)')
            db.execute('BEGIN')
            db.execute('INSERT INTO t SELECT external_effect()')
            db.rollback()
            self.assertEqual(db.execute('SELECT * FROM t').fetchall(),[])
            self.assertEqual(effects,['sent'])


class Cancellation(unittest.IsolatedAsyncioTestCase):
    async def test_cancel_waiter_not_thread(self):
        started, release, finished = (threading.Event() for _ in range(3))
        def work():
            started.set()
            release.wait(3)
            finished.set()
        task=asyncio.create_task(asyncio.to_thread(work))
        try:
            self.assertTrue(await asyncio.to_thread(started.wait,1))
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await task
            self.assertFalse(finished.is_set())
            release.set()
            self.assertTrue(await asyncio.to_thread(finished.wait,1))
        finally:
            release.set()


if __name__=='__main__':
    unittest.main()
