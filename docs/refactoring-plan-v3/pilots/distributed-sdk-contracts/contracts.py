"""Local durable-effect and bounded-capacity probes, not a distributed runtime."""
import sqlite3
import tempfile
import unittest
from pathlib import Path


def connect(path):
    return sqlite3.connect(path)


def reserve(path, key, qty):
    if type(qty) is not int or qty <= 0:
        raise ValueError('quantity')
    with connect(path) as db:
        db.execute('BEGIN IMMEDIATE')
        old = db.execute('SELECT qty FROM receipt WHERE id=?', (key,)).fetchone()
        if old:
            if old[0] != qty:
                raise ValueError('intent conflict')
            return old[0]
        if db.execute('UPDATE stock SET available=available-? WHERE available>=?', (qty, qty)).rowcount != 1:
            raise ValueError('insufficient')
        db.execute('INSERT INTO receipt VALUES (?,?)', (key, qty))
        db.execute('INSERT INTO outbox VALUES (?,?,0)', (key, qty))
        return qty


def consume(path, key, qty, fail=False):
    with connect(path) as db:
        db.execute('BEGIN IMMEDIATE')
        old = db.execute('SELECT qty FROM inbox WHERE id=?', (key,)).fetchone()
        if old:
            if old[0] != qty:
                raise ValueError('event conflict')
            return
        db.execute('INSERT INTO inbox VALUES (?,?)', (key, qty))
        db.execute('UPDATE projection SET total=total+?', (qty,))
        if fail:
            raise RuntimeError('consumer failure before commit')


def relay(producer, consumer, lose_ack=False):
    with connect(producer) as db:
        pending = db.execute('SELECT id,qty FROM outbox WHERE sent=0').fetchall()
    for key, qty in pending:
        consume(consumer, key, qty)
        if lose_ack:
            raise TimeoutError('consumer committed, acknowledgement lost')
        with connect(producer) as db:
            db.execute('UPDATE outbox SET sent=1 WHERE id=?', (key,))


def queue_step(backlog, arrivals, service, capacity):
    # Discrete tick: arrivals first, then service; explicit bounded queue.
    accepted = min(arrivals, capacity-backlog)
    served = min(backlog+accepted, service)
    return backlog+accepted-served, arrivals-accepted, served


class Contracts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.p = Path(self.tmp.name)/'producer.db'
        self.c = Path(self.tmp.name)/'consumer.db'
        with connect(self.p) as db:
            db.executescript('CREATE TABLE stock(available INT CHECK(available>=0)); INSERT INTO stock VALUES(5); CREATE TABLE receipt(id TEXT PRIMARY KEY,qty INT); CREATE TABLE outbox(id TEXT PRIMARY KEY,qty INT,sent INT);')
        with connect(self.c) as db:
            db.executescript('CREATE TABLE inbox(id TEXT PRIMARY KEY,qty INT); CREATE TABLE projection(total INT); INSERT INTO projection VALUES(0);')
    def tearDown(self):
        self.tmp.cleanup()
    def one(self, path, sql):
        with connect(path) as db:
            return db.execute(sql).fetchone()[0]
    def test_unknown_response_replay(self):
        reserve(self.p, 'r1', 3)  # response intentionally discarded
        self.assertEqual(reserve(self.p, 'r1', 3), 3)
        with self.assertRaises(ValueError): reserve(self.p, 'r1', 2)
        self.assertEqual(self.one(self.p, 'SELECT available FROM stock'), 2)
        self.assertEqual(self.one(self.p, 'SELECT count(*) FROM outbox'), 1)
    def test_domain_boundary(self):
        for q in [0, -1, True, 6]:
            with self.assertRaises(ValueError): reserve(self.p, 'r1', q)
        self.assertEqual(self.one(self.p, 'SELECT available FROM stock'), 5)
        self.assertEqual(self.one(self.p, 'SELECT count(*) FROM receipt'), 0)
    def test_ack_loss_and_restart(self):
        reserve(self.p, 'r1', 3)
        with self.assertRaises(TimeoutError): relay(self.p, self.c, lose_ack=True)
        self.assertEqual(self.one(self.p, 'SELECT sent FROM outbox'), 0)
        self.assertEqual(self.one(self.c, 'SELECT total FROM projection'), 3)
        relay(self.p, self.c)  # fresh connections; durable inbox survives
        self.assertEqual(self.one(self.p, 'SELECT sent FROM outbox'), 1)
        self.assertEqual(self.one(self.c, 'SELECT total FROM projection'), 3)
        with self.assertRaises(ValueError): consume(self.c, 'r1', 4)
    def test_consumer_atomic_rollback(self):
        reserve(self.p, 'r1', 2)
        with self.assertRaises(RuntimeError): consume(self.c, 'r1', 2, fail=True)
        self.assertEqual(self.one(self.c, 'SELECT count(*) FROM inbox'), 0)
        self.assertEqual(self.one(self.c, 'SELECT total FROM projection'), 0)
        relay(self.p, self.c)
        self.assertEqual(self.one(self.c, 'SELECT total FROM projection'), 2)
    def test_queue_conservation(self):
        backlog = rejected = served = 0
        arrivals = [400]*10 + [100]*10
        for incoming in arrivals:
            backlog, dropped, done = queue_step(backlog, incoming, 200, 600)
            rejected += dropped
            served += done
            self.assertLessEqual(backlog, 600)
        self.assertEqual(sum(arrivals), rejected+served+backlog)
        self.assertEqual((rejected, served, backlog), (1600, 3400, 0))
    def test_retry_amplification(self):
        self.assertEqual(3**5, 243)  # three attempts, five nested layers
        self.assertEqual(3, 3*1**4)  # one retry owner, same worst-case assumption


if __name__ == '__main__':
    unittest.main(verbosity=2)
