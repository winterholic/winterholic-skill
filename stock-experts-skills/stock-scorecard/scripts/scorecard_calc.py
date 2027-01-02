"""Binary probability scoring, event frequency and threshold accuracy are distinct."""
from math import isfinite


def _validate(records):
    for r in records:
        p=r['confidence']; y=r['outcome']
        if not isfinite(p) or not 0<=p<=1 or y not in (0,1): raise ValueError('invalid or unresolved forecast')


def brier(records):
    _validate(records)
    return sum((r['confidence']-r['outcome'])**2 for r in records)/len(records) if records else None


def event_rate_by(records,key='skill'):
    _validate(records); groups={}
    for r in records: groups.setdefault(r[key],[]).append(r['outcome'])
    return {k:{'사건발생률':sum(v)/len(v),'n':len(v),'판정가능':False,'비고':'예측 정확도 아님; 표본 의존성 및 기준선 별도 평가'} for k,v in groups.items()}


def hit_rate_by(records,key='skill'):
    """Deprecated legacy function name; returns event frequency, not accuracy."""
    return event_rate_by(records,key)


def classification_accuracy(records, *, threshold):
    """Explicit binary decision rule, >= threshold predicts occurrence; not P&L."""
    _validate(records)
    if not isfinite(threshold) or not 0<threshold<1: raise ValueError('threshold must be in (0,1)')
    return sum((r['confidence']>=threshold)==bool(r['outcome']) for r in records)/len(records) if records else None


def calibration_table(records,buckets=((0,.2),(.2,.4),(.4,.6),(.6,.8),(.8,1))):
    _validate(records); rows=[]
    if not buckets or buckets[0][0]!=0 or buckets[-1][1]!=1 or any(not 0<=lo<hi<=1 for lo,hi in buckets) or any(a[1]!=b[0] for a,b in zip(buckets,buckets[1:])): raise ValueError('buckets must partition [0,1]')
    for i,(lo,hi) in enumerate(buckets):
        g=[r for r in records if lo<=r['confidence']<hi or i==len(buckets)-1 and r['confidence']==1]
        row={'구간':f'{lo*100:g}~{hi*100:g}%','n':len(g)}
        if g:
            p=sum(r['confidence'] for r in g)/len(g); y=sum(r['outcome'] for r in g)/len(g)
            row.update({'평균확신도':p,'실제사건발생률':y,'과신격차%p':(p-y)*100})
        rows.append(row)
    return rows


if __name__=='__main__':
    print(calibration_table([{'confidence':0,'outcome':0},{'confidence':1,'outcome':1}]))
