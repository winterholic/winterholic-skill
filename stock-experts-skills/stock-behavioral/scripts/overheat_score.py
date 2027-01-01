"""Uncalibrated percentile composite; missing inputs are explicit."""
from math import isfinite
DEFAULT_WEIGHTS={'신용융자잔고':.30,'거래대금':.20,'신고가종목비율':.15,'개인순매수강도':.20,'변동성지수_역순':.15}


def overheat_score(percentiles,weights=None):
    w=DEFAULT_WEIGHTS if weights is None else weights
    if not w or not all(isfinite(v) and v>=0 for v in w.values()) or sum(w.values())<=0: raise ValueError('invalid weights')
    used={k:percentiles[k] for k in w if w[k]>0 and k in percentiles and percentiles[k] is not None}
    if not all(isfinite(v) and 0<=v<=100 for v in used.values()): raise ValueError('invalid percentile')
    total=sum(w.values()); mass=sum(w[k] for k in used)
    score=sum(used[k]*w[k] for k in used)/mass if mass else None
    missing=[k for k in w if w[k]>0 and k not in used]
    zone='미확정 — 자료 부족' if missing else '높은 합성점수' if score>=80 else '상위 범위' if score>=60 else '중간 범위' if score>40 else '하위 범위' if score>20 else '낮은 합성점수'
    return {'점수':None if score is None else round(score,1),'진자 위치':zone,'사용 지표':list(used),'누락 지표':missing,'가중치 커버리지':mass/total}


if __name__=='__main__':
    print(overheat_score({'거래대금':90}))
