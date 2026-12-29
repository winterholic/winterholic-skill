"""Synthetic SQLite contract tests; not a PostgreSQL, broker, or production benchmark."""
import sqlite3
import tempfile
import unittest
from pathlib import Path


def create_ledger(db):
    db.executescript('''CREATE TABLE records (key TEXT, revision INTEGER, digest TEXT,
        amount INTEGER NOT NULL, PRIMARY KEY (key, revision));''')


def ingest(db, key, revision, digest, amount):
    with db:
        previous = db.execute('SELECT digest, amount FROM records WHERE key=? AND revision=?',
                              (key, revision)).fetchone()
        if previous is not None:
            if previous != (digest, amount):
                return 'CONFLICT'
            return 'DUPLICATE'
        db.execute('INSERT INTO records VALUES (?, ?, ?, ?)', (key, revision, digest, amount))
        return 'STORED'


def current(db):
    return dict(db.execute('''SELECT r.key, r.amount FROM records r WHERE r.revision =
        (SELECT MAX(s.revision) FROM records s WHERE s.key=r.key)'''))


class DataContracts(unittest.TestCase):
    def test_coverage_revision_replay(self):
        with sqlite3.connect(':memory:') as db:
            create_ledger(db)
            expected = {'d1', 'd2', 'd3', 'd4', 'd5'}
            self.assertEqual(ingest(db, 'd2', 2, 'b', 22), 'STORED')
            self.assertEqual(ingest(db, 'd2', 1, 'a', 20), 'STORED')
            self.assertEqual(ingest(db, 'd2', 2, 'b', 22), 'DUPLICATE')
            self.assertEqual(ingest(db, 'd2', 2, 'c', 23), 'CONFLICT')
            for key in ('d1', 'd4', 'd5'):
                ingest(db, key, 1, key, 10)
            self.assertEqual(expected - current(db).keys(), {'d3'})
            self.assertEqual(current(db)['d2'], 22)
            self.assertEqual(ingest(db, 'd3', 1, 'd3', 30), 'STORED')
            self.assertEqual(expected - current(db).keys(), set())
            self.assertEqual(db.execute('SELECT COUNT(*) FROM records').fetchone()[0], 6)

    def test_join_grain_and_null(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('''CREATE TABLE tx (id INTEGER PRIMARY KEY, amount INTEGER);
                INSERT INTO tx VALUES (1, 100), (2, 200);
                CREATE TABLE tags (tx_id INTEGER, label TEXT);
                INSERT INTO tags VALUES (1,'a'), (1,'b'), (2,'a'), (NULL,'unknown');''')
            wrong = db.execute('SELECT SUM(amount) FROM tx JOIN tags ON tx.id=tags.tx_id').fetchone()[0]
            right = db.execute('SELECT SUM(amount) FROM tx WHERE EXISTS (SELECT 1 FROM tags WHERE tx_id=tx.id)').fetchone()[0]
            self.assertEqual((wrong, right), (400, 300))
            db.execute('INSERT INTO tx VALUES (3, 50)')
            self.assertEqual(db.execute('SELECT id FROM tx WHERE id NOT IN (SELECT tx_id FROM tags)').fetchall(), [])
            self.assertEqual(db.execute('SELECT id FROM tx WHERE NOT EXISTS (SELECT 1 FROM tags WHERE tx_id=tx.id)').fetchall(), [(3,)])

    def test_restore_independent_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = sqlite3.connect(':memory:')
            try:
                create_ledger(source)
                ingest(source, 'd1', 1, 'old', 10)
                target_path = Path(tmp) / 'copy.sqlite'
                target = sqlite3.connect(target_path)
                try:
                    source.backup(target)
                finally:
                    target.close()
                ingest(source, 'd1', 2, 'new', 20)
                restored = sqlite3.connect(target_path)
                try:
                    self.assertEqual(restored.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
                    self.assertEqual(current(restored), {'d1': 10})
                    self.assertEqual(current(source), {'d1': 20})
                finally:
                    restored.close()
            finally:
                source.close()


if __name__ == '__main__':
    unittest.main(verbosity=2)
