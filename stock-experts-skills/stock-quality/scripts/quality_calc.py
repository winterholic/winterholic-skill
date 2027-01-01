"""Conditional financial arithmetic; no automatic moat or investment verdict."""
from math import isfinite


def roic(nopat, invested_capital):
    """Use matched operating profit and consistently defined positive capital."""
    if not all(isfinite(x) for x in (nopat,invested_capital)) or invested_capital <= 0:
        return None
    return nopat/invested_capital


def owner_earnings(net_income, dep_amort, maint_capex, wc_increase):
    """Simplified owner earnings; maintenance investment is an estimate."""
    if not all(isfinite(x) for x in (net_income,dep_amort,maint_capex,wc_increase)) or min(dep_amort,maint_capex)<0:
        return None
    return net_income+dep_amort-maint_capex-wc_increase


def spread(roic_val,wacc):
    if roic_val is None or wacc is None or not all(isfinite(x) for x in (roic_val,wacc)):
        return None
    return roic_val-wacc


def intrinsic_perpetuity(oe,growth,discount):
    """Positive distributable cash flow, consistent growth/reinvestment and discount assumptions."""
    if oe is None or not all(isfinite(x) for x in (oe,growth,discount)) or oe<=0 or growth<=-1 or discount<=growth:
        return None
    return oe*(1+growth)/(discount-growth)


if __name__ == '__main__':
    print('Illustrative ROIC:',roic(540,3000),'owner earnings:',owner_earnings(500,120,90,30))
