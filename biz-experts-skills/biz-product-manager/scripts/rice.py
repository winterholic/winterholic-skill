#!/usr/bin/env python3
"""Comparable discretionary bets only; commitments and risk are separate."""
import math
import sys

IMPACT_TIERS={'massive':3.,'high':2.,'medium':1.,'low':.5,'minimal':.25}
CONF_TIERS={'high':1.,'medium':.8,'low':.5}


def rice(reach,impact,confidence,effort):
    if not all(math.isfinite(x) for x in (reach,impact,confidence,effort)) or min(reach,impact)<0 or not 0<=confidence<=1 or effort<=0:
        raise ValueError('invalid RICE inputs')
    result=reach*impact*confidence/effort
    if not math.isfinite(result): raise ValueError('nonfinite score')
    return result


def ice(impact,confidence,ease):
    if not all(math.isfinite(x) and 1<=x<=10 for x in (impact,confidence,ease)):
        raise ValueError('ICE inputs must be 1..10')
    return impact*confidence*ease


def demo():
    print('Illustrative comparable bets:',rice(1000,1,.8,2),rice(500,2,.8,2))
    print('Sensitivity:',rice(1000,1,.8,4))
    print('Mandatory obligations and dependencies are not ranked by score alone.')


if __name__=='__main__':
    try:
        if len(sys.argv)==1: demo()
        elif sys.argv[1]=='rice' and len(sys.argv)==6: print(f'RICE = {rice(*map(float,sys.argv[2:])):.1f}')
        elif sys.argv[1]=='ice' and len(sys.argv)==5: print(f'ICE = {ice(*map(float,sys.argv[2:])):.1f}')
        else: raise ValueError('usage: rice.py | rice REACH IMPACT CONF EFFORT | ice IMPACT CONF EASE')
    except ValueError as e:
        print(str(e),file=sys.stderr);sys.exit(1)
