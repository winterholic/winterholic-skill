"""Historical 2023–2025 Korean national income tax arithmetic, not a return calculator."""
from math import isfinite

BRACKETS = [(0,.06),(14_000_000,.15),(50_000_000,.24),(88_000_000,.35),(150_000_000,.38),(300_000_000,.40),(500_000_000,.42),(1_000_000_000,.45)]


def _nonnegative(*values):
    if not all(isfinite(x) and x >= 0 for x in values):
        raise ValueError('nonnegative finite amounts required')


def income_tax(taxable, *, year=2025):
    if type(year) is not int or year not in (2023,2024,2025):
        raise ValueError('unsupported tax year; verify applicable table')
    _nonnegative(taxable)
    tax=0.0
    for i,(floor,rate) in enumerate(BRACKETS):
        upper=BRACKETS[i+1][0] if i+1<len(BRACKETS) else taxable
        if taxable>floor:
            tax+=(min(taxable,upper)-floor)*rate
    return tax


def marginal_rate(taxable):
    """Rate on last positive unit of taxable base, not on whole deduction."""
    _nonnegative(taxable)
    return next(r for f,r in reversed(BRACKETS) if taxable>f) if taxable else .06


def savings(taxable_base,amount,credit_rate,*,year=2025):
    """Separate hypothetical alternatives; nonrefundable credit and no other adjustments."""
    _nonnegative(taxable_base,amount,credit_rate)
    if credit_rate>1: raise ValueError('rate must be a fraction')
    base=income_tax(taxable_base,year=year)
    deduction=base-income_tax(max(0,taxable_base-amount),year=year)
    nominal=amount*credit_rate
    return {'base_tax':base,'deduction_saving':deduction,'nominal_credit':nominal,'credit_saving':min(base,nominal)}


def compare(taxable_base,amount,credit_rate,*,year=2025):
    print('Historical national tax only; assume eligible alternative deductions/credits')
    for key,value in savings(taxable_base,amount,credit_rate,year=year).items():
        print(f'{key}: {value:,.0f} KRW')


def reconcile(assessed_tax,eligible_credit,prepaid):
    """Toy national-tax reconciliation; no other credits, penalties or local tax."""
    _nonnegative(assessed_tax,eligible_credit,prepaid)
    return max(0,assessed_tax-eligible_credit)-prepaid


if __name__=='__main__':
    compare(15_000_000,2_000_000,.15)
    print('Synthetic settlement:',reconcile(1_000_000,200_000,700_000))
