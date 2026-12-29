"""Synthetic architecture contracts, not a deployment or framework test."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP, ROUND_DOWN
import unittest


def legacy_total(price, quantity, discount):
    if quantity <= 0 or price < 0 or not 0 <= discount <= 1:
        raise ValueError('invalid purchase')
    return (price * quantity * (1 - discount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def new_total(price, quantity, discount, rounding=ROUND_HALF_UP):
    if quantity <= 0 or price < 0 or not 0 <= discount <= 1:
        raise ValueError('invalid purchase')
    subtotal = price * quantity
    return (subtotal - subtotal * discount).quantize(Decimal('0.01'), rounding=rounding)


@dataclass(frozen=True)
class OrderLine:
    sku: str
    unit_price: Decimal
    quantity: int

    def total(self):
        return new_total(self.unit_price, self.quantity, Decimal(0))


def quote(price_port, sku, quantity):
    return OrderLine(sku, price_port(sku), quantity)


def observe(fn, *args):
    try:
        return ('ok', fn(*args))
    except ValueError as exc:
        return ('error', str(exc))


def probe_model(started, dependency_ready, process_healthy):
    """Illustrative independent probe policy, not kubelet implementation."""
    if not started:
        return {'startup': False, 'ready': False, 'liveness': None}
    return {'startup': True, 'ready': dependency_ready and process_healthy,
            'liveness': process_healthy}


def review_changes(changes):
    """Conservative synthetic plan classification, never applies changes."""
    if not changes:
        return 'NO_CHANGES'
    if any(c['action'] not in {'create', 'update', 'replace', 'delete'} for c in changes):
        return 'REVIEW_UNKNOWN'
    if any(c['data_bearing'] and c['action'] in {'replace', 'delete'} for c in changes):
        return 'REVIEW_DATA_LOSS'
    return 'REVIEW_REQUIRED'


class ArchitectureContracts(unittest.TestCase):
    def test_refactoring_parity(self):
        for p in ('0', '0.015', '1.25', '100.99', '-1'):
            for n in (0, 1, 3):
                for d in ('0', '0.1', '1', '1.1'):
                    args = (Decimal(p), n, Decimal(d))
                    self.assertEqual(observe(legacy_total, *args), observe(new_total, *args))

    def test_independent_oracle_detects_rounding_mutant(self):
        args = (Decimal('1.015'), 1, Decimal(0))
        self.assertEqual(new_total(*args), Decimal('1.02'))
        self.assertNotEqual(new_total(*args, rounding=ROUND_DOWN), Decimal('1.02'))

    def test_two_adapters_and_snapshot(self):
        prices = {'A': Decimal('4.25')}
        old_order = quote(prices.__getitem__, 'A', 2)
        second_order = quote(lambda sku: Decimal('4.25') if sku == 'A' else Decimal(0), 'A', 2)
        self.assertEqual(old_order, second_order)
        self.assertEqual(old_order.total(), Decimal('8.50'))
        prices['A'] = Decimal('5.00')
        self.assertEqual(old_order.total(), Decimal('8.50'))
        self.assertEqual(quote(prices.__getitem__, 'A', 2).total(), Decimal('10.00'))

    def test_probe_startup(self):
        self.assertEqual(probe_model(False, True, True),
                         {'startup': False, 'ready': False, 'liveness': None})

    def test_probe_dependency_vs_process_failure(self):
        self.assertEqual(probe_model(True, False, True),
                         {'startup': True, 'ready': False, 'liveness': True})
        self.assertEqual(probe_model(True, True, False),
                         {'startup': True, 'ready': False, 'liveness': False})
        self.assertTrue(probe_model(True, True, True)['ready'])

    def test_plan_review(self):
        self.assertEqual(review_changes([]), 'NO_CHANGES')
        self.assertEqual(review_changes([dict(action='update', data_bearing=False)]), 'REVIEW_REQUIRED')
        for action in ('replace', 'delete'):
            self.assertEqual(review_changes([dict(action=action, data_bearing=True)]), 'REVIEW_DATA_LOSS')
        self.assertEqual(review_changes([dict(action='unknown', data_bearing=False)]), 'REVIEW_UNKNOWN')


if __name__ == '__main__':
    unittest.main(verbosity=2)
