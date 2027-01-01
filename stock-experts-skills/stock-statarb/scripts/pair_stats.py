"""Descriptive paired-series statistics; aligned timestamps must be checked by caller."""
import math


def _valid(xs):
    if not all(math.isfinite(x) for x in xs): raise ValueError('nonfinite observation')


def hedge_beta(y,x):
    if len(y)!=len(x) or len(x)<2: raise ValueError('unaligned or insufficient observations')
    _valid(x); _valid(y)
    mx=sum(x)/len(x); my=sum(y)/len(y); d=sum((v-mx)**2 for v in x)
    if d<=0: return None
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/d


def spread_series(y,x,beta):
    if len(y)!=len(x) or beta is None or not math.isfinite(beta): raise ValueError('invalid spread inputs')
    _valid(x); _valid(y)
    return [a-beta*b for a,b in zip(y,x)]


def zscore(spread,window=None):
    _valid(spread)
    if window is not None and (type(window) is not int or not 2<=window<=len(spread)): raise ValueError('invalid window')
    s=spread if window is None else spread[-window:]
    if len(s)<2: return None
    m=sum(s)/len(s); sd=math.sqrt(sum((v-m)**2 for v in s)/(len(s)-1))
    return (s[-1]-m)/sd if sd>0 else None


def half_life(spread):
    _valid(spread)
    if len(spread)<3: return None
    phi=hedge_beta(spread[1:],spread[:-1])
    return -math.log(2)/math.log(phi) if phi is not None and 0<phi<1 else None


def hurst(series,lags=(2,4,8,16,32)):
    _valid(series); pts=[]
    for lag in sorted(set(lags)):
        if type(lag) is not int or lag<1: raise ValueError('invalid lag')
        if len(series)-lag<2: continue
        d=[series[i+lag]-series[i] for i in range(len(series)-lag)]
        m=sum(d)/len(d); sd=math.sqrt(sum((v-m)**2 for v in d)/(len(d)-1))
        if sd>0: pts.append((math.log(lag),math.log(sd)))
    if len(pts)<2: return None
    return hedge_beta([y for x,y in pts],[x for x,y in pts])


if __name__=='__main__':
    print(half_life([8,4,2,1,.5]))
