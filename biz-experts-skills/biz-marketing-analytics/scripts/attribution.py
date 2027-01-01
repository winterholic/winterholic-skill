#!/usr/bin/env python3
"""Credit allocations over one observed conversion path, not causal lift."""
import sys
from collections import defaultdict


def _validate(path):
    if not path or any(not isinstance(t,str) or not t.strip() for t in path): raise ValueError('missing/invalid path; keep unattributed conversions separate')


def first(path):
    _validate(path);return defaultdict(float,{path[0]:1.0})


def last(path):
    _validate(path);return defaultdict(float,{path[-1]:1.0})


def linear(path):
    _validate(path);c=defaultdict(float)
    for t in path: c[t]+=1/len(path)
    return c


def position(path):
    _validate(path);c=defaultdict(float)
    if len(path)==1: c[path[0]]=1.0
    elif len(path)==2: c[path[0]]+=.5;c[path[-1]]+=.5
    else:
        c[path[0]]+=.4;c[path[-1]]+=.4
        for t in path[1:-1]: c[t]+=.2/(len(path)-2)
    return c


MODELS=[('first',first),('last',last),('linear',linear),('position',position)]


def compare(path):
    _validate(path)
    for n,fn in MODELS: print(n,dict(fn(path)))
    print('Observed credit only; no causal effect inferred.')


if __name__=='__main__': compare(sys.argv[1:] or ['google_ads','email','organic','direct'])
