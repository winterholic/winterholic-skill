"""PEG/PEGY and annual EPS growth; percentages use percentage points."""
from math import isfinite


def peg(per, growth_pct):
    if not all(isfinite(x) and x > 0 for x in (per, growth_pct)):
        return None
    return per / growth_pct


def pegy(per, growth_pct, div_yield_pct):
    if peg(per, growth_pct) is None or not isfinite(div_yield_pct) or div_yield_pct < 0:
        return None
    return per / (growth_pct + div_yield_pct)


def eps_cagr_smoothed(eps_series):
    """Annual, comparable positive EPS observations; smooth endpoints for >=4 years."""
    n = len(eps_series)
    if n < 2 or not all(isfinite(x) and x > 0 for x in eps_series):
        return None
    if n >= 4:
        begin, end, years = sum(eps_series[:2])/2, sum(eps_series[-2:])/2, n-2
    else:
        begin, end, years = eps_series[0], eps_series[-1], n-1
    return ((end/begin)**(1/years)-1)*100


if __name__ == '__main__':
    g = eps_cagr_smoothed([520,610,700,890,1050])
    print(f'Illustrative EPS growth {g:.2f}%, PEG {peg(18,g):.2f}, PEGY {pegy(18,g,1):.2f}')
