"""Conditional execution arithmetic; no live orders. Percent inputs are percentage points."""
import math


def sqrt_impact_bp(daily_vol_pct, q_over_adv, Y=1.0):
    if not all(math.isfinite(x) and x >= 0 for x in (daily_vol_pct,q_over_adv,Y)):
        raise ValueError('invalid impact assumptions')
    return Y*daily_vol_pct*math.sqrt(q_over_adv)*100


def pov_schedule(order_qty, adv, pov=0.10):
    if not all(math.isfinite(x) for x in (order_qty,adv,pov)) or order_qty<0 or adv<=0 or not 0<pov<=1:
        raise ValueError('invalid schedule')
    daily=math.floor(adv*pov)
    if order_qty and daily<1:
        raise ValueError('assumed daily capacity below one share')
    return {'일별수량':min(order_qty,daily),'소요일수':math.ceil(order_qty/daily) if order_qty else 0,'권고':'고정 ADV 가정; 실제 참여율·거래가능 수량 미검증'}


def is_decompose(decision_price, avg_fill_price, filled_ratio, final_price, side='buy', *, explicit_cost_bp=0.0):
    """Signed shortfall on target notional; omit price only for zero relevant quantity."""
    if side not in ('buy','sell') or not math.isfinite(decision_price) or decision_price<=0 or not math.isfinite(filled_ratio) or not 0<=filled_ratio<=1 or not math.isfinite(explicit_cost_bp) or explicit_cost_bp<0:
        raise ValueError('invalid shortfall inputs')
    def term(price,weight):
        if weight==0: return 0.0
        if price is None or not math.isfinite(price) or price<=0: raise ValueError('required price missing/invalid')
        return (1 if side=='buy' else -1)*(price-decision_price)/decision_price*weight*10000
    trading=term(avg_fill_price,filled_ratio); opportunity=term(final_price,1-filled_ratio)
    return {'체결비용bp':round(trading,1),'기회비용bp':round(opportunity,1),'명시비용bp':round(explicit_cost_bp,1),'IS합계bp':round(trading+opportunity+explicit_cost_bp,1)}


if __name__=='__main__':
    print(is_decompose(10,10.2,.6,11,explicit_cost_bp=10))
