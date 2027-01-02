# 팩터: 정의와 투자 가능한 수익률
2026-12-31 · Kenneth French [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. 데이터 제작 방식·수정·빈티지 차이 존재.
팩터 수익률과 개별 종목 점수는 별개. 모집단·시총/유동성·회계 공개일·정렬 breakpoint·가중·보유/리밸런싱·결측과 상폐·기업행동 정의. RMW의 operating profitability 정의와 영업이익률 proxy를 구분. 위험 프리미엄의 과거 추정과 미래 실현은 다르며 CAPM/다중팩터 설명력은 표본별 확인.
횡단면 표준화, 업종/규모 neutralization, 극단값 처리의 의도·정보 손실. 동일 원천의 팩터 중복과 회귀 공선성, 추정 IC의 불확실성. 합성 gross alpha 2%, turnover 비용 1.4%, 추가 비용 .3%면 단순 net .3%. turnover 정의와 단위 명시.
시점별 유니버스와 실제 거래가능 시점, walk-forward/untouched holdout, 비교군·여러 가설 탐색 기록. 위험/비용/수용량과 표본 외 불확실성. 실제 팩터 성과 미검증.

## v3: 팩터 제작 계약과 회귀
French Data Library의 미국 size×book-to-market 6 portfolios는 매년 6월 말 NYSE 시총 median과 BE/ME 30/70 percentile을 breakpoint로 사용. BE는 t−1 fiscal-year end, ME는 t−1 12월, 7월 t~6월 t+1 보유. 이는 구체적 연구 정의이지 모든 주식의 B/M 표준화 방법이 아님. positive BE 조건, 거래소·편입·상폐, 실제 당시 공시 수리 시점과 revision, 동일 통화/단위 및 데이터 공급자 변경을 고정한다. French의 OP/INV도 기업별 proxy 및 업종 차이를 명시. 이미 제공된 팩터 수익률을 현재 기업의 점수와 혼동하지 않는다.
회귀 y=R_p−R_f, X의 시장 초과수익/팩터 포트 수익률은 같은 기간과 단위. alpha는 절편, residual은 각 시점의 오차. 월간 절편×12는 산술 환산이며 실현 복리와 다름. intercept 포함 n>k, 동일 날짜 정렬, 공선성/수치 조건 확인. 기존 normal equations 직접 역행렬 대신 재직교화 QR을 적용했으나 순위/오차 tolerance는 휴리스틱. 동분산·독립 오차의 t와 HAC/cluster/serial correlation, 모형 누락 및 multiple tests를 구분한다. 통계적 유의성은 경제적 비용 차감 후 지속 가능한 실력의 증명이 아니며, non-significant도 alpha=0 확정 아님.
IC는 시점별 횡단면 feature와 이후 수익률의 순위/선형 상관 정의. 평균 IC가 양수여도 regime·표본 의존·turnover와 capacity를 고려. 가중치 합의 절대값 정규화는 최적 risk allocation이 아님. 0 IC 합이면 None, 중복 팩터의 covariance와 signed exposure 별도. 훈련 구간에서 추정/fit하고 OOS 및 untouched holdout 평가. gross 2%에서 동일 기간 비용 1.4%와 .3%라면 단순 net .3%라는 산술일 뿐 비용 모델 검증 아님.
원전 https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html construction 직접 확인, OP/INV 관련 검색 발췌(2027-01-01). OLS known coefficients/collinear/zero IC 검사 통과. noisy multiple regression, HAC, actual historical return·PIT 재구축 미검증.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).

## W7 정본 충돌 교정
W7: [Kenneth French 데이터 라이브러리 5-factor construction](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/Data_Library/f-f_5_factors_2x3.html) 확인. SMB/HML/RMW/CMA는 명시된 포트폴리오 수익률 차이로 구성되며 지역·시점·통화·universe가 달라지면 다른 팩터. 회귀 절편은 해당 모형의 조건부 설명 잔차 평균; t-stat 비유의는 α=0의 증명도 모든 수익이 팩터 노출에서 왔다는 증명도 아님. 비용 차감 수익률과 위험조정 α는 별도.
