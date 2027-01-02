from datetime import datetime, timedelta
from decimal import Decimal
import unittest


class Contracts(unittest.TestCase):
    def test_refinance_break_even(self):
        fee, monthly_saving = 600000, 50000
        self.assertEqual(fee // monthly_saving, 12)
        self.assertLess(11 * monthly_saving - fee, 0)
        self.assertGreater(13 * monthly_saving - fee, 0)

    def test_deposit_stress_not_market_price(self):
        market, stressed_sale, senior_and_cost, deposit = 300, 240, 150, 100
        self.assertGreaterEqual(market - senior_and_cost, deposit)
        self.assertLess(stressed_sale - senior_and_cost, deposit)
        self.assertEqual(deposit - (stressed_sale - senior_and_cost), 10)

    def test_cash_buffer_includes_debt(self):
        reserve, essentials, debt = 600, 180, 20
        self.assertEqual(Decimal(reserve) / (essentials + debt), 3)
        self.assertGreater(Decimal(reserve) / essentials, 3)

    def test_profit_not_cash(self):
        sales, collected, expenses_paid = 100, 0, 70
        self.assertEqual(sales - expenses_paid, 30)
        self.assertEqual(collected - expenses_paid, -70)

    def test_promotion_total(self):
        promo = 10000 * 6 + 25000 * 18
        flat = 20000 * 24
        self.assertEqual((promo, flat), (510000, 480000))
        self.assertGreater(promo, flat)

    def test_itinerary_deadline(self):
        flight = datetime(2027, 1, 3, 17, 0)
        latest = flight - timedelta(minutes=75 + 120)
        self.assertEqual(latest.strftime('%H:%M'), '13:45')
        self.assertGreater(datetime(2027, 1, 3, 14, 0), latest)

    def test_capacity_not_calendar_hours(self):
        self.assertEqual(8 - 3 - 1 - 1, 3)

    def test_research_unit(self):
        samples = [('patient-a', i) for i in range(100)]
        self.assertEqual(len(samples), 100)
        self.assertEqual(len({patient for patient, _ in samples}), 1)


if __name__ == '__main__':
    unittest.main()
