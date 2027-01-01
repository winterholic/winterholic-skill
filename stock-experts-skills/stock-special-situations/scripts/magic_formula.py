"""Conditional EBIT multiples and event arithmetic; not a trading recommendation."""
from math import isfinite


def earnings_yield(ebit,ev):
    if not all(isfinite(x) for x in (ebit,ev)) or ev<=0:
        return None
    return ebit/ev


def roc(ebit,net_working_capital,net_fixed_assets):
    if not all(isfinite(x) for x in (ebit,net_working_capital,net_fixed_assets)):
        return None
    capital=net_working_capital+net_fixed_assets
    return ebit/capital if capital>0 else None


def magic_rank(stocks):
    """Non-mutating competition ranks; inapplicable rows explicitly unranked."""
    valid=[]; invalid=[]; names=set()
    for s in stocks:
        name=s['name']
        if name in names: raise ValueError('duplicate security identifier')
        names.add(name)
        ey=earnings_yield(s['ebit'],s['ev']); r=roc(s['ebit'],s['nwc'],s['nfa'])
        if ey is None or r is None or s['ebit']<=0:
            invalid.append({'name':name,'EY%':None,'ROC%':None,'종합순위점수':None,'reason':'inapplicable denominator or nonpositive EBIT'})
        else: valid.append((name,ey,r))
    def competition(values):
        ranks={}
        for rank,value in enumerate(sorted(values,reverse=True),1):
            ranks.setdefault(value,rank)
        return ranks
    ey_rank=competition(ey for _,ey,_ in valid)
    roc_rank=competition(r for _,_,r in valid)
    out=[]
    for name,ey,r in valid:
        rank=ey_rank[ey]+roc_rank[r]
        out.append({'name':name,'EY%':round(ey*100,1),'ROC%':round(r*100,1),'종합순위점수':rank})
    return sorted(out,key=lambda s:(s['종합순위점수'],s['name']))+invalid


def arb_annualized(spread_pct,days_to_close):
    """Simple conditional annualization, not compounded/expected return."""
    if not all(isfinite(x) for x in (spread_pct,days_to_close)) or days_to_close<=0 or spread_pct<-100:
        return None
    return spread_pct*365/days_to_close


def arb_expected(gain_pct,prob_close,loss_pct_if_break):
    """Two-outcome undiscounted expectation; probabilities are assumptions."""
    if not all(isfinite(x) for x in (gain_pct,prob_close,loss_pct_if_break)) or not 0<=prob_close<=1 or not 0<=loss_pct_if_break<=100 or gain_pct<-100:
        return None
    return prob_close*gain_pct-(1-prob_close)*loss_pct_if_break


if __name__ == '__main__':
    print('Illustrative conditional spread:',arb_annualized(4,90),'expected:',arb_expected(4,.9,15))
