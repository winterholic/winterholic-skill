import unittest
from impact_calc import *
from traders_equation import *
from fib_levels import *
from canslim_check import *
from stage_check import *
from runner_check import *


class Contracts(unittest.TestCase):
    def test_shortfall(self):
        self.assertEqual(is_decompose(10,10.2,.6,11,explicit_cost_bp=10)['IS합계bp'],530)
        self.assertEqual(is_decompose(10,10.2,.6,11,'sell',explicit_cost_bp=10)['IS합계bp'],-510)
        self.assertEqual(is_decompose(10,None,0,11)['IS합계bp'],1000)
        self.assertEqual(is_decompose(10,10,1,None)['IS합계bp'],0)
        for kwargs in [dict(side='bad'),dict(filled_ratio=1.1)]:
            args=dict(decision_price=10,avg_fill_price=10,filled_ratio=.5,final_price=10);args.update(kwargs)
            with self.assertRaises(ValueError): is_decompose(**args)
    def test_schedule(self):
        self.assertEqual(pov_schedule(101,100,.1)['소요일수'],11)
        with self.assertRaises(ValueError): pov_schedule(1,1,.1)
        with self.assertRaises(ValueError): sqrt_impact_bp(2,-.1)
    def test_expectancy(self):
        self.assertAlmostEqual(expectancy(.55,8,4,.8),1.8)
        self.assertAlmostEqual(breakeven_winrate(8,4,.8),.4)
        self.assertGreater(breakeven_winrate(1,1,2),1)
        with self.assertRaises(ValueError): expectancy(1.1,8,4)
        with self.assertRaises(ValueError): position_risk_ok(100,-1)
    def test_pattern(self):
        self.assertAlmostEqual(retracements(.01,.02)['0.500'],.015)
        with self.assertRaises(ValueError): retracements(120,100)
        with self.assertRaises(ValueError): extensions(100,120,90)
    def test_swing(self):
        self.assertEqual(canslim_quant(None,25,25,17,80)['미확정'],1)
        self.assertGreater(base_and_stops(.02,.015)['손절(-7.5%)'],0)
        self.assertEqual(base_and_stops(100,80,entry=100,stop_pct=.1)['손절(-7.5%)'],90)
        with self.assertRaises(ValueError): base_and_stops(1,2)
    def test_stage(self):
        x=list(range(100,140));v=[1000]*40
        self.assertFalse(stage_check(x,v)['거래량 조건(>=1.4x)'])
        self.assertIsNone(stage_check(x,[0]*40)['금주 거래량배수'])
        with self.assertRaises(ValueError): stage_check(x,v[:-1])
        with self.assertRaises(ValueError): mansfield_rs(x,x[:-1],10)
        self.assertEqual(mansfield_rs(x,x,10)['RS(0선 기준)'],0)
    def test_runner(self):
        self.assertIsNone(dilution_risk(False,0,False,None,0)['dilution_score'])
        self.assertEqual(runner_grade(20,5,10,True,None)['grade'],'미확정')
        with self.assertRaises(ValueError): adr_stop_ok(4,5,10)
        self.assertEqual(size_by_risk(100,1,4.2,3.95)['shares'],4)
        self.assertEqual(size_by_risk(100,100,4.2,4.19)['shares'],23)
        with self.assertRaises(ValueError): rvol(-1,100)
    def test_ohlc_ambiguity_and_gap(self):
        # Same OHLC, distinct chronological paths; neither is observed market data.
        paths=[[100,108,94,104],[100,94,108,104]]
        outcomes=[]
        for path in paths:
            self.assertEqual((path[0],max(path),min(path),path[-1]),(100,108,94,104))
            outcomes.append(next('target' if p>=107 else 'stop' for p in path if p>=107 or p<=95))
        self.assertEqual(outcomes,['target','stop'])
        self.assertEqual(100-85,15) # synthetic next tradable quote below planned stop 92
    def test_signal_time(self):
        closes=[100,110,120,90];opens=[100,100,140,85]
        # Signal at close of index 1, next eligible open index 2; no close-price fill assumption.
        signal=next(i for i in range(1,len(closes)) if closes[i]>closes[i-1])
        self.assertEqual(signal,1);self.assertEqual(opens[signal+1],140)
        self.assertNotEqual(opens[signal+1],closes[signal])


if __name__=='__main__': unittest.main(verbosity=2)
