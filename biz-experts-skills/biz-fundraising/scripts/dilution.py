#!/usr/bin/env python3
"""Single priced primary round, no existing pool or convertible securities."""
import math
import sys


def priced_round(pre,invest,pool_pct=0.0):
    """pool_pct is target post-round pool funded by existing holders."""
    if not all(math.isfinite(x) for x in (pre,invest,pool_pct)) or pre<=0 or invest<0 or not 0<=pool_pct<1:
        raise ValueError('invalid round assumptions')
    post=pre+invest
    if not math.isfinite(post) or pool_pct>pre/post: raise ValueError('pool exceeds existing holders share')
    investor=invest/post
    return {'post':post,'investor':investor,'pool':pool_pct,'founders':max(0.0,pre/post-pool_pct)}


def demo():
    for pre,inv,pool in [(8e6,2e6,0),(8e6,2e6,.10),(12e6,2e6,.20)]:
        print(pre,inv,pool,priced_round(pre,inv,pool))
    print('Higher valuation need not imply more founder ownership. No SAFE or preference modeled.')


if __name__=='__main__':
    try:
        if len(sys.argv)==1: demo()
        elif sys.argv[1]=='round' and len(sys.argv) in (4,5): print(priced_round(*map(float,sys.argv[2:])))
        else: raise ValueError('usage: dilution.py | round PRE INVEST [POST_ROUND_POOL_FRACTION]')
    except ValueError as e: print(e,file=sys.stderr);sys.exit(1)
