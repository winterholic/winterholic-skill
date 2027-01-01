import unittest
from ml_validation import triple_barrier,deflated_sharpe
from pair_stats import hedge_beta,spread_series,zscore,half_life,hurst
from scorecard_calc import brier,calibration_table,hit_rate_by
from kelly_var import kelly_invest,kelly_bet,var_cvar,vol_target_mult


class Contracts(unittest.TestCase):
    def test_labels(self):
        self.assertIsNone(triple_barrier([100,101],0,.05,.05,3)['label'])
        self.assertEqual(triple_barrier([100,110],0,.05,.05,3)['label'],1)
        self.assertEqual(triple_barrier([100,101],0,.05,.05,1)['label'],0)
        with self.assertRaises(ValueError): triple_barrier([100],-1,.05,.05,1)
    def test_sharpe(self):
        self.assertEqual(deflated_sharpe(0,1,100),.5)
        with self.assertRaises(ValueError): deflated_sharpe(.1,20,100)
        self.assertLess(deflated_sharpe(.1,20,100,var_across_trials=.01),deflated_sharpe(.1,1,100))
    def test_pair(self):
        self.assertIsNone(hedge_beta([1,2],[1,1]))
        with self.assertRaises(ValueError): spread_series([1,2],[1],1)
        self.assertIsNone(zscore([1,1,1]));self.assertIsNone(hurst([1,2,3]))
        self.assertAlmostEqual(half_life([8,4,2,1,.5]),1)
        self.assertIsNone(half_life([1,-1,1,-1,1]))
    def test_forecasts(self):
        rows=[{'confidence':.8,'outcome':1,'skill':'x'},{'confidence':.6,'outcome':0,'skill':'x'}]
        self.assertAlmostEqual(brier(rows),.2)
        more=rows+[{'confidence':0,'outcome':0,'skill':'x'},{'confidence':1,'outcome':1,'skill':'x'}]
        self.assertEqual(sum(r['n'] for r in calibration_table(more)),4)
        self.assertFalse(hit_rate_by(rows)['x']['판정가능'])
        with self.assertRaises(ValueError): calibration_table(rows,((.5,1),))
        with self.assertRaises(ValueError): brier([{'confidence':.5,'outcome':None}])
    def test_risk(self):
        x=var_cvar(100,.0,.2);self.assertGreater(x['CVaR'],x['VaR'])
        self.assertAlmostEqual(var_cvar(100,.1,0)['VaR'],-10)
        with self.assertRaises(ValueError): kelly_invest(.1,.02,0)
        with self.assertRaises(ValueError): kelly_bet(1.1,2)
        with self.assertRaises(ValueError): vol_target_mult(.1,0)
    def test_historical_vintage(self):
        # BEA archived release values, 2025Q1 real GDP annualized quarterly growth.
        rows=[('2025-05-29',-.2),('2025-06-26',-.5),('2025-09-25',-.6)]
        def asof(d): return next((v for t,v in reversed(rows) if t<=d),None)
        self.assertEqual(asof('2025-06-01'),-.2)
        self.assertEqual(asof('2025-07-01'),-.5)
        self.assertEqual(asof('2025-10-01'),-.6)
        self.assertIsNone(asof('2025-05-01')) # fixture omits advance release
    def test_overlap(self):
        train=[(1,3),(1,5),(6,9)];test=(4,8)
        self.assertEqual([x for x in train if x[1]<test[0] or x[0]>test[1]],[(1,3)])


if __name__=='__main__': unittest.main(verbosity=2)
