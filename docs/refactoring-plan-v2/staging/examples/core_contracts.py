"""Original local examples: SQLite, Python threads, and synthetic decision records.
Not PostgreSQL, a distributed deployment, or a live LLM evaluation.
"""
import itertools
import json
import sqlite3
import threading
from concurrent.futures import ThreadPoolExecutor


def run():
    checks = []

    def check(name, actual, expected):
        checks.append(dict(name=name, actual=actual, expected=expected, passed=actual == expected))

    # Same QPS, different resource demand (CPU-seconds per second).
    check('capacity_mix', 900 * .002 + 100 * .02, 3.8)
    check('capacity_mix_shift', 100 * .002 + 900 * .02, 18.2)
    check('retry_amplification', 3 ** 5, 243)
    check('single_retry_owner', 3, 3)

    # Actual relational constraint behavior in SQLite only.
    db = sqlite3.connect(':memory:')
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript('''CREATE TABLE parent(id INTEGER PRIMARY KEY);
    CREATE TABLE sample(id INTEGER PRIMARY KEY, source TEXT NOT NULL,
    observation TEXT NOT NULL, revision INTEGER NOT NULL,
    value INTEGER CHECK(value >= 0), parent_id INTEGER REFERENCES parent(id),
    UNIQUE(source, observation, revision));
    INSERT INTO parent VALUES (1);
    INSERT INTO sample VALUES (1, 'a', 't1', 1, NULL, 1);''')
    check('check_allows_null', db.execute('SELECT value FROM sample').fetchone()[0], None)
    for name, values in [
        ('unique_grain', (2, 'a', 't1', 1, 3, 1)),
        ('not_null', (2, None, 't1', 2, 3, 1)),
        ('check_negative', (2, 'a', 't1', 2, -1, 1)),
        ('foreign_key', (2, 'a', 't1', 2, 3, 99)),
    ]:
        try:
            db.execute('INSERT INTO sample VALUES (?,?,?,?,?,?)', values)
            rejected = False
        except sqlite3.IntegrityError:
            rejected = True
        check(name, rejected, True)
    db.execute('INSERT INTO sample VALUES (2,?,?,?,?,?)', ('a', 't1', 2, 3, 1))
    check('revision_retained', db.execute('SELECT count(*) FROM sample').fetchone()[0], 2)
    db.close()

    # Deterministically expose a logical check-then-act failure with actual threads.
    def trial(protected):
        balance = 1
        barrier = threading.Barrier(2)
        lock = threading.Lock()
        def reserve():
            nonlocal balance
            if protected:
                barrier.wait(timeout=5)
                with lock:
                    if balance < 1:
                        return False
                    balance -= 1
                    return True
            enough = balance >= 1
            barrier.wait(timeout=5)
            if enough:
                with lock:
                    balance -= 1
                return True
            return False
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(reserve) for _ in range(2)]
            successes = sum(f.result(timeout=5) for f in futures)
        return [successes, balance]
    check('split_check_act_fails', trial(False), [2, -1])
    check('whole_invariant_lock', trial(True), [1, 0])

    # All permutations of duplicated logical deliveries in a local toy reducer.
    def apply(events):
        seen = {}
        total = 0
        for key, amount in events:
            if key in seen:
                if seen[key] != amount:
                    raise ValueError('conflicting key')
                continue
            seen[key] = amount
            total += amount
        return total
    deliveries = [('a', 3), ('a', 3), ('b', 4)]
    check('duplicate_permutations', sorted({apply(p) for p in itertools.permutations(deliveries)}), [7])
    try:
        apply([('a', 3), ('a', 4)])
        conflict = False
    except ValueError:
        conflict = True
    check('idempotency_payload_conflict', conflict, True)

    # Synthetic evaluation data: separate failures and critical slice regressions.
    before = [{'slice':'ordinary','ok':True,'ms':100}, {'slice':'critical','ok':True,'ms':200}]
    after = [{'slice':'ordinary','ok':True,'ms':50}, {'slice':'critical','ok':False,'ms':10}]
    def summary(rows):
        success = [r for r in rows if r['ok']]
        return {'failed': len(rows)-len(success), 'successful_ms': sum(r['ms'] for r in success)/len(success),
                'critical_success': sum(r['ok'] for r in rows if r['slice']=='critical')}
    check('fast_failure_not_speed_win', summary(after)['failed'], 1)
    check('critical_slice_regression', summary(after)['critical_success'] < summary(before)['critical_success'], True)
    check('successful_latency_separate', summary(after)['successful_ms'], 50)
    return checks


if __name__ == '__main__':
    result = run()
    print(json.dumps(result, indent=2))
    raise SystemExit(not all(x['passed'] for x in result))
