from pathlib import Path
import subprocess,sys,unittest
SCRIPT=Path(__file__).with_name('polybudget.py')
class Contract(unittest.TestCase):
    def run_cli(self,*args):return subprocess.run([sys.executable,str(SCRIPT),*args],capture_output=True,text=True)
    def test_legacy(self):
        for args in [(),('mobile','10000'),('check','10,000')]:self.assertEqual(self.run_cli(*args).returncode,0)
    def test_invalid(self):
        for args in [('mobile','-1'),('mobile','nan'),('mobile',),('mobile','10','--instances','0')]:self.assertEqual(self.run_cli(*args).returncode,2)
    def test_explicit_limit(self):
        for tris,code in [('10000',0),('10001',1)]:self.assertEqual(self.run_cli('mobile',tris,'--max-tris','10000').returncode,code)
    def test_instances(self):self.assertIn('50,000',self.run_cli('mobile','10000','--instances','5').stdout)
    def test_no_implicit_pass(self):self.assertIn('not performance acceptance',self.run_cli('mobile','10000').stdout)
if __name__=='__main__':unittest.main()
