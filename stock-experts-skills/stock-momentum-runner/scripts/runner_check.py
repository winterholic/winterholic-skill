"""Illustrative runner heuristics; missing dilution evidence is not low risk."""
from math import isfinite
from decimal import Decimal


def _ratio(a,b):
    if not all(isfinite(x) for x in (a,b)) or a<0 or b<=0: raise ValueError('invalid ratio')
    return a/b


def rvol(today_volume,avg_daily_volume):
    return _ratio(today_volume,avg_daily_volume)


def float_rotation(today_volume,float_shares):
    return _ratio(today_volume,float_shares)


def dilution_risk(has_active_shelf_s3,atm_424b5_last_90d,reverse_split_last_12m,cash_runway_quarters,warrants_overhang_pct):
    xs=(has_active_shelf_s3,atm_424b5_last_90d,reverse_split_last_12m,cash_runway_quarters,warrants_overhang_pct)
    if any(x is None for x in xs): return {'dilution_score':None,'band':'미확정 — 자료 부족'}
    if type(has_active_shelf_s3) is not bool or type(reverse_split_last_12m) is not bool or type(atm_424b5_last_90d) is not int or atm_424b5_last_90d<0 or not all(isfinite(x) and x>=0 for x in (cash_runway_quarters,warrants_overhang_pct)):
        raise ValueError('invalid dilution inputs')
    score=min(100,round(25*has_active_shelf_s3+min(atm_424b5_last_90d*12,36)+20*reverse_split_last_12m+(15 if cash_runway_quarters<2 else 8 if cash_runway_quarters<4 else 0)+min(warrants_overhang_pct*.3,20)))
    return {'dilution_score':score,'band':'높은 검토 필요' if score>=60 else '높음' if score>=35 else '보통' if score>=15 else '낮은 점수 — 안전 미검증'}


def adr_stop_ok(entry,stop,adr_pct):
    if not all(isfinite(x) for x in (entry,stop,adr_pct)) or not 0<stop<entry or adr_pct<0: raise ValueError('invalid long stop')
    risk=(entry-stop)/entry*100
    return {'stop_risk_pct':round(risk,2),'adr_pct':adr_pct,'ok':risk<=adr_pct,'reason':'가정상 거리 비교; 실제 체결/최대손실 미보장'}


def size_by_risk(account,risk_per_trade_pct,entry,stop):
    if not all(isfinite(x) for x in (account,risk_per_trade_pct,entry,stop)) or account<=0 or not 0<=risk_per_trade_pct<=100 or not 0<stop<entry: raise ValueError('invalid sizing inputs')
    a,p,e,s=map(lambda x:Decimal(str(x)),(account,risk_per_trade_pct,entry,stop))
    shares=int(min(a*p/100/(e-s),a/e))
    risk=shares*(e-s)
    return {'shares':shares,'dollar_risk':round(float(risk),2),'risk_pct_of_account':round(float(risk/a*100),3),'note':'현금 한도 및 예정 stop 거리만; 비용·갭·체결 미반영'}


def runner_grade(change_pct,rvol_x,float_shares_m,has_catalyst,dilution_score):
    if any(x is None for x in (change_pct,rvol_x,float_shares_m,has_catalyst,dilution_score)): return {'points':None,'grade':'미확정'}
    if not all(isfinite(x) for x in (change_pct,rvol_x,float_shares_m,dilution_score)) or rvol_x<0 or float_shares_m<=0 or not 0<=dilution_score<=100 or type(has_catalyst) is not bool: raise ValueError('invalid observations')
    pts=(2 if change_pct>=20 else 1 if change_pct>=10 else 0)+(2 if rvol_x>=5 else 1 if rvol_x>=2 else 0)+(2 if float_shares_m<20 else 1 if float_shares_m<100 else 0)+2*has_catalyst
    if dilution_score>=60: return {'points':pts,'grade':'회피','note':'희석 위험 검토; 숏 신호 아님'}
    pts+=int(dilution_score<15)
    return {'points':pts,'grade':'A' if pts>=7 else 'B' if pts>=5 else 'C' if pts>=3 else '회피'}


if __name__=='__main__':
    print(rvol(48e6,6e6),size_by_risk(25000,.5,4.2,3.95))
