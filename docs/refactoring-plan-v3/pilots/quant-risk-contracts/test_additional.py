import unittest
from factor_alpha import ols_alpha,ic_weights
from overheat_score import overheat_score
from quadrant_check import quadrant
from rs_rank import rs_rank
from hedge_budget import hedge_compare,recovery_needed


class Contracts(unittest.TestCase):
    def test_factor(self):
        result=ols_alpha([1,3,5,7,9],[[0,1,2,3,4]])
        self.assertAlmostEqual(result['alpha']['coef'],1)
        self.assertAlmostEqual(result['f1']['coef'],2)
        self.assertIsNone(result['f1']['t'])
        with self.assertRaises(ValueError): ols_alpha([1,2,3,4],[[1,1,1,1]])
        self.assertIsNone(ic_weights({'a':0}))
        self.assertAlmostEqual(ic_weights({'a':.1,'b':-.2})['b'],-2/3)
    def test_sentiment(self):
        self.assertIsNone(overheat_score({})['점수'])
        self.assertEqual(overheat_score({'거래대금':90})['가중치 커버리지'],.2)
        self.assertEqual(overheat_score({'거래대금':90})['진자 위치'],'미확정 — 자료 부족')
        with self.assertRaises(ValueError): overheat_score({'거래대금':101})
    def test_macro(self):
        self.assertEqual(quadrant(None,1,2,.5)['사분면'],'미확정')
        self.assertEqual(quadrant(53,1,2,0)['수혜 자산'],[])
        with self.assertRaises(ValueError): quadrant(101,1,2,.5)
    def test_sector(self):
        b=[100]*60
        self.assertEqual(rs_rank({'same':b},b)[0]['국면'],'경계')
        with self.assertRaises(ValueError): rs_rank({'bad':b[:-1]},b)
        with self.assertRaises(ValueError): rs_rank({'bad':b[:5]},b[:5])
    def test_tail(self):
        self.assertEqual(recovery_needed(.5),1)
        self.assertIsNone(recovery_needed(1))
        with self.assertRaises(ValueError): hedge_compare(.08,.1,.02,.2)
        self.assertIn('가정상',hedge_compare(.08,.25,.007,.07)['판정'])


if __name__=='__main__': unittest.main(verbosity=2)
