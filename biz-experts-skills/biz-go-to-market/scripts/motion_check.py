#!/usr/bin/env python3
"""GTM axes are descriptive; contribution assumptions are explicit."""
import json
import math
import sys

AXES=('price','complexity','buyer','contract','time_to_value')


def recommend_motion(axes):
    if any(v not in ('plg','slg',None) for v in axes.values()) or any(k not in AXES for k in axes): raise ValueError('invalid axes')
    plg=sum(axes.get(a)=='plg' for a in AXES);slg=sum(axes.get(a)=='slg' for a in AXES)
    if plg+slg<len(AXES): return '미확정',plg,slg
    return ('PLG 후보' if plg>=3 else 'SLG 후보'),plg,slg


def unit_economics(p):
    values=[p.get(k) for k in ('arpu_month','expected_months','cac','contribution_rate')]
    if any(x is None for x in values): return None
    arpu,months,cac,margin=values
    if not all(math.isfinite(x) for x in values) or min(arpu,months,cac)<0 or not 0<=margin<=1: raise ValueError('invalid economics')
    ltv=arpu*months*margin
    if not math.isfinite(ltv): raise ValueError('nonfinite contribution')
    ratio=ltv/cac if cac else None
    return ltv,cac,ratio,(ratio>=3 if ratio is not None else None)


def run(p):
    print('Motion heuristic:',recommend_motion(p.get('axes',{})))
    print('Conditional contribution LTV/CAC, illustrative 3x flag:',unit_economics(p))
    print('Procurement, adoption, cash timing and actual costs require separate evidence.')


DEMO={'axes':dict.fromkeys(AXES,'plg'),'arpu_month':30,'expected_months':24,'cac':900,'contribution_rate':.6}
if __name__=='__main__':
    if len(sys.argv)>1:
        with open(sys.argv[1],encoding='utf-8') as f: run(json.load(f))
    else: run(DEMO)
