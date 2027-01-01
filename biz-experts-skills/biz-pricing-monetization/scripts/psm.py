#!/usr/bin/env python3
"""Discrete survey intersections, not demand, with explicit crossing brackets."""
import csv
import math
import sys

KEYS=('too_cheap','cheap','expensive','too_expensive')


def psm(rows):
    if not rows: raise ValueError('no respondents')
    data=[]
    for r in rows:
        x=[r[k] for k in KEYS]
        if not all(math.isfinite(v) and v>=0 for v in x) or any(a>b for a,b in zip(x,x[1:])): raise ValueError('invalid ordered thresholds')
        data.append(x)
    grid=sorted({v for row in data for v in row})
    def bracket(i,j):
        # Inclusive falling and rising empirical counts at observed prices.
        diffs=[sum(x[i]>=p for x in data)-sum(x[j]<=p for x in data) for p in grid]
        equal=[p for p,d in zip(grid,diffs) if d==0]
        if equal: return (equal[0],equal[-1])
        for k in range(1,len(grid)):
            if diffs[k-1]>0 and diffs[k]<0: return (grid[k-1],grid[k])
        return None
    return {name:bracket(i,j) for name,i,j in [('OPP',0,3),('IPP',1,2),('PMC',0,2),('PME',1,3)]}


def report(rows):
    print('Observed-price crossing brackets:',psm(rows))
    print('Inclusive threshold convention. Equal observed samples may span an interval; no interpolation or profit optimum.')


def load_csv(path):
    with open(path,newline='',encoding='utf-8-sig') as f:
        return [{k:float(row[k]) for k in KEYS} for row in csv.DictReader(f)]


def demo(): report([dict(zip(KEYS,x)) for x in [(4,8,12,16),(6,10,14,20)]])


if __name__=='__main__':
    try:
        if len(sys.argv)==1: demo()
        elif len(sys.argv)==2: report(load_csv(sys.argv[1]))
        else: raise ValueError('usage: psm.py [FILE.csv]')
    except (OSError,ValueError,KeyError) as e: print(e,file=sys.stderr);sys.exit(1)
