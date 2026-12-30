import sqlite3
import unittest


class Contracts(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript('''
            PRAGMA foreign_keys = ON;
            CREATE TABLE stock(id INTEGER PRIMARY KEY, qty INTEGER NOT NULL CHECK(qty >= 0));
            INSERT INTO stock VALUES(1, 1);
            CREATE TABLE orders(id TEXT PRIMARY KEY, product INTEGER REFERENCES stock(id));
            CREATE TABLE outbox(id TEXT PRIMARY KEY REFERENCES orders(id));
            CREATE TABLE inbox(id TEXT PRIMARY KEY);
            CREATE TABLE counter(value INTEGER NOT NULL);
            INSERT INTO counter VALUES(0);
            CREATE TABLE observations(day INTEGER PRIMARY KEY, revision INTEGER NOT NULL, value INTEGER NOT NULL);
        ''')

    def reserve(self, key, fail=False):
        with self.db:
            if self.db.execute('SELECT 1 FROM orders WHERE id=?', (key,)).fetchone():
                return True
            if not self.db.execute('UPDATE stock SET qty=qty-1 WHERE id=1 AND qty>0').rowcount:
                return False
            self.db.execute('INSERT INTO orders VALUES(?,1)', (key,))
            self.db.execute('INSERT INTO outbox VALUES(?)', (key,))
            if fail:
                raise RuntimeError('simulated transaction failure')
            return True

    def consume(self, key, fail=False):
        with self.db:
            if not self.db.execute('INSERT OR IGNORE INTO inbox VALUES(?)', (key,)).rowcount:
                return False
            self.db.execute('UPDATE counter SET value=value+1')
            if fail:
                raise RuntimeError('simulated consumer failure')
            return True

    def ingest(self, day, revision, value):
        with self.db:
            old = self.db.execute('SELECT revision,value FROM observations WHERE day=?', (day,)).fetchone()
            if old and old[0] == revision and old[1] != value:
                raise ValueError('revision conflict')
            self.db.execute('''INSERT INTO observations VALUES(?,?,?)
                ON CONFLICT(day) DO UPDATE SET revision=excluded.revision,value=excluded.value
                WHERE excluded.revision > observations.revision''', (day, revision, value))

    def test_atomic_outbox_rollback(self):
        with self.assertRaises(RuntimeError):
            self.reserve('a', fail=True)
        self.assertEqual(self.db.execute('SELECT qty FROM stock').fetchone(), (1,))
        for table in ('orders', 'outbox'):
            self.assertEqual(self.db.execute('SELECT COUNT(*) FROM ' + table).fetchone(), (0,))
        self.assertTrue(self.reserve('a'))
        self.assertEqual(self.db.execute('SELECT id FROM outbox').fetchall(), [('a',)])

    def test_reservation_duplicate_and_limit(self):
        self.assertTrue(self.reserve('a'))
        self.assertTrue(self.reserve('a'))
        self.assertFalse(self.reserve('b'))
        self.assertEqual(self.db.execute('SELECT qty FROM stock').fetchone(), (0,))
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM orders').fetchone(), (1,))

    def test_consumer_recovery_and_duplicate(self):
        with self.assertRaises(RuntimeError):
            self.consume('a', fail=True)
        self.assertEqual(self.db.execute('SELECT value FROM counter').fetchone(), (0,))
        self.assertTrue(self.consume('a'))
        self.assertFalse(self.consume('a'))
        self.assertEqual(self.db.execute('SELECT value FROM counter').fetchone(), (1,))

    def test_schema_constraints(self):
        with self.assertRaises(sqlite3.IntegrityError), self.db:
            self.db.execute('UPDATE stock SET qty=-1')
        with self.assertRaises(sqlite3.IntegrityError), self.db:
            self.db.execute("INSERT INTO orders VALUES('bad',2)")
        self.assertEqual(self.db.execute('SELECT qty FROM stock').fetchone(), (1,))

    def test_gap_revision_and_backfill(self):
        for day in (1, 2, 4, 5):
            self.ingest(day, 1, day * 10)
        observed = {row[0] for row in self.db.execute('SELECT day FROM observations')}
        self.assertEqual(max(observed), 5)
        self.assertEqual(set(range(1, 6)) - observed, {3})
        self.ingest(3, 2, 31)
        self.ingest(3, 1, 30)
        self.ingest(3, 2, 31)
        with self.assertRaises(ValueError):
            self.ingest(3, 2, 99)
        self.assertEqual(self.db.execute('SELECT revision,value FROM observations WHERE day=3').fetchone(), (2,31))
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM observations').fetchone(), (5,))


if __name__ == '__main__':
    unittest.main(verbosity=2)
