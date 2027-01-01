"""Dividend history and coverage; consistent units and cash-flow periods required."""
from math import isfinite


def yield_band_position(yearly_high_yields, yearly_low_yields, current_yield, band_pct=0.10):
    h,l = list(yearly_high_yields),list(yearly_low_yields)
    if not h or len(h)!=len(l) or not all(isfinite(x) and x>=0 for x in h+l+[current_yield]) or not isfinite(band_pct) or not 0<=band_pct<1 or any(a<b for a,b in zip(h,l)):
        raise ValueError('invalid paired yield history')
    high,low = sum(h)/len(h),sum(l)/len(l)
    upper,lower = high*(1-band_pct),low*(1+band_pct)
    if upper<=lower:
        zone='밴드 중첩/구분 불가'
    elif current_yield>=upper:
        zone='역사적 고수익률 후보'
    elif current_yield<=lower:
        zone='역사적 저수익률 후보'
    else:
        zone='중간 범위'
    return {'밴드 고(저평가선)%':round(high,2),'밴드 저(고평가선)%':round(low,2),'현재%':current_yield,'판정':zone}


def dividend_safety(dps_total,net_income,fcf,net_debt,ebit,interest_expense):
    """Legacy dps_total means TOTAL cash dividends, not per-share DPS. net_debt is reported, not scored."""
    if not all(isfinite(x) for x in (dps_total,net_income,fcf,net_debt,ebit,interest_expense)) or min(dps_total,interest_expense)<0:
        raise ValueError('invalid inputs')
    payout=dps_total/net_income if net_income>0 else None
    fcf_cover=fcf/dps_total if dps_total>0 else None
    icr=ebit/interest_expense if interest_expense>0 else None
    flags=[]
    if dps_total==0: flags.append('무배당 — 커버리지 적용 불가')
    if payout is None or payout>0.8: flags.append('이익 커버리지 검토')
    if fcf_cover is not None and fcf_cover<1.2: flags.append('현금흐름 커버리지 검토')
    if icr is None: flags.append('이자보상 적용 불가/미확정')
    elif icr<3: flags.append('이자보상 검토')
    return {'payout':None if payout is None else round(payout,2),'FCF커버리지x':None if fcf_cover is None else round(fcf_cover,2),'이자보상x':None if icr is None else round(icr,1),'순부채(입력값)':net_debt,'경고':flags or ['수치 경보 없음 — 지속성 미검증']}


if __name__ == '__main__':
    print(yield_band_position([5.8,6.1],[3.4,3.6],6.2))
    print(dividend_safety(2800,10000,9000,5000,13000,2000))
