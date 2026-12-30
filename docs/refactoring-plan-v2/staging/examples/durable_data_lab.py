"""Disposable SQLite correctness/measurement lab; no remote systems.
Run: python durable_data_lab.py. Child process only opens the lab database.
"""
import json
import os
import sqlite3
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def connect(path):
    db = sqlite3.connect(path, timeout=5, isolation_level=None)
    db.execute('PRAGMA foreign_keys=ON')
    return db


def record(db, key, amount, crash=None):
    db.execute('BEGIN IMMEDIATE')
    try:
        prior = db.execute('SELECT amount FROM receipt WHERE id=?', (key,)).fetchone()
        if prior is not None:
            db.rollback()
            return 'duplicate' if prior[0] == amount else 'conflict'
        db.execute('INSERT INTO receipt VALUES (?,?)', (key, amount))
        db.execute('INSERT INTO effect VALUES (?,?)', (key, amount))
        if crash == 'before_commit':
            os._exit(71)
        db.commit()
        if crash == 'after_commit':
            os._exit(72)
        return 'stored'
    except BaseException:
        db.rollback()
        raise


def main():
    checks = []
    def check(name, actual, expected):
        assert actual == expected, (name, actual, expected)
        checks.append({'name': name, 'actual': actual, 'expected': expected, 'status': 'PASS'})
    with tempfile.TemporaryDirectory(prefix='skill-durable-') as directory:
        path = Path(directory) / 'lab.sqlite'
        db = connect(path)
        db.executescript('''CREATE TABLE receipt(id TEXT PRIMARY KEY NOT NULL, amount INTEGER NOT NULL CHECK(amount > 0));
        CREATE TABLE effect(id TEXT PRIMARY KEY NOT NULL REFERENCES receipt(id), amount INTEGER NOT NULL);
        CREATE TABLE inventory(id INTEGER PRIMARY KEY, remaining INTEGER NOT NULL CHECK(remaining >= 0));
        INSERT INTO inventory VALUES (1,1);''')
        def state():
            return list(db.execute('SELECT id,amount FROM effect ORDER BY id'))
        def child(key, mode):
            return subprocess.run([sys.executable, str(Path(__file__).resolve()), '--child', str(path), key, mode], timeout=10).returncode
        check('crash_before_commit_exit', child('before', 'before_commit'), 71)
        check('crash_before_commit_effect', state(), [])
        check('crash_before_commit_receipt', db.execute('SELECT count(*) FROM receipt').fetchone()[0], 0)
        check('retry_after_rollback', record(db, 'before', 10), 'stored')
        check('crash_after_commit_exit', child('after', 'after_commit'), 72)
        check('retry_after_commit', record(db, 'after', 10), 'duplicate')
        check('different_payload_conflict', record(db, 'after', 11), 'conflict')
        check('effects_after_replay', state(), [('after', 10), ('before', 10)])
        def simultaneous(fn):
            barrier = threading.Barrier(2)
            def worker():
                connection = connect(path)
                try:
                    barrier.wait(timeout=5)
                    return fn(connection)
                finally:
                    connection.close()
            with ThreadPoolExecutor(max_workers=2) as pool:
                futures = [pool.submit(worker) for _ in range(2)]
                return sorted(f.result(timeout=10) for f in futures)
        check('concurrent_duplicate', simultaneous(lambda c: record(c, 'parallel', 20)), ['duplicate','stored'])
        check('concurrent_single_effect', db.execute("SELECT sum(amount) FROM effect WHERE id='parallel'").fetchone()[0], 20)
        check('conditional_update_one_winner', simultaneous(lambda c: c.execute('UPDATE inventory SET remaining=remaining-1 WHERE id=1 AND remaining>0').rowcount), [0,1])
        check('inventory_invariant', db.execute('SELECT remaining FROM inventory').fetchone()[0], 0)
        check('integrity', db.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        check('receipt_effect_agreement', db.execute('SELECT count(*) FROM receipt r LEFT JOIN effect e ON e.id=r.id AND e.amount=r.amount WHERE e.id IS NULL').fetchone()[0], 0)
        db.close()

    # Same synthetic data and query result, warm in-memory read benchmark.
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE sample(id INTEGER PRIMARY KEY, group_id INTEGER, value INTEGER)')
    db.executemany('INSERT INTO sample VALUES(?,?,?)', ((i, i % 1000, i % 17) for i in range(100000)))
    db.execute('CREATE INDEX idx_group ON sample(group_id)')
    db.commit()
    q = {'scan': 'SELECT sum(value) FROM sample NOT INDEXED WHERE group_id=?',
         'index': 'SELECT sum(value) FROM sample INDEXED BY idx_group WHERE group_id=?'}
    groups = [3, 17, 42, 91, 101, 333, 501, 765, 888, 999]
    expected = [sum(i % 17 for i in range(g,100000,1000)) for g in groups]
    def query(kind):
        return [db.execute(q[kind], (g,)).fetchone()[0] for g in groups]
    for kind in q:
        check('oracle_'+kind, query(kind), expected)
    plans = {k: db.execute('EXPLAIN QUERY PLAN '+sql,(groups[0],)).fetchall() for k,sql in q.items()}
    check('plan_scan', any('SCAN sample' in r[3] for r in plans['scan']), True)
    check('plan_index', any('idx_group' in r[3] for r in plans['index']), True)
    times = {k: [] for k in q}
    for i in range(20):
        for k in (('scan','index') if i % 2 == 0 else ('index','scan')):
            start = time.perf_counter_ns()
            actual = query(k)
            times[k].append((time.perf_counter_ns()-start)/1e6)
            assert actual == expected
    db.close()
    report = {'python': sys.version.split()[0], 'sqlite': sqlite3.sqlite_version, 'checks': checks,
              'benchmark': {'rows': 100000, 'queries_per_batch': len(groups), 'samples_per_variant': 20,
                            'conditions': 'warm in-memory, forced scan/index, alternating order, one process',
                            'plans': plans, 'raw_ms': times,
                            'median_ms': {k: statistics.median(v) for k,v in times.items()},
                            'limits': 'No write cost, disk, production load or cross-engine conclusion.'}}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    if len(sys.argv) == 5 and sys.argv[1] == '--child':
        with connect(Path(sys.argv[2])) as db:
            record(db, sys.argv[3], 10, crash=sys.argv[4])
        raise SystemExit('child did not reach requested interruption')
    main()
