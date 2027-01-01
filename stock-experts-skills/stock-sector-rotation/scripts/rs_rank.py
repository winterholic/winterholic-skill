"""Own relative-price proxy, not proprietary RRG; caller aligns actual timestamps."""
from math import isfinite


def rs_rank(sectors,benchmark,ratio_window=50,mom_window=10):
    if type(ratio_window) is not int or type(mom_window) is not int or min(ratio_window,mom_window)<1 or len(benchmark)<ratio_window+mom_window: raise ValueError('insufficient history or invalid windows')
    if not all(isfinite(x) and x>0 for x in benchmark): raise ValueError('invalid benchmark')
    out=[]
    for name,closes in sectors.items():
        if len(closes)!=len(benchmark) or not all(isfinite(x) and x>0 for x in closes): raise ValueError('unaligned or invalid prices')
        ratio=[c/b for c,b in zip(closes,benchmark)]
        now=ratio[-1]/(sum(ratio[-ratio_window:])/ratio_window)*100
        prev=ratio[-1-mom_window]/(sum(ratio[-ratio_window-mom_window:-mom_window])/ratio_window)*100
        mom=now-prev
        phase='경계' if abs(now-100)<1e-10 or abs(mom)<1e-10 else 'Leading' if now>100 and mom>0 else 'Weakening' if now>100 else 'Improving' if mom>0 else 'Lagging'
        out.append({'섹터':name,'RS-Ratio':now,'RS-Mom':mom,'국면':phase})
    return sorted(out,key=lambda r:(-r['RS-Ratio'],r['섹터']))


if __name__=='__main__':
    print(rs_rank({'same':[100]*60},[100]*60))
