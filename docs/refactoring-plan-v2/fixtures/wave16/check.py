import unittest
from statistics import median


class Examples(unittest.TestCase):
    def test_edible_portions(self):
        self.assertEqual(600 * 80 // 100, 480)
        self.assertEqual(480 // 160, 3)

    def test_ownership_cost(self):
        self.assertEqual(500000 + 100000 * 3, 800000)
        self.assertEqual(650000 + 40000 * 3, 770000)

    def test_itinerary_budget(self):
        self.assertEqual(540 - 90 - 120 - 60, 270)
        self.assertGreater(300, 270)

    def test_promotion_cost(self):
        self.assertEqual(20000 * 12, 240000)
        self.assertEqual(0 * 4 + 30000 * 8 + 10000, 250000)

    def test_resale_comparison(self):
        self.assertEqual(median([300000, 320000, 500000]), 320000)
        self.assertNotEqual(median([300000, 320000]), 320000)

    def test_evidence_scope(self):
        # Reporting completeness does not imply validity.
        def assess(reported, design_reviewed):
            return (reported, 'reviewed' if design_reviewed else 'unverified')
        self.assertEqual(assess(True, False), (True, 'unverified'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
