#!/usr/bin/env python3
"""Mature, fixed-cohort counts only. Plateau is descriptive, not PMF."""
import math
import sys


def retention(counts):
    if len(counts)<2 or not all(math.isfinite(c) and c>=0 and c==int(c) for c in counts) or counts[0]<=0 or any(c>counts[0] for c in counts):
        raise ValueError('invalid unique-user cohort counts')
    pct=[c/counts[0] for c in counts]
    flat=None if len(pct)<4 else all(abs(b-a)<.02 for a,b in zip(pct[-4:-1],pct[-3:]))
    return pct,flat


def stickiness(dau,mau):
    if not all(math.isfinite(c) and c>=0 and c==int(c) for c in (dau,mau)) or dau>mau:
        raise ValueError('invalid aligned unique-user counts')
    return dau/mau if mau else None


def demo():
    pct,flat=retention([1000,420,310,280,275,270])
    print('Retention:',pct,'descriptive plateau:',flat)
    print('DAU/MAU:',stickiness(1200,5000))


if __name__=='__main__':
    try:
        if len(sys.argv)==1: demo()
        elif sys.argv[1]=='ret' and len(sys.argv)>=4:
            pct,flat=retention([float(x) for x in sys.argv[2:]])
            for i,p in enumerate(pct): print(f'P{i}: {p*100:.1f}%')
            print('descriptive plateau:',flat,'not a health verdict')
        elif sys.argv[1]=='stick' and len(sys.argv)==4:
            ratio=stickiness(*map(float,sys.argv[2:]))
            print('DAU/MAU = N/A' if ratio is None else f'DAU/MAU = {ratio*100:.1f}%')
        else: raise ValueError('usage: cohort.py | ret C0 C1 .. | stick DAU MAU')
    except ValueError as e:
        print(str(e),file=sys.stderr);sys.exit(1)
