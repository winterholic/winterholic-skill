#!/usr/bin/env python3
"""Ordered, nested unique-person funnel; caller verifies cohort and time window."""
import math
import sys

AARRR = ['Acquisition','Activation','Retention','Revenue']


def funnel(counts):
    if len(counts)<2 or not all(math.isfinite(x) and x>=0 and x==int(x) for x in counts) or any(b>a for a,b in zip(counts,counts[1:])):
        raise ValueError('invalid nested cohort counts')
    steps=[b/a if a else None for a,b in zip(counts,counts[1:])]
    candidates=[(v,i) for i,v in enumerate(steps) if v is not None and v<1]
    return steps,min(candidates,default=(None,None))


def kfactor(invites_per_user,conv):
    if not all(math.isfinite(x) for x in (invites_per_user,conv)) or invites_per_user<0 or not 0<=conv<=1:
        raise ValueError('invalid invitation assumptions')
    return invites_per_user*conv


def show(counts):
    steps,worst=funnel(counts)
    print('Step rates:',steps,'lowest observed rate/index:',worst)
    print('Overall:',counts[-1]/counts[0] if counts[0] else None)
    print('Lowest rate is not necessarily the most valuable intervention.')


def demo():
    show([1000,400,250,120]);print('Conditional k:',kfactor(1.5,.3))


if __name__=='__main__':
    try:
        if len(sys.argv)==1: demo()
        elif sys.argv[1]=='funnel' and len(sys.argv)>=4: show(list(map(float,sys.argv[2:])))
        elif sys.argv[1]=='k' and len(sys.argv)==4: print('Conditional k:',kfactor(*map(float,sys.argv[2:])))
        else: raise ValueError('usage: funnel.py | funnel C1 C2 .. | k INVITES CONV')
    except ValueError as e:
        print(e,file=sys.stderr);sys.exit(1)
