"""Reverse cash-flow scenario. Equity value requires equity cash flow and cost of equity."""
from math import isfinite


def _dcf_value(fcf0, growth, years, terminal_multiple, discount):
    pv = 0.0
    fcf = fcf0
    for t in range(1, years+1):
        fcf *= 1+growth
        pv += fcf/(1+discount)**t
    return pv + fcf*terminal_multiple/(1+discount)**years


def implied_growth(market_cap, fcf0, years=10, terminal_multiple=15, discount=0.10,
                   lo=-0.5, hi=1.0, tol=1e-4):
    """Return growth (fraction), or None for invalid/unbracketed/unresolved scenarios."""
    if not all(isfinite(x) for x in (market_cap,fcf0,terminal_multiple,discount,lo,hi,tol)):
        return None
    if market_cap <= 0 or fcf0 <= 0 or type(years) is not int or years < 1 or terminal_multiple < 0 or discount <= -1 or lo <= -1 or lo >= hi or not 0 < tol < 1:
        return None
    try:
        v0,v1 = (_dcf_value(fcf0,g,years,terminal_multiple,discount) for g in (lo,hi))
        if not all(isfinite(v) for v in (v0,v1)) or not v0 <= market_cap <= v1:
            return None
        for _ in range(100):
            mid = (lo+hi)/2
            v = _dcf_value(fcf0,mid,years,terminal_multiple,discount)
            if abs(v-market_cap) <= market_cap*tol:
                return mid
            if v < market_cap:
                lo = mid
            else:
                hi = mid
    except (OverflowError, ZeroDivisionError):
        return None
    return None


if __name__ == '__main__':
    print('Illustrative implied growth:',implied_growth(50000,600))
