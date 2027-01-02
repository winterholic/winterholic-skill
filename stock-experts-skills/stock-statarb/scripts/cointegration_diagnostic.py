"""Training-window augmented Engle-Granger diagnostic; no live trade or I(1) certification."""
import math


def diagnose(y, x, *, maxlag=None, autolag='aic'):
    """Caller must verify aligned, gap-free I(1) levels and predeclare lag/window.

    A constant is fitted. Degenerate fits are rejected rather than accepting p=0.
    Returns fitted intercept/beta for a separate validation window; no future fit.
    """
    import numpy as np
    from statsmodels.tsa.stattools import coint
    a,b=np.asarray(y,dtype=float),np.asarray(x,dtype=float)
    if a.ndim!=1 or b.ndim!=1 or len(a)!=len(b) or len(a)<20:
        raise ValueError('aligned one-dimensional observations required (minimum 20)')
    if not np.isfinite(a).all() or not np.isfinite(b).all() or np.std(a)==0 or np.std(b)==0:
        raise ValueError('nonfinite or constant input')
    centered=b-b.mean()
    beta=float(np.dot(centered,a-a.mean())/np.dot(centered,centered))
    intercept=float(a.mean()-beta*b.mean())
    residual=a-(intercept+beta*b)
    if np.std(residual)<=1e-7*np.std(a):
        raise ValueError('near-perfect collinearity; diagnostic degenerate')
    statistic,pvalue,critical=coint(a,b,trend='c',maxlag=maxlag,autolag=autolag)
    if not all(math.isfinite(float(v)) for v in (statistic,pvalue,*critical)):
        raise ValueError('nonfinite cointegration test; inspect model/data')
    return {'intercept':intercept,'beta':beta,'statistic':float(statistic),'pvalue':float(pvalue),
            'critical_values':list(map(float,critical)),'n':len(a),'null':'no cointegration',
            'trend':'c','maxlag':maxlag,'autolag':autolag,'i1_verified':False}


def apply(y,x,*,intercept,beta):
    if len(y)!=len(x) or not all(math.isfinite(v) for v in (*y,*x,intercept,beta)):
        raise ValueError('invalid validation inputs')
    return [a-intercept-beta*b for a,b in zip(y,x)]
