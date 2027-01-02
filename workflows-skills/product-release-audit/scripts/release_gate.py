"""Read-only RC decision helper: evaluates declared evidence, never deploys."""
import json
import sys
from datetime import datetime


def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('timezone required')
    return dt


def decide(revision, as_of, gates, issues):
    if not isinstance(revision, str) or not revision.strip():
        raise ValueError('revision required')
    now = timestamp(as_of)
    if not gates or not any(g['required'] is True for g in gates):
        raise ValueError('explicit required gates needed')
    ids = [g['id'] for g in gates] + [i['id'] for i in issues]
    if not all(isinstance(i, str) and i.strip() for i in ids) or len(ids) != len(set(ids)):
        raise ValueError('empty or duplicate evidence ID')
    failed, missing, conditions = [], [], []
    applicable = 0
    for g in gates:
        state = g['status']
        if type(g['required']) is not bool or state not in {'PASS', 'FAIL', 'NOT_RUN', 'NOT_APPLICABLE'}:
            raise ValueError('invalid gate')
        current = g.get('revision') == revision and bool(g.get('evidence'))
        if not g['required']:
            # A nonrequired failed check still needs explicit risk disposition.
            if state == 'FAIL' and g.get('issue_id') not in {i['id'] for i in issues}:
                missing.append(g['id'])
            continue
        if state != 'NOT_APPLICABLE':
            applicable += 1
        if state == 'FAIL' and current:
            failed.append(g['id'])
        elif state == 'NOT_APPLICABLE':
            if not current or not g.get('na_reason'):
                missing.append(g['id'])
        elif state != 'PASS' or not current:
            missing.append(g['id'])
    if applicable == 0:
        missing.append('NO_APPLICABLE_REQUIRED_GATE')
    for i in issues:
        if type(i['blocking']) is not bool:
            raise ValueError('invalid blocking flag')
        current = i.get('revision') == revision and bool(i.get('evidence'))
        if not current:
            missing.append(i['id'])
        elif i['blocking']:
            failed.append(i['id'])
        elif all(i.get(k) for k in ('scope', 'mitigation', 'owner', 'expires', 'monitor', 'rollback')) and timestamp(i['expires']) > now:
            conditions.append(i['id'])
        else:
            missing.append(i['id'])
    verdict = ('NO_GO' if failed else 'INSUFFICIENT_EVIDENCE' if missing
               else 'CONDITIONAL_GO' if conditions else 'GO')
    return {'revision': revision, 'as_of': as_of, 'recommendation': verdict,
            'failed': failed, 'missing': missing, 'conditions': conditions,
            'deployment_authorized': False}


if __name__ == '__main__':
    data = json.load(sys.stdin)
    print(json.dumps(decide(data['revision'], data['as_of'], data['gates'], data['issues']), ensure_ascii=False))
