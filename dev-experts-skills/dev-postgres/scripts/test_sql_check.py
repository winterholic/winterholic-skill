from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).with_name('sql_check.py')

class Check(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)
    def test_missing_and_empty(self):
        with TemporaryDirectory() as d:
            self.assertEqual(self.run_cli(Path(d)/'missing.sql').returncode, 2)
            self.assertEqual(self.run_cli(d).returncode, 2)
    def test_clean_and_findings(self):
        with TemporaryDirectory() as d:
            f = Path(d)/'query.sql'
            f.write_text('SELECT id FROM orders;', encoding='utf-8')
            self.assertEqual(self.run_cli(f).returncode, 0)
            f.write_text('SELECT * FROM orders;', encoding='utf-8')
            self.assertEqual(self.run_cli(f).returncode, 1)
            self.assertEqual(self.run_cli(f, Path(d)/'missing.sql').returncode, 2)
    def test_bad_encoding(self):
        with TemporaryDirectory() as d:
            f = Path(d)/'query.sql'
            f.write_bytes(b'\xff\xfe')
            self.assertEqual(self.run_cli(f).returncode, 2)
    def test_suppression(self):
        with TemporaryDirectory() as d:
            f = Path(d)/'query.sql'
            f.write_text('SELECT * FROM orders; -- sql-ok: export all fields', encoding='utf-8')
            self.assertEqual(self.run_cli(f).returncode, 0)
    def test_unsupported(self):
        with TemporaryDirectory() as d:
            f = Path(d)/'note.txt'
            f.write_text('SELECT * FROM orders;', encoding='utf-8')
            self.assertEqual(self.run_cli(f).returncode, 2)

if __name__ == '__main__':
    unittest.main()
