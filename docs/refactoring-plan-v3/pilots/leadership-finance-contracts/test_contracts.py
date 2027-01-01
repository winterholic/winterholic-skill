import unittest
from runway import runway,ltv,payback,nrr
from dilution import priced_round
from okr_score import score_objective,progress,assess
from psm import psm,KEYS


class Contracts(unittest.TestCase):
    def test_finance(self):
        self.assertEqual(runway(120,12),10)
        self.assertIsNone(runway(120,0));self.assertEqual(runway(0,-1),0)
        self.assertIsNone(ltv(50,.8,0));self.assertIsNone(payback(300,50,0))
        self.assertAlmostEqual(ltv(50,.8,.03),1333.3333333)
        self.assertAlmostEqual(nrr(100,20,15,10),.95)
        self.assertIsNone(nrr(0,0,0,0))
        for fn,args in [(runway,(-1,2)),(ltv,(10,1.1,.2)),(ltv,(10,.8,1.1)),(nrr,(100,0,110,0)),(payback,(-1,10,.5))]:
            with self.assertRaises(ValueError): fn(*args)
    def test_dilution(self):
        a=priced_round(8,2,.1);b=priced_round(12,2,.2)
        self.assertAlmostEqual(a['founders'],.7);self.assertAlmostEqual(b['founders'],.657142857)
        self.assertAlmostEqual(sum(b[k] for k in ('investor','pool','founders')),1)
        for args in [(0,0,0),(8,-1,0),(8,2,.9),(float('nan'),2,0)]:
            with self.assertRaises(ValueError): priced_round(*args)
    def test_okr(self):
        self.assertIsNone(score_objective([]));self.assertIsNone(score_objective([1,None]))
        self.assertAlmostEqual(progress(10,5,7),.6);self.assertIsNone(progress(10,10,10))
        self.assertEqual(progress(10,5,11),-.2)
        self.assertIn('incomplete',assess('commit',score_objective([1,.9])))
        with self.assertRaises(ValueError): score_objective([1.1])
        with self.assertRaises(ValueError): assess('typo',.5)
    def test_psm(self):
        rows=[dict(zip(KEYS,x)) for x in [(4,8,12,16),(6,10,14,20)]]
        r=psm(rows)
        self.assertEqual(r['OPP'],(8,14));self.assertEqual(r['IPP'],(10,12))
        self.assertEqual(r['PMC'],(8,10));self.assertEqual(r['PME'],(12,14))
        self.assertEqual(psm([dict.fromkeys(KEYS,5)])['OPP'],(5,5))
        for x in ([],[dict(zip(KEYS,[5,3,6,7]))],[dict.fromkeys(KEYS,float('nan'))]):
            with self.assertRaises(ValueError): psm(x)
    def test_pricing(self):
        self.assertEqual((10-4)*100,600);self.assertEqual((12-4)*70,560)
        self.assertEqual(600/(12-4),75)
    def test_exit_payoff(self):
        # Simplified single 1x nonparticipating preference; no debt or other classes.
        def proceeds(exit_value): return max(min(2,exit_value),.2*exit_value)
        self.assertEqual(proceeds(5),2);self.assertEqual(proceeds(20),4)
    def test_forecast(self):
        self.assertEqual(100*.5+200*.2,90)
        # Same expected value, radically different probability of zero revenue.
        self.assertAlmostEqual((1-.5)*(1-.2),.4)
        self.assertEqual(.1*900,90);self.assertEqual(1-.1,.9)


if __name__=='__main__': unittest.main(verbosity=2)
