"""Synthetic contract checks, not native-device, game-engine or product audits."""
from dataclasses import dataclass
import unittest


def simulate(frames_ms, edges):
    """Integer fixed-step demonstration; no engine/physics claims."""
    pending = ticks = position = consumed = 0
    for frame in frames_ms:
        if not 0 <= frame <= 100:
            raise ValueError('frame outside fixture contract')
        pending += frame
        while pending >= 10:
            pending -= 10
            ticks += 1
            position += 2
            consumed += int(ticks in edges)
    return ticks, position, consumed, pending


@dataclass
class Screen:
    query: str = ''
    selected_id: str = ''
    payload: str = ''

    def snapshot(self):
        return {'query': self.query, 'selected_id': self.selected_id}

    @classmethod
    def restore(cls, snapshot, repository):
        selected = snapshot['selected_id']
        return cls(snapshot['query'], selected, repository.get(selected, ''))


class SDKv1:
    def get(self, key, *, limit=10):
        return [key] * limit


class CompatibleSDK(SDKv1):
    def get(self, key, *, limit=10, include_metadata=False):
        values = super().get(key, limit=limit)
        return {'items': values} if include_metadata else values


class BreakingSDK(SDKv1):
    def get(self, key, *, limit=5):
        return super().get(key, limit=limit)


def existing_consumer(sdk):
    return sdk.get('sample'), sdk.get('explicit', limit=2)


def release_decision(gates, risks=()):
    """Decision example; required gates are predeclared, never discovered here."""
    gates, risks = list(gates), list(risks)
    if not gates:
        raise ValueError('required audit scope is empty')
    if any(g['state'] not in {'PASS', 'FAIL', 'NOT_RUN', 'NOT_APPLICABLE'} for g in gates):
        raise ValueError('unknown evidence state')
    if any(g['state'] == 'FAIL' and (g['required'] or g['blocker']) for g in gates):
        return 'NO_GO'
    if any(g['required'] and (g['state'] != 'PASS' and not (g['state'] == 'NOT_APPLICABLE' and g.get('approved_na'))) for g in gates):
        return 'INSUFFICIENT_EVIDENCE'
    if any(g['state'] in {'FAIL', 'NOT_RUN'} and not g.get('risk_documented') for g in gates):
        return 'INSUFFICIENT_EVIDENCE'
    if risks:
        fields = ('scope', 'mitigation', 'owner', 'expiry', 'rollback')
        return 'CONDITIONAL_GO' if all(all(r.get(k) for k in fields) for r in risks) else 'INSUFFICIENT_EVIDENCE'
    if any(g['state'] in {'FAIL', 'NOT_RUN'} for g in gates):
        return 'INSUFFICIENT_EVIDENCE'
    return 'GO'


class Contracts(unittest.TestCase):
    def test_fixed_step(self):
        expected = (100, 200, 2, 0)
        for frames in ([10]*100, [20]*50, [17, 3]*50, [100]*10):
            self.assertEqual(simulate(frames, {3, 97}), expected)
        self.assertEqual(simulate([7, 7], {1}), (1, 2, 1, 4))
        with self.assertRaises(ValueError):
            simulate([101], set())

    def test_restore(self):
        original = Screen('winter', '42', 'stale payload')
        snap = original.snapshot()
        self.assertNotIn('payload', snap)
        self.assertEqual(Screen.restore(snap, {'42': 'fresh'}), Screen('winter', '42', 'fresh'))
        self.assertEqual(Screen.restore(snap, {}), Screen('winter', '42', ''))

    def test_consumer(self):
        baseline = existing_consumer(SDKv1())
        self.assertEqual(existing_consumer(CompatibleSDK()), baseline)
        self.assertNotEqual(existing_consumer(BreakingSDK()), baseline)
        self.assertEqual(CompatibleSDK().get('new', limit=1, include_metadata=True), {'items': ['new']})

    def test_release(self):
        good = dict(required=True, blocker=False, state='PASS')
        fail = dict(required=True, blocker=True, state='FAIL')
        missing = dict(required=True, blocker=False, state='NOT_RUN')
        na = dict(required=True, blocker=False, state='NOT_APPLICABLE')
        risk = dict(scope='limited', mitigation='monitor', owner='owner', expiry='review date', rollback='stop rollout')
        self.assertEqual(release_decision([good]), 'GO')
        self.assertEqual(release_decision([good, fail, missing]), 'NO_GO')
        self.assertEqual(release_decision([good, missing]), 'INSUFFICIENT_EVIDENCE')
        self.assertEqual(release_decision([good, na]), 'INSUFFICIENT_EVIDENCE')
        self.assertEqual(release_decision([good, dict(na, approved_na=True)]), 'GO')
        self.assertEqual(release_decision([good], [risk]), 'CONDITIONAL_GO')
        self.assertEqual(release_decision([good], [dict(risk, owner='')]), 'INSUFFICIENT_EVIDENCE')
        self.assertEqual(release_decision([good, dict(required=False, blocker=False, state='FAIL')]), 'INSUFFICIENT_EVIDENCE')
        with self.assertRaises(ValueError):
            release_decision([])


if __name__ == '__main__':
    unittest.main(verbosity=2)
