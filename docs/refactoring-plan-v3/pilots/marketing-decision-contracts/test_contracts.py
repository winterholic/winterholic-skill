import unittest
from funnel import funnel,kfactor
from ad_metrics import roas,cac,unit,incremental_profit
from motion_check import recommend_motion,unit_economics,AXES
from attribution import MODELS
from copy_lint import analyze


class Contracts(unittest.TestCase):
    def test_funnel(self):
        self.assertEqual(funnel([100,40,0,0]),([.4,0,None],(0,1)))
        self.assertEqual(funnel([100,100]),([1],(None,None)))
        for c in ([0,1],[100,-1],[100,1.5],[100,float('nan')]):
            with self.assertRaises(ValueError): funnel(c)
        self.assertAlmostEqual(kfactor(2,.6),1.2)
        with self.assertRaises(ValueError): kfactor(2,1.1)
    def test_ad(self):
        self.assertEqual(roas(400,100),4)
        self.assertEqual(incremental_profit(150,.6,100),-10)
        self.assertEqual(incremental_profit(60,.6,50),-14)
        self.assertIsNone(cac(100,0));self.assertEqual(unit(100,0,0),(None,None))
        with self.assertRaises(ValueError): cac(-10,5)
    def test_motion(self):
        self.assertEqual(recommend_motion({})[0],'미확정')
        self.assertEqual(recommend_motion(dict.fromkeys(AXES,'plg'))[0],'PLG 후보')
        self.assertIsNone(unit_economics(dict(arpu_month=30,expected_months=24,cac=900)))
        self.assertEqual(unit_economics(dict(arpu_month=30,expected_months=24,cac=900,contribution_rate=.6)),(432,900,.48,False))
    def test_attribution(self):
        for _,fn in MODELS:
            for path in (['a'],['a','a'],['a','b','a']): self.assertAlmostEqual(sum(fn(path).values()),1)
            with self.assertRaises(ValueError): fn([])
        self.assertEqual(MODELS[-1][1](['a','b','a'])['a'],.8)
    def test_copy(self):
        self.assertEqual(analyze('Country, generous, target, discovery.')['cta'],[])
        self.assertEqual(analyze('Try. Your choice; our promise.')['cta'],['try'])
        self.assertEqual(analyze('Try. Your choice; our promise.')['you'],1)
        self.assertEqual(analyze('500% guaranteed')['digits'],3)
    def test_lift(self):
        test,control=100/1000,40/500
        self.assertAlmostEqual((test-control)*1000,20)
        self.assertAlmostEqual(200/((test-control)*1000),10)
        self.assertNotEqual(100-40,20)


if __name__=='__main__': unittest.main(verbosity=2)
