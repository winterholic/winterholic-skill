# stock-statarb — 정량·시장 구조 심화

2026-12-30. 기존 학파·책임·시장상품 게이트·발동 조건 유지. 모든 수치는 합성 교육 사례로 실제 거래/수익 증거가 아니다.

### 페어 선택과 검정의 분리
가격 수준의 상관과 수익률 상관, 공적분은 서로 다르다. 로그/가격, 통화, 기업행동, 비동시거래/결측, 동일 거래 가능 세션을 맞춘 뒤 가정된 적분 차수와 검정 모형(상수·추세·lag)을 기록. statsmodels coint의 귀무가설은 공적분 없음이며 전제와 거의 완전 공선성의 수치 불안정성을 확인. p값이 낮아도 미래 수렴 보장은 없다.
가상 추정 스프레드 A−1.2B, A=100 B=80 → 잔차 4(절편 0). 학습 구간 평균 1, 표준편차 2이면 z=1.5. 평가 구간의 미래 평균/표준편차로 재표준화하지 않는다. AR(1) 잔차 계수 .8의 반감기 ln(.5)/ln(.8)≈3.11 관측 단위; 계수가 0 이하 또는 1 이상이면 이 단순 반감기 해석을 강제하지 않는다.
### 경제성과 위험
모형·페어 선택·검정·평가 기간을 분리하고 잔차 구조 변화, 양쪽 비용·차입/리콜·자금 조달, 거래 정지, hedge ratio 변화와 달러/베타 노출 차이를 확인. 수렴 가능성이 있다고 실제 순수익으로 이어지지 않는다. statsmodels 함수를 실행하거나 실데이터로 검정하지 않았다.

## 근거와 검증 범위
https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html — SEARCH_EXCERPT_ONLY: Engle-Granger 공적분 검정의 귀무가설·I(1) 전제·수치 한계. 공개 검색 발췌 범위 확인. 원문 전체·연구 재현 및 현행 시장 전체 규칙 검증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/stock_quant_market_contracts.cjs), [공통 연구 과제](../../../docs/refactoring-plan-v2/staging/examples/stock-research-lab.md). 실제 시장 데이터·독립 전문가·A/B/C 미검증.
