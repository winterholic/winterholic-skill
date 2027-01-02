import unittest
import numpy as np
from sklearn.metrics import brier_score_loss
from statsmodels.tsa.stattools import coint
from scorecard_calc import brier,event_rate_by,hit_rate_by,classification_accuracy,calibration_table
from cointegration_diagnostic import diagnose,apply
from capital_cost import cost_of_equity,wacc


class Contracts(unittest.TestCase):
    def test_event_frequency_not_accuracy(self):
        rows=[dict(skill='x',confidence=.1,outcome=0),dict(skill='x',confidence=.9,outcome=1),dict(skill='x',confidence=.2,outcome=0)]
        self.assertAlmostEqual(event_rate_by(rows)['x']['사건발생률'],1/3)
        self.assertEqual(hit_rate_by(rows),event_rate_by(rows))
        self.assertEqual(classification_accuracy(rows,threshold=.5),1)
        self.assertNotIn('적중률',hit_rate_by(rows)['x'])
        self.assertAlmostEqual(brier(rows),brier_score_loss([0,1,0],[.1,.9,.2]))

    def test_calibration_endpoints(self):
        rows=[dict(confidence=0,outcome=0),dict(confidence=1,outcome=1)]
        table=calibration_table(rows)
        self.assertEqual(sum(r['n'] for r in table),2)
        self.assertEqual(table[-1]['실제사건발생률'],1)
        self.assertEqual(brier(rows),0)
        with self.assertRaises(ValueError): classification_accuracy(rows,threshold=0)
        with self.assertRaises(ValueError): brier([dict(confidence=.2,outcome=None)])

    def test_engle_granger(self):
        rng=np.random.default_rng(42)
        x=np.cumsum(rng.normal(size=500))+100
        y=15+1.8*x+rng.normal(size=500)
        train=diagnose(y[:400],x[:400],maxlag=2,autolag=None)
        self.assertAlmostEqual(train['pvalue'],coint(y[:400],x[:400],trend='c',maxlag=2,autolag=None)[1])
        self.assertLess(train['pvalue'],.01)
        self.assertFalse(train['i1_verified'])
        val=apply(y[400:],x[400:],intercept=train['intercept'],beta=train['beta'])
        self.assertEqual(len(val),100)
        self.assertLess(abs(np.mean(val)),.5)

    def test_independent_walks(self):
        rng=np.random.default_rng(2027)
        x=np.cumsum(rng.normal(size=500))
        y=np.cumsum(rng.normal(size=500))
        r=diagnose(y,x,maxlag=2,autolag=None)
        self.assertGreater(r['pvalue'],.05)

    def test_degenerate_pairs(self):
        x=np.arange(50,dtype=float)
        for y in (x*2+5,np.ones(50),x[:-1]):
            with self.assertRaises(ValueError): diagnose(y,x)

    def test_wacc_not_capm(self):
        ke=cost_of_equity(.03,1.2,.05)
        self.assertAlmostEqual(ke,.09)
        self.assertAlmostEqual(wacc(60,40,ke,.05,.25),.069)
        self.assertAlmostEqual(wacc(100,0,ke,.05,.25),ke)
        with self.assertRaises(ValueError): wacc(0,0,ke,.05,.25)
        with self.assertRaises(ValueError): wacc(60,40,ke,.05,1.2)


if __name__=='__main__':
    unittest.main()
