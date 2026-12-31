"""딥밸류 계산기 — NCAV·NNWC·Graham Number·안전마진.
금액은 동일 단위·동일 지분 범위로 입력. 선별 기준과 가치 추정은 별개다.
"""
from math import isfinite


def ncav(current_assets, total_liabilities):
    """단순 장부 NCAV. 실제 보통주 회수액이 아니다."""
    return current_assets - total_liabilities


def nnwc(cash, receivables, inventory, total_liabilities,
         w_cash=1.0, w_recv=0.75, w_inv=0.5):
    """회수율 가정에 따른 단순 NNWC; 실제 회수율은 별도 검증."""
    return cash * w_cash + receivables * w_recv + inventory * w_inv - total_liabilities


def graham_number(eps, bvps):
    """Graham Number = sqrt(22.5 x EPS x BVPS); 양수만 유효."""
    if not all(isfinite(x) and x > 0 for x in (eps, bvps)):
        return None
    return (22.5 * eps * bvps) ** 0.5


def mos(intrinsic, price):
    """(가치 - 가격) / 가치. 양수 가치·비음수 가격이 아니면 None."""
    if intrinsic is None or price is None:
        return None
    if not isfinite(intrinsic) or not isfinite(price) or intrinsic <= 0 or price < 0:
        return None
    return (intrinsic - price) / intrinsic


def netnet_screen(market_cap, current_assets, total_liabilities, *, recovery_value=None):
    """장부 NCAV 스크린, cutoff 여유, 회수액 MOS를 독립 반환.

    recovery_value는 추가 비용/우선청구권을 반영한 보통주 회수 추정액.
    생략하면 실제 회수액 기준 MOS는 판정 불가(None).
    """
    if not all(isfinite(x) and x >= 0 for x in (market_cap, current_assets, total_liabilities)):
        raise ValueError("시총·유동자산·총부채는 유한한 비음수 금액이어야 한다")
    v = ncav(current_assets, total_liabilities)
    threshold = v * 2 / 3
    def pct(value):
        result = mos(value, market_cap)
        return None if result is None else round(result * 100, 1)
    return {
        "NCAV": v,
        "기준(2/3 NCAV)": round(threshold, 1),
        "net-net": v > 0 and market_cap < threshold,
        "NCAV proxy MOS%": pct(v),
        "cutoff 대비 할인율%": pct(threshold),
        "회수 추정액 기준 MOS%": pct(recovery_value),
    }


if __name__ == "__main__":
    print("== 데모: (가상) A기업, 단위 억원 ==")
    print("net-net:", netnet_screen(market_cap=800, current_assets=2000, total_liabilities=800))
    print("NNWC:", nnwc(cash=500, receivables=600, inventory=600, total_liabilities=800), "억원")
    gn = graham_number(eps=900, bvps=9500)
    print("Graham Number:", round(gn, 0), "원 | 주가 12,000 대비 MOS:", round(mos(gn, 12000) * 100, 1), "%")
