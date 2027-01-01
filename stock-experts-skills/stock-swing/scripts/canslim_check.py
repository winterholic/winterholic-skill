"""Illustrative CAN SLIM screen; missing observations remain unknown."""
from math import isfinite


def canslim_quant(eps_qoq_yoy_pct,sales_yoy_pct,eps_3y_cagr_pct,roe_pct,rs_percentile):
    if rs_percentile is not None and (not isfinite(rs_percentile) or not 0<=rs_percentile<=100): raise ValueError('invalid percentile')
    checks={}
    for label,value,threshold in [('C: 분기EPS YoY >= +25%',eps_qoq_yoy_pct,25),('C보강: 매출 YoY >= +25%',sales_yoy_pct,25),('A: 3년 EPS CAGR >= +25%',eps_3y_cagr_pct,25),('A보강: ROE >= 17%',roe_pct,17),('L: RS 백분위 >= 80',rs_percentile,80)]:
        checks[label]=None if value is None or not isfinite(value) else value>=threshold
    return {'체크':checks,'통과':f'{sum(v is True for v in checks.values())}/5','미확정':sum(v is None for v in checks.values()),'비고':'S/I/N/M 및 이익 성장률 정의 별도; 투자 결론 아님'}


def base_and_stops(base_high,base_low,entry=None,stop_pct=0.075):
    if not all(isfinite(x) for x in (base_high,base_low,stop_pct)) or not 0<base_low<base_high or not 0<stop_pct<1: raise ValueError('invalid base or stop')
    depth=(base_high-base_low)/base_high*100
    pivot=base_high*1.001
    entry=pivot if entry is None else entry
    if not isfinite(entry) or entry<=0: raise ValueError('invalid entry')
    return {'base깊이%':round(depth,1),'정상범위(12~33%)':12<=depth<=33,'pivot':pivot,'진입':entry,'손절(-7.5%)':entry*(1-stop_pct),'실제 stop_pct':stop_pct,'추격한계(+5%)':pivot*1.05}


if __name__=='__main__':
    print(base_and_stops(4.20,3.5))
