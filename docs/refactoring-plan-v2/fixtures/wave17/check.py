import math
import unittest
from datetime import date
from decimal import Decimal as D


class StockContracts(unittest.TestCase):
    def test_asset_recovery(self):
        self.assertEqual(50 + 40 + 30 - 70, 50)
        recovered = D(50) + D(40)*D('.7') + D(30)*D('.4') - 70 - 8
        self.assertEqual(recovered, D(12))
        self.assertLess(recovered, 25)

    def test_incremental_return_and_peg(self):
        self.assertEqual(D(20)/100, D('.2'))
        self.assertEqual(D(5)/50, D('.1'))
        self.assertEqual(D(18)/12, D('1.5'))
        self.assertEqual(D(18)/30, D('.6'))

    def test_terminal_value(self):
        def tv(cash, discount, growth):
            if discount <= growth:
                raise ValueError('invalid perpetuity assumption')
            return cash / (discount-growth)
        self.assertEqual(tv(D(10), D('.10'), D('.02')), D(125))
        self.assertAlmostEqual(float(tv(D(10), D('.10'), D('.04'))), 166.6666667, places=5)
        with self.assertRaises(ValueError):
            tv(D(10), D('.1'), D('.1'))

    def test_event_scenario_and_dividend(self):
        self.assertEqual(D('.75')*110+D('.25')*70, D(100))
        self.assertEqual(D('.5')*110+D('.5')*70, D(90))
        self.assertEqual((D(90)+5)/100-1, D('-.05'))

    def test_gap_and_bar_ambiguity(self):
        self.assertGreater(100-85, 100-92)
        def outcomes(low, high, stop, target):
            return {'stop', 'target'} if low<=stop and high>=target else set()
        self.assertEqual(outcomes(94,108,95,107), {'stop','target'})
        self.assertEqual((D(1)+D('.2'))/3,D('.4'))

    def test_vintage_and_label_overlap(self):
        rows = [(date(2026,2,15),D(1)),(date(2026,3,20),D('-.5'))]
        eligible = [r for r in rows if r[0]<=date(2026,3,1)]
        self.assertEqual(max(eligible)[1],D(1))
        self.assertNotEqual(max(rows)[1],max(eligible)[1])
        overlap=lambda a,b: max(a[0],b[0])<=min(a[1],b[1])
        self.assertTrue(overlap((1,5),(4,8)))
        self.assertFalse(overlap((1,3),(4,8)))

    def test_shortfall(self):
        self.assertEqual(60*(D('10.2')-10)+40*(11-10)+1,D(53))

    def test_half_life(self):
        def half(phi):
            if not 0<phi<1:
                raise ValueError('outside monotonic AR(1) model')
            return math.log(.5)/math.log(phi)
        self.assertEqual(half(.5),1)
        for phi in (-.5,0,1,1.1):
            with self.assertRaises(ValueError):
                half(phi)

    def test_concentration_and_correlation(self):
        self.assertEqual(1/sum(w*w for w in (.5,.5)),2)
        def vol(rho):
            return math.sqrt(.5**2*.2**2*2+2*.5*.5*.2*.2*rho)
        self.assertAlmostEqual(vol(0),math.sqrt(.02))
        self.assertAlmostEqual(vol(1),.2)

    def test_tail_and_cost(self):
        self.assertEqual(max(90-70,0)-3,17)
        self.assertEqual(max(90-100,0)-3,-3)
        self.assertEqual(D('1.5')*D('.5'),D('.75'))
        self.assertEqual(D('.02')-D('.014')-D('.003'),D('.003'))

    def test_brier_and_unresolved(self):
        forecasts=[(D('.8'),1),(D('.6'),0),(D('.4'),None)]
        observed=[(p,y) for p,y in forecasts if y is not None]
        self.assertEqual(sum((p-y)**2 for p,y in observed)/len(observed),D('.2'))
        self.assertEqual(len(forecasts)-len(observed),1)
        self.assertEqual(sum((D('.5')-y)**2 for _,y in observed)/len(observed),D('.25'))


if __name__=='__main__':
    unittest.main(verbosity=2)
