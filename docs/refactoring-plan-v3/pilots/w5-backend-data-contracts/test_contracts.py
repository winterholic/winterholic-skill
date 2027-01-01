import sqlite3
import unittest


def database():
    db = sqlite3.connect(':memory:')
    db.executescript('''
    CREATE TABLE item(id TEXT PRIMARY KEY, rev INTEGER NOT NULL, value TEXT NOT NULL);
    CREATE TABLE outbox(id TEXT PRIMARY KEY, payload TEXT NOT NULL);
    CREATE TABLE inbox(id TEXT PRIMARY KEY, payload TEXT NOT NULL);
    CREATE TABLE effects(id TEXT PRIMARY KEY, value TEXT NOT NULL);
    ''')
    return db


def write(db, key, rev, value):
    with db:
        old = db.execute('SELECT rev,value FROM item WHERE id=?', (key,)).fetchone()
        if old and rev == old[0]:
            if value != old[1]:
                raise ValueError('revision conflict')
            return 'duplicate'
        if old and rev < old[0]:
            return 'stale'
        db.execute('INSERT INTO item VALUES (?,?,?) ON CONFLICT(id) DO UPDATE SET rev=excluded.rev,value=excluded.value', (key, rev, value))
        db.execute('INSERT INTO outbox VALUES (?,?)', (f'{key}:{rev}', value))
        return 'applied'


def consume(db, event, payload):
    with db:
        old = db.execute('SELECT payload FROM inbox WHERE id=?', (event,)).fetchone()
        if old:
            if old[0] != payload:
                raise ValueError('event identity conflict')
            return 'duplicate'
        db.execute('INSERT INTO inbox VALUES (?,?)', (event, payload))
        db.execute('INSERT INTO effects VALUES (?,?)', (event, payload))
        return 'applied'


def conditional_write(db, key, expected, value):
    with db:
        return db.execute('UPDATE item SET rev=rev+1,value=? WHERE id=? AND rev=?', (value,key,expected)).rowcount


def coverage(expected, observed, mature):
    return (expected & mature) - observed, expected - mature - observed


def cache_fill(cache, generation, read_generation, value):
    if generation != read_generation:
        return False
    cache['value'] = value
    return True


class Contracts(unittest.TestCase):
    def setUp(self):
        self.db = database()
        self.addCleanup(self.db.close)

    def test_revision_replay_conflict(self):
        self.assertEqual(write(self.db,'a',2,'new'), 'applied')
        self.assertEqual(write(self.db,'a',1,'old'), 'stale')
        self.assertEqual(write(self.db,'a',2,'new'), 'duplicate')
        with self.assertRaises(ValueError):
            write(self.db,'a',2,'different')
        self.assertEqual(self.db.execute('SELECT rev,value FROM item').fetchall(), [(2,'new')])
        self.assertEqual(self.db.execute('SELECT count(*) FROM outbox').fetchone()[0],1)

    def test_outbox_rollback(self):
        with self.assertRaises(sqlite3.IntegrityError):
            with self.db:
                self.db.execute("INSERT INTO item VALUES ('a',1,'x')")
                self.db.execute("INSERT INTO outbox VALUES ('e','x')")
                self.db.execute("INSERT INTO outbox VALUES ('e','y')")
        self.assertEqual(self.db.execute('SELECT count(*) FROM item').fetchone()[0],0)
        self.assertEqual(self.db.execute('SELECT count(*) FROM outbox').fetchone()[0],0)

    def test_redelivery_after_commit(self):
        self.assertEqual(consume(self.db,'e','x'), 'applied')
        self.assertEqual(consume(self.db,'e','x'), 'duplicate')
        with self.assertRaises(ValueError):
            consume(self.db,'e','y')
        self.assertEqual(self.db.execute('SELECT * FROM effects').fetchall(), [('e','x')])

    def test_consumer_effect_failure_rolls_back_marker(self):
        self.db.execute("INSERT INTO effects VALUES ('e','existing')")
        self.db.commit()
        with self.assertRaises(sqlite3.IntegrityError):
            consume(self.db,'e','x')
        self.assertEqual(self.db.execute('SELECT count(*) FROM inbox').fetchone()[0],0)

    def test_conditional_update_rejects_stale_writer(self):
        write(self.db,'a',1,'initial')
        self.assertEqual(conditional_write(self.db,'a',1,'first'),1)
        self.assertEqual(conditional_write(self.db,'a',1,'second'),0)
        self.assertEqual(self.db.execute('SELECT rev,value FROM item').fetchone(),(2,'first'))

    def test_coverage_hole_and_immature(self):
        self.assertEqual(coverage({1,2,3,4,5},{1,3,4},{1,2,3,4}),({2},{5}))

    def test_stale_cache_fill_after_invalidation(self):
        cache = {'value':'old'}
        old_generation = 1
        cache.clear()
        self.assertFalse(cache_fill(cache,2,old_generation,'old'))
        self.assertTrue(cache_fill(cache,2,2,'new'))
        self.assertEqual(cache,{'value':'new'})

    def test_check_null_requires_not_null(self):
        self.db.execute('CREATE TABLE loose(v INTEGER CHECK(v > 0))')
        self.db.execute('INSERT INTO loose VALUES (NULL)')
        self.db.execute('CREATE TABLE strict(v INTEGER NOT NULL CHECK(v > 0))')
        for v in (None,0,-1):
            with self.assertRaises(sqlite3.IntegrityError):
                self.db.execute('INSERT INTO strict VALUES (?)',(v,))


if __name__ == '__main__':
    unittest.main()
