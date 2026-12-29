"""Synthetic benchmark aggregation with explicit failures and comparable groups."""
import math
import statistics


def summarize(rows):
    if not rows:
        raise ValueError('empty group')
    keys = ('workload', 'device', 'model', 'runtime', 'backend', 'mode')
    identity = tuple(rows[0][k] for k in keys)
    if any(tuple(row[k] for k in keys) != identity for row in rows):
        raise ValueError('mixed group')
    values = []
    for row in rows:
        if row['status'] not in ('ok', 'error'):
            raise ValueError('unknown status')
        if row['status'] == 'ok':
            t = row['latency_ms']
            if isinstance(t, bool) or not isinstance(t, (int, float)) or not math.isfinite(t) or t < 0:
                raise ValueError('invalid latency')
            values.append(t)
    values.sort()
    n = len(values)
    return {'n': len(rows), 'success': n, 'errors': len(rows)-n,
            'p50_ms': statistics.median(values) if n else None,
            'p95_ms': values[math.ceil(0.95*n)-1] if n else None}


def main():
    base = dict(workload='synthetic', device='fixture', model='none', runtime='none', backend='none', mode='warm')
    rows = [dict(base, status='ok', latency_ms=x) for x in (10, 20, 30, 40, 100)]
    rows.append(dict(base, status='error'))
    assert summarize(rows) == {'n': 6, 'success': 5, 'errors': 1, 'p50_ms': 30, 'p95_ms': 100}
    assert summarize([rows[-1]])['p95_ms'] is None
    for bad in (dict(rows[0], mode='cold'), dict(rows[0], latency_ms=float('nan')), dict(rows[0], status='unknown')):
        try:
            summarize([rows[0], bad])
        except ValueError:
            pass
        else:
            raise AssertionError('accepted invalid input')
    print('PASS benchmark:', summarize(rows))
    print('NOT_RUN: real inference, model quality, device memory, energy, thermal')


if __name__ == '__main__':
    main()
