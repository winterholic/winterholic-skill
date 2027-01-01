# 섹터: 경기 가설과 구성 종목의 실제 이익
2026-12-31 · FRED [Real-Time Periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html), CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. Stovall/Fidelity 원전 전문 미재확인.
동일 기간/통화/배당 포함 총수익으로 상대성과 비교. 섹터 +5%, 시장 +10%면 상대수익률 (1.05/1.10)-1≈-4.55%, 절대는 양수. 상대성과만으로 자금 유입/유출을 직접 확정할 수 없다. 지수 가중/메가캡 집중·분류 변경/신규편입, ETF NAV와 실제 상품 괴리·비용.
경기 국면의 발표 빈티지와 업종 매출/마진·원자재/금리/환율 민감도 및 이익 수정·밸류에이션. 수익률곡선 가팔라짐의 원인이 단기금리 하락인지 장기금리 상승인지에 따라 달라짐. 선행 개월 수는 학파의 표본 관찰이지 시계 법칙이 아니다.
회전 기준 및 거래비용/낙폭·동일 가중 baseline·국면 오판 사례. 실제 섹터 데이터와 투자 성과 미검증.

## v3: 지수 구성과 상대성과
GICS는 sector/industry group/industry/sub-industry의 계층 분류이며 정기 검토와 기업 변경이 있다. MSCI의 2023 변경 안내는 2023-06-01 index 적용을 명시. 당시 구성·가중·effective date를 보존하지 않고 현재 업종을 역사에 소급하면 당시 회전 신호가 변한다. ETF의 index mandate, tracking difference, distribution/NAV와 market price, currency, expenses 및 leveraged daily-reset의 path 차이를 구별. 동일 가중 vs 시총 가중은 서로 다른 exposure; 상대수익과 절대수익·flow(creation/redemption, 거래량, 순매수)를 별개로 확인. +5% vs +10%이면 상대 wealth ratio −4.55%, 단순 수익률 차이 −5%p. benchmark 선택의 사전 정의와 기간/통화/배당을 통일.
자체 RS proxy=100×현재 상대가격/이동평균; momentum은 현재와 m기간 전 proxy의 point difference. 100과 0은 경계(부호 분류 강제 금지). 이는 proprietary RRG JdK 지표와 동일하지 않음. 길이·window·0 가격 오류를 거부하지만 실제 calendar alignment는 caller가 검증. rounding 전 정렬. 동일한 상대가격이면 경계라는 synthetic 확인. 높은 RS가 절대 상승/실제 자금 유입/미래 수익을 뜻하지 않는다.
macro cycle과 업종의 매출/마진/capital intensity/financing sensitivity를 구분. yield curve steepening은 short yield 하락인지 long yield 상승인지, inflation expectations와 term premium 및 earnings revision·valuation에 따라 달라짐. sector에 포함된 기업의 geographic exposure/commodity sensitivity가 다르다. 실제 발표 vintage로 당시 국면 가설을 만들고 수정·오판 모두 기록, sector rotation의 turnover/비용과 동일 기간 broad index/동일가중 baseline, 고정 parameter OOS. MSCI https://www.msci.com/indexes/index-resources/gics 및 https://app2.msci.com/webapp/index_ann/DocGet?format=html&lang=en&pub_key=9piYXWAaifg%3D 공식 검색 발췌 2027-01-01. 실제 분류 이력·섹터 가격·성과 미실행.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
