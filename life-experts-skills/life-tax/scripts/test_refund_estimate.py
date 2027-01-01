import unittest
from refund_estimate import income_tax, marginal_rate, savings, reconcile


class TaxContracts(unittest.TestCase):
    def test_official_boundaries(self):
        for base,tax in [(0,0),(14_000_000,840_000),(50_000_000,6_240_000),(88_000_000,15_360_000),(150_000_000,37_060_000),(300_000_000,94_060_000),(500_000_000,174_060_000),(1_000_000_000,384_060_000)]:
            self.assertAlmostEqual(income_tax(base),tax)
    def test_crossing_bracket(self):
        result=savings(15_000_000,2_000_000,.15)
        self.assertEqual(result['deduction_saving'],210_000)
        self.assertEqual(result['credit_saving'],300_000)
        self.assertEqual(marginal_rate(15_000_000),.15)
    def test_nonrefundable(self):
        result=savings(1_000_000,1_000_000,.15)
        self.assertEqual(result['nominal_credit'],150_000)
        self.assertEqual(result['credit_saving'],60_000)
    def test_year_guard(self):
        for year in (2022,2026,2027,True):
            with self.assertRaises(ValueError): income_tax(15_000_000,year=year)
    def test_invalid(self):
        for amount in (-1,float('nan'),float('inf')):
            with self.assertRaises(ValueError): income_tax(amount)
        with self.assertRaises(ValueError): savings(100,10,1.1)
    def test_reconcile(self):
        self.assertEqual(reconcile(1_000_000,200_000,700_000),100_000)
        self.assertEqual(reconcile(1_000_000,200_000,900_000),-100_000)
        self.assertEqual(reconcile(100,200,50),-50)


if __name__=='__main__': unittest.main(verbosity=2)
