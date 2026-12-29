"""Local synthetic business contracts; no remote systems or real user data."""
import sqlite3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def check(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(name, 'PASS', repr(actual))


# Real timezone conversion: distinct instants can have the same wall time.
zone = ZoneInfo('America/New_York')
a = datetime(2025, 11, 2, 1, 30, tzinfo=zone, fold=0)
b = a.replace(fold=1)
check('fold_distinct_instants', int(b.timestamp() - a.timestamp()), 3600)
missing = datetime(2025, 3, 9, 2, 30, tzinfo=zone)
check('spring_gap_roundtrip', missing.astimezone(timezone.utc).astimezone(zone).hour, 3)

# Local event consumer: only a contiguous stream may advance its cursor.
version, total = 1, 10
def apply(seq, delta):
    global version, total
    if seq <= version:
        return 'duplicate'
    if seq != version + 1:
        return 'gap'
    version, total = seq, total + delta
    return 'applied'
check('gap_detected', apply(3, 4), 'gap')
check('gap_does_not_advance', (version, total), (1, 10))
check('contiguous_replay', (apply(2, 2), apply(3, 4), total), ('applied', 'applied', 16))
check('duplicate_has_no_effect', (apply(3, 4), total), ('duplicate', 16))

# Actual SQLite ledger: a receipt and a local effect share a transaction.
db = sqlite3.connect(':memory:')
db.executescript('CREATE TABLE receipt(id TEXT PRIMARY KEY); CREATE TABLE ledger(amount INTEGER NOT NULL);')
def record(event_id, amount, fail=False):
    try:
        with db:
            db.execute('INSERT INTO receipt VALUES (?)', (event_id,))
            db.execute('INSERT INTO ledger VALUES (?)', (amount,))
            if fail:
                raise RuntimeError('synthetic failure')
    except sqlite3.IntegrityError:
        return 'duplicate'
    except RuntimeError:
        return 'rolled_back'
    return 'recorded'
check('receipt_and_effect_rollback', record('event-a', 100, True), 'rolled_back')
check('receipt_rollback_count', db.execute('SELECT count(*) FROM receipt').fetchone()[0], 0)
check('receipt_retry_success', record('event-a', 100), 'recorded')
check('receipt_duplicate', record('event-a', 100), 'duplicate')
check('ledger_single_effect', db.execute('SELECT sum(amount) FROM ledger').fetchone()[0], 100)
db.close()

# Synthetic notification state and logging projection; no actual messages.
state = {'accepted': True, 'delivered': None, 'opened': None}
check('accepted_not_delivered', state['delivered'], None)
raw = {'event': 'job_finished', 'outcome': 'success', 'private_note': 'synthetic'}
allowed = {'event', 'outcome'}
check('log_projection', sorted(k for k in raw if k in allowed), ['event', 'outcome'])
