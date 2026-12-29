"""Local SQLite and deterministic data contracts; no production systems."""
import math
import sqlite3
import tempfile
from pathlib import Path


def check(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(f'{name}: PASS {actual!r}')


with tempfile.TemporaryDirectory() as directory:
    path = Path(directory)
    db = sqlite3.connect(path / 'source.db')
    db.executescript('''CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER);
    CREATE TABLE tags(order_id INTEGER, tag TEXT);
    INSERT INTO orders VALUES(1,100),(2,100);
    INSERT INTO tags VALUES(1,'a'),(1,'b'),(2,'a');
    CREATE TABLE excluded(id INTEGER);
    INSERT INTO excluded VALUES(1),(NULL);
    CREATE TABLE observations(day INTEGER, revision INTEGER, available INTEGER,
    value INTEGER, PRIMARY KEY(day,revision));
    INSERT INTO observations VALUES(1,1,1,10),(2,1,2,20),(2,2,5,22),(4,1,4,40);''')
    scalar = lambda sql: db.execute(sql).fetchone()[0]
    check('join_fanout', scalar('SELECT sum(amount) FROM orders JOIN tags ON orders.id=tags.order_id'), 300)
    check('distinct_amount_is_not_grain', scalar('SELECT sum(DISTINCT amount) FROM orders JOIN tags ON orders.id=tags.order_id'), 100)
    check('semijoin_correct_total', scalar('SELECT sum(amount) FROM orders WHERE EXISTS(SELECT 1 FROM tags WHERE tags.order_id=orders.id)'), 200)
    check('not_in_null', scalar('SELECT count(*) FROM orders WHERE id NOT IN (SELECT id FROM excluded)'), 0)
    check('not_exists', scalar('SELECT count(*) FROM orders o WHERE NOT EXISTS(SELECT 1 FROM excluded e WHERE e.id=o.id)'), 1)
    check('missing_expected_keys', sorted(set(range(1,5)) - {r[0] for r in db.execute('SELECT DISTINCT day FROM observations')}), [3])
    check('as_of_revision', scalar('SELECT value FROM observations WHERE day=2 AND available<=3 ORDER BY revision DESC LIMIT 1'), 20)
    check('current_revision', scalar('SELECT value FROM observations WHERE day=2 ORDER BY revision DESC LIMIT 1'), 22)
    with sqlite3.connect(path / 'backup.db') as backup:
        db.backup(backup)
    db.execute('UPDATE orders SET amount=0')
    db.commit()
    with sqlite3.connect(path / 'backup.db') as restored:
        check('restore_integrity', restored.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        check('restore_business_total', restored.execute('SELECT sum(amount) FROM orders').fetchone()[0], 200)
        check('source_changed_independently', scalar('SELECT sum(amount) FROM orders'), 0)
    db.close()

# Simulated version barrier, not a distributed lock or Redis implementation.
watermark = 2
cache = None
for revision, value in [(2, 'new'), (1, 'old')]:
    if revision >= watermark:
        cache = (revision, value)
check('stale_fill_rejected', cache, (2, 'new'))

# Synthetic source coverage and replay contract.
ledger = {}
def accept(key, payload):
    if key in ledger:
        return 'duplicate' if ledger[key] == payload else 'conflict'
    ledger[key] = payload
    return 'accepted'
check('receipt_first', accept(('source', 2, 1), 20), 'accepted')
check('receipt_duplicate', accept(('source', 2, 1), 20), 'duplicate')
check('receipt_conflict', accept(('source', 2, 1), 99), 'conflict')
check('receipt_unchanged', ledger[('source', 2, 1)], 20)

# RRF: independent toy rankings, not actual search relevance.
scores = {}
for ranking in [('A','B'), ('C','B')]:
    for rank, doc in enumerate(ranking, 1):
        scores[doc] = scores.get(doc, 0) + 1/(60+rank)
check('rrf_consensus_first', max(scores, key=scores.get), 'B')
check('rrf_unretrieved_absent', 'D' in scores, False)
check('drain_seconds', math.ceil(6000/(150-100)), 120)
check('deadline_budget', 2 + 3 + 2 <= 6, False)
