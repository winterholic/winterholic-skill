#!/usr/bin/env python3
"""Illustrative partner review; weighted ratings are not authorization."""
import json
import math
import sys

WEIGHTS = {
    'channel': {'fit': .25, 'execution': .20, 'reputation': .20, 'incentive': .35},
    'tech': {'fit': .25, 'execution': .35, 'reputation': .20, 'incentive': .20},
    'strategic': {'fit': .25, 'execution': .25, 'reputation': .25, 'incentive': .25},
}


def evaluate(p):
    t=p.get('type','strategic')
    if t not in WEIGHTS: raise ValueError('unknown partner type')
    w=WEIGHTS[t].copy()
    values=[p.get(a) for a in w]
    if any(v is not None and (isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or not 1<=v<=5) for v in values):
        raise ValueError('ratings must be finite 1..5 or unknown')
    if any(v is None for v in values): return t,w,None,'미확정 — 근거 부족'
    score=math.fsum(p[a]*weight for a,weight in w.items())
    if min(values)<=2: verdict='조건부 — 취약 축 검토'
    elif score>=4: verdict='상세 실사 후보 — 계약 승인 아님'
    elif score>=3: verdict='조건부 — 약한 축 검토'
    else: verdict='보류 후보'
    return t,w,score,verdict


def run(p): print(evaluate(p))


DEMO={'type':'tech','fit':5,'execution':3,'reputation':4,'incentive':2}
if __name__=='__main__':
    if len(sys.argv)>1:
        with open(sys.argv[1],encoding='utf-8') as f: run(json.load(f))
    else: run(DEMO)
