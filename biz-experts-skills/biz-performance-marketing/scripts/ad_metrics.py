#!/usr/bin/env python3
"""Conditional marketing arithmetic, not a spending decision."""
import math
import sys


def roas(rev,spend):
    if not all(math.isfinite(x) for x in (rev,spend)) or spend<=0: raise ValueError('invalid revenue/spend')
    return rev/spend


def cac(spend,customers):
    if not all(math.isfinite(x) for x in (spend,customers)) or spend<0 or customers<0 or customers!=int(customers): raise ValueError('invalid spend/customer count')
    return spend/customers if customers else None


def unit(ltv,cac_v,monthly_margin):
    """LTV is contribution value, not revenue; constant margin payback proxy."""
    if not all(math.isfinite(x) for x in (ltv,cac_v,monthly_margin)) or cac_v<0: raise ValueError('invalid contribution/cost')
    return (ltv/cac_v if cac_v else None, cac_v/monthly_margin if monthly_margin>0 else None)


def verdict_ratio(r):
    if r is None: return 'N/A'
    if r>=3: return 'at/above illustrative 3x benchmark; not approval'
    if r>=1: return 'at/above acquisition cost under assumptions'
    return 'below acquisition cost under assumptions'


def incremental_profit(incremental_revenue,contribution_rate,incremental_spend):
    if not all(math.isfinite(x) for x in (incremental_revenue,contribution_rate,incremental_spend)) or not 0<=contribution_rate<=1 or incremental_spend<0: raise ValueError('invalid scenario')
    return incremental_revenue*contribution_rate-incremental_spend


def demo():
    print('Attributed ROAS:',roas(400,100),'incremental contribution:',incremental_profit(150,.6,100))
    r,p=unit(240,80,12);print(r,verdict_ratio(r),'constant-margin payback:',p)


if __name__=='__main__':
    a=sys.argv
    try:
        if len(a)==1: demo()
        elif a[1]=='roas' and len(a)==4: print(roas(*map(float,a[2:])))
        elif a[1]=='cac' and len(a)==4: print(cac(*map(float,a[2:])))
        elif a[1]=='unit' and len(a)==5:
            r,p=unit(*map(float,a[2:]));print(r,verdict_ratio(r),'payback:',p)
        else: raise ValueError('usage: ad_metrics.py | roas REV SPEND | cac SPEND CUST | unit LTV CAC MONTHLY_MARGIN')
    except ValueError as e:
        print(e,file=sys.stderr);sys.exit(1)
