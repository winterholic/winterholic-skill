"""W0-A/F-001: 표준 라이브러리 회귀 테스트. python test_deepvalue_calc.py"""
import unittest
from deepvalue_calc import graham_number, mos, ncav, netnet_screen, nnwc


class DeepValueContract(unittest.TestCase):
    def test_cutoff_equal_is_not_zero_proxy_mos(self):
        r = netnet_screen(800, 2000, 800)
        self.assertFalse(r["net-net"])
        self.assertEqual(r["NCAV proxy MOS%"], 33.3)
        self.assertEqual(r["cutoff 대비 할인율%"], 0.0)
        self.assertIsNone(r["회수 추정액 기준 MOS%"])
        self.assertNotIn("청산 안전마진%", r)

    def test_below_above_cutoff(self):
        a, b = netnet_screen(799, 2000, 800), netnet_screen(801, 2000, 800)
        self.assertTrue(a["net-net"])
        self.assertFalse(b["net-net"])
        self.assertGreater(a["cutoff 대비 할인율%"], 0)
        self.assertLess(b["cutoff 대비 할인율%"], 0)
        self.assertGreater(b["NCAV proxy MOS%"], 0)

    def test_recovery_distinct_from_book(self):
        r = netnet_screen(25, 120, 70, recovery_value=12)
        self.assertTrue(r["net-net"])
        self.assertEqual(r["NCAV proxy MOS%"], 50.0)
        self.assertEqual(r["회수 추정액 기준 MOS%"], -108.3)

    def test_nonpositive_value_is_not_valid_mos(self):
        for a, l in ((100, 100), (50, 100)):
            r = netnet_screen(0, a, l, recovery_value=0)
            self.assertFalse(r["net-net"])
            self.assertIsNone(r["NCAV proxy MOS%"])
            self.assertIsNone(r["cutoff 대비 할인율%"])
            self.assertIsNone(r["회수 추정액 기준 MOS%"])
        for value in (None, 0, -1, float("nan"), float("inf")):
            self.assertIsNone(mos(value, 1))
        self.assertIsNone(mos(1, -1))

    def test_invalid_screen_input(self):
        for inputs in ((-1, 100, 10), (1, float("nan"), 10), (1, 100, -1)):
            with self.assertRaises(ValueError):
                netnet_screen(*inputs)

    def test_legacy_calculations(self):
        self.assertEqual(ncav(2000, 800), 1200)
        self.assertEqual(nnwc(500, 600, 600, 800), 450)
        self.assertAlmostEqual(graham_number(900, 9500) ** 2, 192375000, places=5)
        self.assertIsNone(graham_number(0, 9500))
        self.assertAlmostEqual(mos(1200, 800), 1 / 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
