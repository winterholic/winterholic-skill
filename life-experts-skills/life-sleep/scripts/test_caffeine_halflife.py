import subprocess
import sys
import unittest
from pathlib import Path
from caffeine_halflife import parse_time, parse_doses, remaining_at, cutoff_time


class CaffeineTests(unittest.TestCase):
    def test_half_life(self):
        self.assertAlmostEqual(remaining_at(parse_doses('18:00=100'), parse_time('00:00'), 6), 50)

    def test_previous_day(self):
        self.assertAlmostEqual(remaining_at(parse_doses('18:00@1=100'), parse_time('00:00'), 6), 100/32)

    def test_additive(self):
        self.assertAlmostEqual(remaining_at(parse_doses('18:00=100,00:00=50'), parse_time('00:00'), 6), 100)

    def test_cutoff_math(self):
        bedtime = parse_time('00:00')
        self.assertEqual((bedtime-cutoff_time(bedtime, 50, 6, 200)).total_seconds(), 12*3600)

    def test_bad_numeric(self):
        for h in (0, -1, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                remaining_at(parse_doses('18:00=100'), parse_time('00:00'), h)
        for dose in ('18:00=-1', '18:00=nan', '18:00@-1=5', ''):
            with self.assertRaises(ValueError):
                parse_doses(dose)
        with self.assertRaises(ValueError):
            cutoff_time(parse_time('00:00'), 0, 6, 100)

    def test_cli_not_safety_verdict(self):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('caffeine_halflife.py')), '--doses', '18:00=20', '--bedtime', '00:00'], check=True, capture_output=True, text=True)
        self.assertIn('의학적 상한 아님', result.stdout)
        self.assertNotIn('비교적 양호', result.stdout)


if __name__ == '__main__':
    unittest.main()
