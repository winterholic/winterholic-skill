import unittest
import math
from copy import deepcopy
from peg_calc import peg,pegy,eps_cagr_smoothed
from implied_growth import implied_growth,_dcf_value
from quality_calc import roic,owner_earnings,spread,intrinsic_perpetuity
from yield_band import yield_band_position,dividend_safety
from magic_formula import earnings_yield,roc,magic_rank,arb_annualized,arb_expected


class Contracts(unittest.TestCase):
    def test_peg(self):
        self.assertAlmostEqual(peg(18,12),1.5)
        for p,g in [(-18,12),(0,12),(18,0),(18,float('nan'))]: self.assertIsNone(peg(p,g))
        self.assertIsNone(pegy(18,-1,4))
        self.assertIsNone(eps_cagr_smoothed([1,-1,3]))
    def test_real_eps(self):
        self.assertAlmostEqual(eps_cagr_smoothed([9.68,11.80,13.64]),18.705135,places=4)
    def test_reverse(self):
        value=_dcf_value(100,.12,10,15,.1)
        self.assertAlmostEqual(implied_growth(value,100),.12,places=4)
        self.assertIsNone(implied_growth(1e20,100))
        self.assertIsNone(implied_growth(1,100))
        self.assertIsNone(implied_growth(100,100,years=0))
    def test_quality(self):
        self.assertIsNone(roic(20,0)); self.assertIsNone(roic(20,-1))
        self.assertAlmostEqual(roic(20,100),.2)
        self.assertAlmostEqual(roic(5,50),.1)
        self.assertIsNone(spread(None,.08)); self.assertIsNone(intrinsic_perpetuity(10,.1,.1))
        self.assertIsNone(intrinsic_perpetuity(-10,.02,.1))
        self.assertEqual(owner_earnings(500,120,90,30),500)
    def test_yield(self):
        for h,l in [([],[]),([4],[5]),([5,6],[3])]:
            with self.assertRaises(ValueError): yield_band_position(h,l,4)
        self.assertEqual(yield_band_position([4],[4],4)['판정'],'밴드 중첩/구분 불가')
        self.assertEqual(yield_band_position([6],[3],6)['판정'],'역사적 고수익률 후보')
        self.assertIn('무배당',dividend_safety(0,100,50,0,10,0)['경고'][0])
    def test_real_cash_flows(self):
        fcf=136162-64551
        self.assertEqual(fcf,71611)
        self.assertAlmostEqual(fcf/24082,2.973632,places=4)
        self.assertAlmostEqual(24082/101832,.23648755,places=5)
        self.assertEqual(dividend_safety(24082,101832,fcf,0,128528,0)['FCF커버리지x'],2.97)
        self.assertEqual(191131-275524,-84393)
    def test_event(self):
        self.assertAlmostEqual(arb_expected(4,.9,15),2.1)
        self.assertIsNone(arb_expected(4,1.1,15)); self.assertIsNone(arb_annualized(4,0))
        self.assertAlmostEqual(arb_annualized(4,90),4*365/90)
    def test_rank(self):
        self.assertIsNone(earnings_yield(20,-1)); self.assertIsNone(roc(10,-10,10))
        rows=[dict(name='b',ebit=10,ev=50,nwc=10,nfa=10),dict(name='a',ebit=10,ev=50,nwc=10,nfa=10),dict(name='c',ebit=10,ev=-1,nwc=10,nfa=10)]
        before=deepcopy(rows); out=magic_rank(rows)
        self.assertEqual(rows,before);self.assertEqual([r['종합순위점수'] for r in out],[2,2,None])
        with self.assertRaises(ValueError): magic_rank(rows+[rows[0]])
        rows.append(dict(name='d',ebit=5,ev=50,nwc=10,nfa=10))
        self.assertEqual([r['종합순위점수'] for r in magic_rank(rows)],[2,2,6,None])


if __name__=='__main__': unittest.main(verbosity=2)
