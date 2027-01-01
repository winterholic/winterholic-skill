"""Conditional binary outcome model; cost is total round-trip cost in same units."""
from math import isfinite


def _validate(reward,risk,cost):
    if not all(isfinite(x) for x in (reward,risk,cost)) or reward<=0 or risk<=0 or cost<0:
        raise ValueError('invalid payoff assumptions')


def expectancy(win_rate,reward,risk,cost=0.0):
    _validate(reward,risk,cost)
    if not isfinite(win_rate) or not 0<=win_rate<=1: raise ValueError('invalid probability')
    return win_rate*reward-(1-win_rate)*risk-cost


def breakeven_winrate(reward,risk,cost=0.0):
    _validate(reward,risk,cost)
    return (risk+cost)/(reward+risk)


def position_risk_ok(account,risk_per_trade,max_pct=0.01):
    if not all(isfinite(x) for x in (account,risk_per_trade,max_pct)) or account<=0 or risk_per_trade<0 or not 0<=max_pct<=1:
        raise ValueError('invalid risk inputs')
    return risk_per_trade<=account*max_pct


if __name__=='__main__':
    print(expectancy(.55,8,4,.8),breakeven_winrate(8,4,.8))
