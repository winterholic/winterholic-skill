"""Ascending swing arithmetic, not a forecast. Return unrounded prices."""
from math import isfinite
RETRACE=[0.236,0.382,0.5,0.618,0.786]
EXTEND=[1.0,1.272,1.618,2.618]


def _range(low,high):
    if not all(isfinite(x) for x in (low,high)) or not 0<low<high: raise ValueError('invalid ascending swing')
    return high-low


def retracements(swing_low,swing_high):
    rng=_range(swing_low,swing_high)
    return {f'{r:.3f}':swing_high-rng*r for r in RETRACE}


def extensions(swing_low,swing_high,retrace_low=None):
    rng=_range(swing_low,swing_high)
    base=swing_low if retrace_low is None else retrace_low
    if not isfinite(base) or not swing_low<=base<=swing_high: raise ValueError('invalid retracement anchor')
    return {f'{e:.3f}':base+rng*e for e in EXTEND}


def invalidation(wave1_start,label='Wave 2'):
    if not isfinite(wave1_start) or wave1_start<=0: raise ValueError('invalid anchor')
    return {f'{label} 무효화 레벨':wave1_start,'규칙':'상승 Wave 2 가정: 시작점 하향 돌파 시 해당 카운트 무효; 대안은 별도 검증'}


if __name__=='__main__':
    print(retracements(2350,2720),extensions(2350,2720,2580))
