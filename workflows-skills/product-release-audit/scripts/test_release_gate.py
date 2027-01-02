import unittest
from release_gate import decide


def gate(status='PASS', revision='rc2', evidence='run:1', **kw):
    return dict(id='journey', required=True, status=status, revision=revision, evidence=evidence, **kw)


def run(gates, issues=()):
    return decide('rc2', '2027-01-02T08:00:00Z', gates, issues)


class ReleaseGateTests(unittest.TestCase):
    def test_clean(self):
        r = run([gate()])
        self.assertEqual(r['recommendation'], 'GO')
        self.assertFalse(r['deployment_authorized'])

    def test_failed_and_missing(self):
        r = run([gate('FAIL'), dict(gate('NOT_RUN'), id='device')])
        self.assertEqual(r['recommendation'], 'NO_GO')
        self.assertEqual(r['missing'], ['device'])

    def test_stale(self):
        self.assertEqual(run([gate(revision='rc1')])['recommendation'], 'INSUFFICIENT_EVIDENCE')

    def test_invalid_na(self):
        self.assertEqual(run([gate('NOT_APPLICABLE')])['recommendation'], 'INSUFFICIENT_EVIDENCE')
        self.assertEqual(run([gate('NOT_APPLICABLE', na_reason='outside scope')])['recommendation'], 'INSUFFICIENT_EVIDENCE')
        self.assertEqual(run([gate(), dict(gate('NOT_APPLICABLE', na_reason='outside scope'), id='device')])['recommendation'], 'GO')

    def test_conditional(self):
        i = dict(id='small', blocking=False, revision='rc2', evidence='finding:1', scope='beta', mitigation='cap', owner='ops', expires='2027-01-03T08:00:00Z', monitor='alerts', rollback='disable')
        self.assertEqual(run([gate()], [i])['recommendation'], 'CONDITIONAL_GO')
        i['expires'] = '2027-01-01T08:00:00Z'
        self.assertEqual(run([gate()], [i])['recommendation'], 'INSUFFICIENT_EVIDENCE')
        i['expires'] = '2027-01-03T08:00:00Z'
        del i['rollback']
        self.assertEqual(run([gate()], [i])['recommendation'], 'INSUFFICIENT_EVIDENCE')

    def test_blocking(self):
        i = dict(id='security', blocking=True, revision='rc2', evidence='finding:1')
        self.assertEqual(run([gate()], [i])['recommendation'], 'NO_GO')
        i['revision'] = 'rc1'
        self.assertEqual(run([gate()], [i])['recommendation'], 'INSUFFICIENT_EVIDENCE')

    def test_optional_failure_needs_disposition(self):
        self.assertEqual(run([gate(), dict(gate('FAIL'), id='optional', required=False)])['recommendation'], 'INSUFFICIENT_EVIDENCE')

    def test_empty_and_duplicate(self):
        with self.assertRaises(ValueError):
            run([])
        with self.assertRaises(ValueError):
            run([gate(), gate()])


if __name__ == '__main__':
    unittest.main()
