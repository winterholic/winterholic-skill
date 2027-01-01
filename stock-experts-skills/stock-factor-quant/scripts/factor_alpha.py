"""Descriptive OLS using QR; t statistics assume independent homoskedastic errors."""
import math


def ols_alpha(y,factors,names=None):
    n=len(y); k=1+len(factors)
    labels=['alpha']+(list(names) if names is not None else [f'f{i+1}' for i in range(k-1)])
    if n<=k or len(labels)!=k or len(set(labels))!=k or any(len(f)!=n for f in factors): raise ValueError('invalid regression dimensions or labels')
    cols=[[1.0]*n]+[list(f) for f in factors]
    if not all(math.isfinite(v) for c in cols+[y] for v in c): raise ValueError('nonfinite data')
    q=[]; r=[[0.0]*k for _ in range(k)]
    for j,col in enumerate(cols):
        v=list(col); scale=math.hypot(*v)
        for _ in range(2):
            for i,qi in enumerate(q):
                d=sum(a*b for a,b in zip(qi,v)); r[i][j]+=d
                v=[a-d*b for a,b in zip(v,qi)]
        r[j][j]=math.hypot(*v)
        if scale==0 or r[j][j]<=scale*1e-10: raise ValueError('rank deficient or near-collinear design')
        q.append([a/r[j][j] for a in v])
    def solve(rhs):
        b=[0.0]*k
        for i in reversed(range(k)): b[i]=(rhs[i]-sum(r[i][j]*b[j] for j in range(i+1,k)))/r[i][i]
        return b
    b=solve([sum(a*v for a,v in zip(c,y)) for c in q])
    s2=sum((y[i]-sum(b[j]*cols[j][i] for j in range(k)))**2 for i in range(n))/(n-k)
    invcols=[solve([float(i==j) for i in range(k)]) for j in range(k)]
    out={}
    for i,label in enumerate(labels):
        se=math.sqrt(s2*sum(c[i]**2 for c in invcols))
        out[label]={'coef':b[i],'t':b[i]/se if se>0 and s2>1e-28 else None}
    return out


def ic_weights(ics):
    if not all(math.isfinite(x) and -1<=x<=1 for x in ics.values()): raise ValueError('invalid IC')
    tot=sum(abs(v) for v in ics.values())
    return {k:v/tot for k,v in ics.items()} if tot else None


if __name__=='__main__':
    print(ols_alpha([1,3,5,8],[[0,1,2,3]]))
