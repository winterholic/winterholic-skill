import unittest
import sqlite3
from partner_scorecard import evaluate
from org_sizing import org_shape


class Contracts(unittest.TestCase):
    def test_partner(self):
        p=dict(type='channel',fit=5,execution=5,reputation=5,incentive=2)
        self.assertAlmostEqual(evaluate(p)[2],3.95)
        self.assertIn('조건부',evaluate(p)[3])
        self.assertIsNone(evaluate(dict(type='tech',fit=5))[2])
        for values in (dict(p,type='bad'),dict(p,fit=6),dict(p,fit=float('nan')),dict(p,fit=True)):
            with self.assertRaises(ValueError): evaluate(values)
        w=evaluate(p)[1];w['fit']=0
        self.assertAlmostEqual(evaluate(p)[2],3.95)
    def test_org(self):
        self.assertEqual(org_shape(0)['layers'],0)
        self.assertEqual(org_shape(6)['managers'],0)
        self.assertEqual(org_shape(7)['managers'],2)
        self.assertEqual(org_shape(40)['managers'],9)
        for n,s in ((10,1),(10,0),(-1,6),(10,2.5),(True,6)):
            with self.assertRaises(ValueError): org_shape(n,s)
    def test_cash_timing(self):
        def balances(receipts):
            result=[120]
            for r in receipts: result.append(result[-1]+r-20)
            return result
        regular=balances([8]*10); delayed=balances([0]*6+[8]*3+[56])
        self.assertEqual(regular[-1],delayed[-1])
        self.assertEqual(regular[6],48)
        self.assertEqual(delayed[6],0)
        self.assertLess(delayed[7],0)
    def test_partner_economics(self):
        self.assertEqual(10000-2000-3000-1500,3500)
        self.assertEqual(3500-4000,-500)
    def test_automation(self):
        manual=1000*6/60
        new=(900*1+100*20)/60+15
        self.assertAlmostEqual(manual-new,36.6666667)
        self.assertGreater((700*1+300*20)/60+15,manual)
    def test_support_reopen(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE event(ticket INT, seq INT, status TEXT, PRIMARY KEY(ticket,seq))')
            db.executemany('INSERT INTO event VALUES(?,?,?)',[(i,1,'open') for i in range(10)]+[(i,2,'closed') for i in range(8)]+[(i,3,'open') for i in range(2)])
            self.assertEqual(db.execute("SELECT count(DISTINCT ticket) FROM event WHERE status='closed'").fetchone()[0],8)
            self.assertEqual(db.execute("SELECT count(*) FROM event e WHERE status='closed' AND seq=(SELECT max(seq) FROM event WHERE ticket=e.ticket)").fetchone()[0],6)
    def test_community_capacity(self):
        self.assertAlmostEqual((60*5+10*20)/60,8.333333333)
        self.assertGreater((60*5+10*20)/60,6)


if __name__=='__main__': unittest.main(verbosity=2)
