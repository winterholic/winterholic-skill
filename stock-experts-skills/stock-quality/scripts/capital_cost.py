"""Conditional CAPM and two-component WACC; decimals, market-value weights."""
from math import isfinite


def cost_of_equity(rf,beta,equity_risk_premium):
    if not all(isfinite(v) for v in (rf,beta,equity_risk_premium)) or equity_risk_premium<0:
        raise ValueError('invalid CAPM assumptions')
    return rf+beta*equity_risk_premium


def wacc(equity_value,debt_value,ke,kd,tax_shield_rate):
    """Assumes effective marginal debt tax shield and no other financing claims."""
    if not all(isfinite(v) for v in (equity_value,debt_value,ke,kd,tax_shield_rate)) or min(equity_value,debt_value)<0 or equity_value+debt_value<=0 or not 0<=tax_shield_rate<=1:
        raise ValueError('invalid capital cost inputs')
    total=equity_value+debt_value
    return equity_value/total*ke+debt_value/total*kd*(1-tax_shield_rate)
