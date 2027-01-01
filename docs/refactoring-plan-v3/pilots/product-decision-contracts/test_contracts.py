import math
import sqlite3
import unittest
from cohort import retention,stickiness
from rice import rice,ice


class Contracts(unittest.TestCase):
    def test_cohort(self):
        self.assertEqual(retention([100,0,0,0,0]),([1,0,0,0,0],True))
        self.assertIsNone(retention([100,50])[1])
        self.assertFalse(retention([100,80,30,30,30])[1])
        for counts in ([100,101],[100,-1],[100,float('nan')],[100,3.5]):
            with self.assertRaises(ValueError): retention(counts)
    def test_stickiness(self):
        self.assertEqual(stickiness(20,100),.2)
        self.assertIsNone(stickiness(0,0))
        with self.assertRaises(ValueError): stickiness(101,100)
    def test_rice(self):
        self.assertEqual(rice(1000,1,.8,2),400)
        self.assertEqual(rice(500,2,.8,2),400)
        self.assertEqual(rice(1000,1,.8,4),200)
        for values in [(-1,1,.8,2),(1,1,1.1,2),(1,1,.8,0),(float('nan'),1,.8,2)]:
            with self.assertRaises(ValueError): rice(*values)
        self.assertEqual(ice(7,6,8),336)
        with self.assertRaises(ValueError): ice(11,6,8)
    def test_join_grain(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('CREATE TABLE orders(id PRIMARY KEY, amount); INSERT INTO orders VALUES(1,100),(2,100),(3,200); CREATE TABLE items(order_id); INSERT INTO items VALUES(1),(1),(2),(3);')
            self.assertEqual(db.execute('SELECT sum(amount) FROM orders').fetchone()[0],400)
            self.assertEqual(db.execute('SELECT sum(amount),sum(DISTINCT amount) FROM orders JOIN items ON id=order_id').fetchone(),(500,300))
            self.assertEqual(db.execute('SELECT sum(amount) FROM orders WHERE EXISTS(SELECT 1 FROM items WHERE order_id=id)').fetchone()[0],400)
    def test_assignment_vs_selected(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('CREATE TABLE assigned(id PRIMARY KEY, arm, observed, success);')
            db.executemany('INSERT INTO assigned VALUES(?,?,?,?)',[(i,'A' if i<100 else 'B',int(i<100 or i<180),int(i%2==0)) for i in range(200)])
            counts=dict(db.execute('SELECT arm,count(*) FROM assigned GROUP BY arm'))
            observed=dict(db.execute('SELECT arm,count(*) FROM assigned WHERE observed GROUP BY arm'))
            self.assertEqual(counts,{'A':100,'B':100})
            self.assertEqual(observed,{'A':100,'B':80})
            # Equal planned allocation, 1 degree of freedom; approximate chi-square tail.
            expected=sum(observed.values())/2
            chi=sum((n-expected)**2/expected for n in observed.values())
            self.assertAlmostEqual(chi,2.222222222)
            self.assertAlmostEqual(math.erfc(math.sqrt(chi/2)),.13603713,places=6)
    def test_nrr_and_grr(self):
        start={'a':60,'b':40};end={'a':80,'b':15,'new':100}
        self.assertEqual(sum(end.get(k,0) for k in start)/sum(start.values()),.95)
        self.assertEqual(sum(min(v,end.get(k,0)) for k,v in start.items())/sum(start.values()),.75)


if __name__=='__main__': unittest.main(verbosity=2)
