"""Synthetic outcome-based grading; does not inspect spreadsheet formulas."""
from decimal import Decimal, InvalidOperation

CASES = [
    ([('paid', '12.50'), ('open', '99.00'), ('paid', '2.25')], Decimal('14.75')),
    ([('open', '2.00'), ('paid', '7.50'), ('paid', '7.25'), ('paid', '4.00')], Decimal('18.75')),
    ([('open', '9.25')], Decimal('0.00')),
]


def expected(rows):
    return sum((Decimal(amount) for status, amount in rows if status == 'paid'), Decimal(0))


def grade(rows, answer):
    try:
        actual = Decimal(str(answer))
        if not actual.is_finite():
            return 'INVALID'
        return 'PASS' if abs(actual - expected(rows)) <= Decimal('0.005') else 'RETRY'
    except (InvalidOperation, ValueError):
        return 'INVALID'


def main():
    for rows, target in CASES:
        assert expected(rows) == target
        assert grade(rows, str(target)) == 'PASS'
        assert grade(rows, str(target + Decimal('0.01'))) == 'RETRY'
    assert grade(CASES[1][0], str(CASES[0][1])) == 'RETRY'
    for invalid in ('NaN', 'Infinity', '', 'not a number'):
        assert grade(CASES[0][0], invalid) == 'INVALID'
    print('PASS learning: 3 datasets, correct/incorrect results, stale answer, 4 invalid inputs')
    print('NOT_RUN: formula inspection, real spreadsheet execution, learner transfer')


if __name__ == '__main__':
    main()
