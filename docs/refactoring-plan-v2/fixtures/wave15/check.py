import unittest
from decimal import Decimal as D
from collections import Counter


class JudgmentExamples(unittest.TestCase):
    def test_work_capacity(self):
        self.assertEqual(D('6') - D('2') - D('1') - D('0.5'), D('2.5'))
        self.assertLess(D('2.5'), D('6'))

    def test_negotiation_comparison(self):
        a = 50000000 - 2400000
        b = 48000000 - 600000
        self.assertEqual((a, b), (47600000, 47400000))
        self.assertEqual(a - b, 200000)

    def test_career_funnel(self):
        self.assertEqual(D(4) / D(20), D('.2'))
        self.assertEqual(D(1) / D(4), D('.25'))
        self.assertEqual(D(1) / D(20), D('.05'))

    def test_learning_transfer_oracle(self):
        orders = [(1, 100), (2, 200)]
        items = [1, 1, 2]
        joined = [amount for key, amount in orders for item in items if key == item]
        self.assertEqual(Counter(joined), Counter({100: 2, 200: 1}))
        self.assertEqual(sum(joined), 400)
        self.assertEqual(sum(amount for _, amount in orders), 300)

    def test_presentation_budget(self):
        self.assertEqual(sum([2, 3, 4, 3, 3]), 15)

    def test_food_label_units(self):
        # Invented label: 8 g per 100 g, serving 150 g.
        self.assertEqual(D(8) * D(150) / D(100), D(12))

    def test_reference_range_uncertainty(self):
        # An educational representation, not a clinical rule.
        def record(value, low, high):
            return ('within_reference' if low <= value <= high else 'outside_reference', 'clinical_interpretation_required')
        self.assertEqual(record(5, 4, 6), ('within_reference', 'clinical_interpretation_required'))
        self.assertEqual(record(7, 4, 6), ('outside_reference', 'clinical_interpretation_required'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
