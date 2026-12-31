from decimal import Decimal as D, getcontext
import unittest

getcontext().prec = 40


def installment(principal, rate, months):
    if principal < 0 or rate < 0 or months <= 0:
        raise ValueError('fixture input outside supported range')
    if rate == 0:
        return principal / months
    return principal * rate / (1 - (1 + rate) ** (-months))


class JudgmentExamples(unittest.TestCase):
    def test_cash_runway(self):
        self.assertEqual(D(6000000) / D(2000000), D(3))
        self.assertEqual(D(1200000) / D(12), D(100000))
        self.assertEqual(D(3000000) - D(2000000) - D(100000), D(900000))

    def test_installment_balance(self):
        principal, rate, months = D(10000000), D('0.005'), 12
        payment = installment(principal, rate, months)
        balance = principal
        for _ in range(months):
            balance = balance * (1 + rate) - payment
        self.assertLess(abs(balance), D('0.000001'))
        self.assertEqual(installment(D(120000), D(0), 12), D(10000))
        with self.assertRaises(ValueError):
            installment(principal, rate, 0)

    def test_term_tradeoff(self):
        p, r = D(10000000), D('0.005')
        short, long = installment(p, r, 12), installment(p, r, 24)
        self.assertLess(long, short)
        self.assertGreater(long * 24, short * 12)

    def test_tax_and_withholding(self):
        assessed, credit, prepaid = 1000000, 200000, 700000
        self.assertEqual(assessed - credit - prepaid, 100000)
        self.assertEqual(100000 - 30000, 70000)  # hypothetical VAT arithmetic

    def test_tenancy_stress(self):
        realized, senior_and_cost, deposit = 240000000, 100000000, 150000000
        residual = max(0, realized - senior_and_cost)
        self.assertEqual(residual, 140000000)
        self.assertEqual(max(0, deposit - residual), 10000000)
        self.assertNotEqual(max(0, deposit - max(0, 300000000 - senior_and_cost)), 10000000)

    def test_quote_comparability(self):
        a, b = 700000 + 200000, 850000
        self.assertGreater(a, b)
        self.assertEqual(a - b, 50000)
        self.assertEqual((70000 - 50000) * 12, 240000)

    def test_eligibility_unknown(self):
        def screen(conditions):
            if False in conditions:
                return 'condition_not_met'
            if None in conditions:
                return 'check_required'
            return 'candidate_not_awarded'
        self.assertEqual(screen([True, True, None]), 'check_required')
        self.assertEqual(screen([True, True, True]), 'candidate_not_awarded')
        self.assertEqual(screen([True, False, None]), 'condition_not_met')

    def test_fraud_status_distinction(self):
        def recovered(state):
            return state == 'actual_refund_confirmed'
        for state in ('report', 'freeze_requested', 'freeze_confirmed', 'claim_submitted'):
            self.assertFalse(recovered(state))
        self.assertTrue(recovered('actual_refund_confirmed'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
