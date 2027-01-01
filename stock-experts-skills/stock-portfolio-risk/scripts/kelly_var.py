"""Conditional sizing and normal loss quantiles, not portfolio recommendations."""
from statistics import NormalDist
from math import isfinite
_N=NormalDist()


def _finite(*xs):
    if not all(isfinite(x) for x in xs): raise ValueError('nonfinite input')


def kelly_invest(mu,rf,sigma,fraction=.5):
    _finite(mu,rf,sigma,fraction)
    if sigma<=0 or not 0<=fraction<=1: raise ValueError('invalid volatility/fraction')
    f=(mu-rf)/sigma**2
    return {'full_kelly':f,'적용비중':f*fraction}


def kelly_bet(p,b):
    _finite(p,b)
    if not 0<=p<=1 or b<=0: raise ValueError('invalid odds')
    return (b*p-(1-p))/b


def var_cvar(value,mu,sigma,conf=.95):
    _finite(value,mu,sigma,conf)
    if value<0 or sigma<0 or not 0<conf<1: raise ValueError('invalid loss model')
    z=_N.inv_cdf(1-conf)
    return {'VaR':-(mu+z*sigma)*value,'CVaR':-(mu-sigma*_N.pdf(z)/(1-conf))*value,'신뢰수준':conf}


def vol_target_mult(target_vol,realized_vol,cap=1.5):
    _finite(target_vol,realized_vol,cap)
    if target_vol<0 or realized_vol<=0 or cap<0: raise ValueError('invalid volatility target')
    return min(target_vol/realized_vol,cap)


if __name__=='__main__':
    print(var_cvar(10000,.008,.06))
