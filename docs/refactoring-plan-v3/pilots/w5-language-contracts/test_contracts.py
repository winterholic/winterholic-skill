import bisect
import itertools
import math
import os
import tempfile
import unittest
from pathlib import Path


def lower_bound(values, target):
    lo, hi = 0, len(values)
    while lo < hi:
        mid = (lo + hi) // 2
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def wilson(successes, n, z=1.959963984540054):
    if not 0 <= successes <= n or n <= 0 or not math.isfinite(z) or z <= 0:
        raise ValueError('invalid count or critical value')
    p = successes / n
    denom = 1 + z*z/n
    center = (p + z*z/(2*n))/denom
    radius = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))/denom
    return max(0., center-radius), min(1., center+radius)


class Contracts(unittest.TestCase):
    def test_lower_bound_duplicates_and_empty(self):
        for size in range(6):
            for values in itertools.combinations_with_replacement(range(-2, 3), size):
                for target in range(-3, 4):
                    i = lower_bound(values, target)
                    self.assertEqual(i, bisect.bisect_left(values, target))
                    self.assertTrue(all(x < target for x in values[:i]))
                    self.assertTrue(all(x >= target for x in values[i:]))

    def test_wilson_boundary_and_symmetry(self):
        low, high = wilson(0, 20)
        self.assertAlmostEqual(low, 0)
        self.assertAlmostEqual(high, 0.1611251580528194)
        low2, high2 = wilson(20, 20)
        self.assertAlmostEqual(low2, 1-high)
        self.assertAlmostEqual(high2, 1-low)
        with self.assertRaises(ValueError):
            wilson(0, 0)

    def test_replace_and_directory_sync(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            dst = root / 'state'
            dst.write_text('old')
            with (root / 'next').open('w') as f:
                f.write('new'); f.flush(); os.fsync(f.fileno())
            with dst.open() as old:
                os.replace(root / 'next', dst)
                fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
                try: os.fsync(fd)
                finally: os.close(fd)
                self.assertEqual(old.read(), 'old')
                self.assertEqual(dst.read_text(), 'new')

if __name__ == '__main__': unittest.main()
