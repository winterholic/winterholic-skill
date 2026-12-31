"""Direct regression of finite input, arithmetic and CLI semantics."""
import math
import subprocess
import sys
import unittest
from pathlib import Path
from viewport_budget import parse_items, budget

class BudgetContracts(unittest.TestCase):
    def test_invalid_items(self):
        for x in ('-1','nan','inf','12x-1','-1x0','1e308x10','abc','-inf'):
            with self.subTest(x=x), self.assertRaises(SystemExit):
                parse_items([x])
    def test_invalid_viewports(self):
        for h in (0,-1,math.nan,math.inf):
            with self.subTest(h=h), self.assertRaises(ValueError):
                budget(h,[],[],[])
    def test_invalid_sizes_and_overflow(self):
        for items in ([(-1,'x')],[(math.nan,'x')],[(math.inf,'x')],[(1e308,'x'),(1e308,'y')]):
            with self.subTest(items=items), self.assertRaises(ValueError):
                budget(664,items,[],[])
    def test_examples(self):
        self.assertEqual(parse_items(['12x3','0:ok']),[(36.,'간격 12px × 3'),(0.,'ok')])
        self.assertEqual(budget(664,[(359,'a'),(19,'b')],[(36,'c')],[])['remaining'],250)
        self.assertEqual(budget(553,[(500,'a')],[(60,'b')],[])['remaining_worst'],-7)
    def test_cli_rejects_invalid_measurements(self):
        for value in ('0','-1','nan','inf'):
            proc=subprocess.run([sys.executable,str(Path(__file__).with_name('viewport_budget.py')),'--fixed','10','--viewport',value],capture_output=True,text=True)
            self.assertNotEqual(proc.returncode,0)
            self.assertNotIn('iphone-se',proc.stdout)
if __name__=='__main__':
    unittest.main()
