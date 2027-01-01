"""Illustrative macro classification; not a forecast or allocation signal."""
from math import isfinite
ASSET_MAP={('up','up'):['원자재','물가채','이머징채'],('up','down'):['주식','국채'],('down','up'):['원자재','물가채','금','현금'],('down','down'):['국채','물가채','현금']}


def quadrant(pmi,pmi_3m_delta,cpi_yoy,cpi_3m_trend):
    if any(x is None for x in (pmi,pmi_3m_delta,cpi_yoy,cpi_3m_trend)): return {'사분면':'미확정','수혜 자산':[],'근거':'자료 부족','주의':'빈티지 확인 필요'}
    if not all(isfinite(x) for x in (pmi,pmi_3m_delta,cpi_yoy,cpi_3m_trend)) or not 0<=pmi<=100: raise ValueError('invalid inputs')
    g='up' if (pmi>50 and pmi_3m_delta>=0) or (pmi<=50 and pmi_3m_delta>=1.5) else 'down' if pmi_3m_delta<0 else 'uncertain'
    i='up' if cpi_3m_trend>=.2 else 'down' if cpi_3m_trend<=-.2 else 'uncertain'
    label={'up':'↑','down':'↓','uncertain':'미확정'}
    return {'사분면':f'성장 {label[g]} x 인플레 {label[i]}','수혜 자산':list(ASSET_MAP.get((g,i),[])),'근거':f'PMI {pmi}, 변화 {pmi_3m_delta:+g}p; CPI YoY {cpi_yoy}%, 변화 {cpi_3m_trend:+g}%p','주의':'미보정 학파 가설 목록, 수혜 또는 투자성과 보장 아님; 실제 발표 빈티지/기대/전달 경로 확인'}


if __name__=='__main__':
    print(quadrant(53,.8,3.8,.5))
