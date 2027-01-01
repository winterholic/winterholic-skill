#!/usr/bin/env python3
"""Balanced reporting-tree capacity proxy, excluding existing root leader."""
import sys

FIRST_MANAGER_AT=12  # historical reference only, not a model threshold
SPAN=6


def org_shape(engineers,span=SPAN):
    if type(engineers) is not int or engineers<0 or type(span) is not int or span<2:
        raise ValueError('engineers must be nonnegative integer; span integer >=2')
    if engineers==0: return {'managers':0,'layers':0,'note':'no engineers; existing root excluded'}
    nodes=engineers;managers=0;layers=1
    while nodes>span:
        nodes=(nodes+span-1)//span
        managers+=nodes;layers+=1
    return {'managers':managers,'layers':layers,'note':f'balanced tree, root excluded; root reports={nodes}; span={span}; not staffing recommendation'}


def demo():
    for n in (6,12,20,40,80,150): print(n,org_shape(n))


if __name__=='__main__':
    if len(sys.argv)==1: demo()
    elif len(sys.argv) in (2,3): print(org_shape(*map(int,sys.argv[1:])))
    else: raise SystemExit('usage: org_sizing.py [ENGINEERS] [SPAN]')
