#!/usr/bin/env python3
"""Conditional startup finance proxies; not a cash forecast."""
import math
import sys


def finite(*xs):
    if not all(isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x) for x in xs):
        raise ValueError('finite numeric inputs required')


def runway(cash,burn):
    finite(cash,burn)
    if cash<0: raise ValueError('negative available cash')
    if cash==0: return 0.0
    return cash/burn if burn>0 else None


def ltv(arpu,margin,churn):
    finite(arpu,margin,churn)
    if arpu<0 or not 0<=margin<=1 or not 0<=churn<=1: raise ValueError('invalid assumptions')
    return arpu*margin/churn if churn>0 else None


def payback(cac,arpu,margin):
    finite(cac,arpu,margin)
    if min(cac,arpu)<0 or not 0<=margin<=1: raise ValueError('invalid assumptions')
    return cac/(arpu*margin) if arpu*margin>0 else None


def nrr(start,expansion,churn,contraction):
    finite(start,expansion,churn,contraction)
    if min(start,expansion,churn,contraction)<0 or start+expansion<churn+contraction: raise ValueError('invalid cohort bridge')
    return (start+expansion-churn-contraction)/start if start>0 else None


def demo():
    print('constant burn months:',runway(600000,50000))
    print('stationary LTV proxy:',ltv(50,.8,.03),'payback proxy:',payback(300,50,.8))
    print('cohort NRR:',nrr(100000,15000,8000,3000))


if __name__=='__main__':
    a=sys.argv
    try:
        if len(a)==1: demo()
        else:
            f,n={'runway':(runway,2),'ltv':(ltv,3),'payback':(payback,3),'nrr':(nrr,4)}[a[1]]
            if len(a)!=n+2: raise ValueError('wrong argument count')
            v=f(*map(float,a[2:]));print('N/A' if v is None else v)
    except (ValueError,KeyError) as e: print('error:',e,file=sys.stderr);sys.exit(1)
