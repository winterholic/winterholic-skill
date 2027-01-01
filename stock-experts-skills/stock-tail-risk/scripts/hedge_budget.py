"""Small-return approximation only; no hedge recommendation or guaranteed loss bound."""
from math import isfinite


def geo_mean_approx(arith,sigma):
    if not all(isfinite(x) for x in (arith,sigma)) or sigma<0 or arith<=-1: raise ValueError('invalid return moments')
    return arith-sigma**2/2


def hedge_compare(base_arith,base_sigma,hedge_cost,sigma_reduction):
    if not all(isfinite(x) for x in (hedge_cost,sigma_reduction,base_sigma)) or hedge_cost<0 or not 0<=sigma_reduction<=base_sigma: raise ValueError('invalid hedge assumptions')
    a=geo_mean_approx(base_arith,base_sigma); b=geo_mean_approx(base_arith-hedge_cost,base_sigma-sigma_reduction)
    return {'무헤지 기하평균%':a*100,'헤지 기하평균%':b*100,'복리 기여%p':(b-a)*100,'판정':'가정상 근사 증가' if b>a else '가정상 근사 감소/동일'}


def recovery_needed(drawdown):
    if not isfinite(drawdown) or not 0<=drawdown<=1: raise ValueError('invalid drawdown')
    return None if drawdown==1 else drawdown/(1-drawdown)


if __name__=='__main__':
    print(hedge_compare(.08,.25,.007,.07))
