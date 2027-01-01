"""Completed, same-calendar weekly series only; caller must verify dates and adjustments."""
from math import isfinite


def _sma(xs,n):
    return [sum(xs[i-n+1:i+1])/n for i in range(n-1,len(xs))]


def stage_check(weekly_closes,weekly_volumes,ma_weeks=30,slope_lookback=4):
    if type(ma_weeks) is not int or type(slope_lookback) is not int or min(ma_weeks,slope_lookback)<1: raise ValueError('invalid window')
    if len(weekly_closes)!=len(weekly_volumes): raise ValueError('unaligned observations')
    if len(weekly_closes)<max(ma_weeks+slope_lookback,14): return {'오류':'완성 주봉 부족'}
    if not all(isfinite(x) and x>0 for x in weekly_closes) or not all(isfinite(x) and x>=0 for x in weekly_volumes): raise ValueError('invalid price/volume')
    ma=_sma(weekly_closes,ma_weeks)
    slope=(ma[-1]/ma[-1-slope_lookback]-1)*100
    avg=sum(weekly_volumes[-14:-1])/13
    mult=weekly_volumes[-1]/avg if avg>0 else None
    state='평탄(Stage 1 또는 3 후보)' if abs(slope)<.7 else '상향(Stage 2 후보)' if slope>0 else '하향(Stage 4 후보)'
    return {'30주MA':ma[-1],f'MA기울기({slope_lookback}주)%':round(slope,2),'MA상태':state,'주가>MA':weekly_closes[-1]>ma[-1],'금주 거래량배수':None if mult is None else round(mult,2),'거래량 조건(>=1.4x)':None if mult is None else mult>=1.4}


def mansfield_rs(stock_closes,index_closes,n=52):
    if type(n) is not int or n<1: raise ValueError('invalid window')
    if len(stock_closes)!=len(index_closes): raise ValueError('unaligned observations')
    if not all(isfinite(x) and x>0 for xs in (stock_closes,index_closes) for x in xs): raise ValueError('invalid prices')
    if len(stock_closes)<n+4: return {'오류':f'{n+4}개 이상 필요'}
    ratio=[s/i for s,i in zip(stock_closes,index_closes)]
    base=_sma(ratio,n); now=(ratio[-1]/base[-1]-1)*100; prev=(ratio[-5]/base[-5]-1)*100
    return {'RS(0선 기준)':round(now,2),'추세':'상승' if now>prev else '하락/횡보'}


if __name__=='__main__':
    print(stage_check(list(range(100,140)),[1000]*40))
