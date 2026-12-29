"""Original synthetic booking model; real SQLite transactions, no broker or service deployment."""
import json
import sqlite3
import sys


def run():
    results = []

    def check(name, actual, expected):
        results.append(dict(name=name, actual=actual, expected=expected, passed=actual == expected))

    # Distinct contexts: current catalog price is not an accepted order price.
    catalog = {'ticket': 1200}
    order = {'item': 'ticket', 'unit_price': catalog['ticket'], 'quantity': 2}
    catalog['ticket'] = 1800
    check('accepted_price_snapshot', order['unit_price'] * order['quantity'], 2400)
    check('catalog_changes_independently', catalog['ticket'], 1800)

    # Contract: integer minor units, nonnegative prices, 10% rounded down.
    def old(price, member):
        if price < 0:
            raise ValueError('negative price')
        return price - price // 10 if member else price

    def policy(price, discount):
        if price < 0:
            raise ValueError('negative price')
        return price - discount(price)

    def new(price, member):
        return policy(price, (lambda p: p // 10) if member else (lambda p: 0))

    def observe(fn, price, member):
        try:
            return ['ok', fn(price, member)]
        except ValueError as e:
            return ['error', str(e)]

    cases = [(0, False), (9, True), (10, True), (99, True), (1200, False), (-1, True)]
    oracle = [['ok', 0], ['ok', 9], ['ok', 9], ['ok', 90], ['ok', 1200], ['error', 'negative price']]
    check('legacy_characterization_against_oracle', [observe(old, *c) for c in cases], oracle)
    check('refactor_parity_against_oracle', [observe(new, *c) for c in cases], oracle)
    check('new_strategy_without_old_change', policy(1200, lambda p: 75), 1125)
    check('explicit_entry_regular', new(1200, False), 1200)
    check('explicit_entry_member', new(1200, True), 1080)
    check('rounding_mutation_detected', 9 - (9 + 9) // 10 != oracle[1][1], True)

    # One policy can serve multiple adapter entrypoints without duplicating it.
    def api(body):
        return {'total': new(body['price'], body['member'])}

    def batch(row):
        return str(new(int(row[0]), row[1] == 'yes'))

    check('api_adapter', api({'price': 99, 'member': True}), {'total': 90})
    check('batch_adapter', batch(('99', 'yes')), '90')

    # Legacy seam: shadow a pure calculation, publish only once.
    effects = []
    primary, shadow = old(99, True), new(99, True)
    if primary == shadow:
        effects.append(primary)
    check('shadow_pure_compare_single_effect', effects, [90])

    # Real local SQLite transaction. Relay and transport are simulated separately.
    db = sqlite3.connect(':memory:')
    db.executescript('''CREATE TABLE booking(id TEXT PRIMARY KEY, seats INTEGER CHECK(seats > 0));
    CREATE TABLE outbox(id TEXT PRIMARY KEY, booking_id TEXT, seats INTEGER, sent INTEGER DEFAULT 0);
    CREATE TABLE inbox(id TEXT PRIMARY KEY, seats INTEGER);
    CREATE TABLE projection(used INTEGER NOT NULL);
    INSERT INTO projection VALUES(0);''')

    def reserve(key, seats, abort=False):
        with db:
            db.execute('INSERT INTO booking VALUES(?,?)', (key, seats))
            db.execute('INSERT INTO outbox(id,booking_id,seats) VALUES(?,?,?)', ('event-' + key, key, seats))
            if abort:
                raise RuntimeError('abort transaction')

    try:
        reserve('rollback', 2, True)
    except RuntimeError:
        pass
    check('rollback_business_and_outbox', [db.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ('booking','outbox')], [0,0])
    reserve('ok', 2)
    check('commit_business_and_outbox', [db.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ('booking','outbox')], [1,1])
    delivered = []

    def relay(mark):
        for event in db.execute('SELECT id,seats FROM outbox WHERE sent=0').fetchall():
            delivered.append(event)
            if mark:
                with db:
                    db.execute('UPDATE outbox SET sent=1 WHERE id=?', (event[0],))

    relay(False)  # Simulated crash after publish, before marking.
    relay(True)
    check('relay_duplicate_after_crash', len(delivered), 2)

    def consume(event, abort=False):
        key, seats = event
        with db:
            prior = db.execute('SELECT seats FROM inbox WHERE id=?', (key,)).fetchone()
            if prior is not None:
                if prior[0] != seats:
                    raise ValueError('conflicting event payload')
                return
            db.execute('INSERT INTO inbox VALUES(?,?)', event)
            db.execute('UPDATE projection SET used=used+?', (seats,))
            if abort:
                raise RuntimeError('abort consumer')

    try:
        consume(delivered[0], True)
    except RuntimeError:
        pass
    check('consumer_rollback_inbox_and_projection', [db.execute('SELECT count(*) FROM inbox').fetchone()[0], db.execute('SELECT used FROM projection').fetchone()[0]], [0,0])
    for event in delivered:
        consume(event)
    check('redelivery_one_local_effect', db.execute('SELECT used FROM projection').fetchone()[0], 2)
    try:
        consume((delivered[0][0], 3))
        conflict = False
    except ValueError:
        conflict = True
    check('same_id_different_payload_rejected', conflict, True)
    check('conflict_preserves_projection', db.execute('SELECT used FROM projection').fetchone()[0], 2)
    db.close()
    return results


if __name__ == '__main__':
    results = run()
    print(json.dumps({'python': sys.version.split()[0], 'sqlite': sqlite3.sqlite_version, 'results': results}, indent=2))
    raise SystemExit(not all(r['passed'] for r in results))
