"""Observed price labels and conditional Sharpe diagnostics, not trading signals."""
import math
from statistics import NormalDist
_N = NormalDist()


def triple_barrier(prices, entry_idx, tp_pct, sl_pct, max_hold):
    if type(entry_idx) is not int or not 0<=entry_idx<len(prices) or type(max_hold) is not int or max_hold<1 or not all(math.isfinite(x) for x in (tp_pct,sl_pct)) or tp_pct<=0 or not 0<sl_pct<1:
        raise ValueError('invalid label parameters')
    if not all(math.isfinite(x) and x>0 for x in prices): raise ValueError('invalid prices')
    p0=prices[entry_idx]; upper=p0*(1+tp_pct); lower=p0*(1-sl_pct)
    for t in range(entry_idx+1,min(entry_idx+max_hold+1,len(prices))):
        if prices[t]>=upper: return {'label':1,'exit':t,'이유':'익절 장벽'}
        if prices[t]<=lower: return {'label':-1,'exit':t,'이유':'손절 장벽'}
    if entry_idx+max_hold>=len(prices): return {'label':None,'exit':None,'이유':'관측기간 부족'}
    return {'label':0,'exit':entry_idx+max_hold,'이유':'시간 만료'}


def deflated_sharpe(sr_hat,n_trials,T,skew=0.0,kurt=3.0,var_across_trials=None):
    """Approximation under independent trials and moment assumptions; kurt is non-excess."""
    if type(n_trials) is not int or n_trials<1 or type(T) is not int or T<2 or not all(math.isfinite(x) for x in (sr_hat,skew,kurt)) or kurt<1: raise ValueError('invalid moments or counts')
    if n_trials==1: sr0=0.0
    else:
        if var_across_trials is None or not math.isfinite(var_across_trials) or var_across_trials<0: raise ValueError('observed trial variance required')
        g=0.5772156649
        sr0=math.sqrt(var_across_trials)*((1-g)*_N.inv_cdf(1-1/n_trials)+g*_N.inv_cdf(1-1/(n_trials*math.e)))
    v=1-skew*sr_hat+(kurt-1)*sr_hat**2/4
    if not math.isfinite(v) or v<=0: raise ValueError('invalid Sharpe variance')
    return _N.cdf((sr_hat-sr0)*math.sqrt(T-1)/math.sqrt(v))


if __name__=='__main__':
    print(triple_barrier([100,102,104],0,.05,.03,5))
