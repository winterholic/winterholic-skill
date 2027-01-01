# 테일리스크: 헤지의 조건부 지급과 총비용
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. Taleb/Spitznagel 원전 전문 미재확인.
정규 가정의 한계, 실제 분포/표본·극단 의존, 유동성/금리/환율/변동성·신용 충격. 모든 수익률이 동일한 power law를 따른다고 단정하지 않는다. 스트레스는 역사 및 가상 경로를 비교하고 발생 확률을 임의 확정하지 않는다.
헤지는 대상·명목·기간·basis·프리미엄·롤 비용·만기/조기 청산·거래 제약. 단순 합성 long put 1단위 행사가 90, 비용 3: 만기 기초 70에서 순 payoff 17, 100에서는 -3(수수료 전). 실제 옵션 매매/권유가 아닌 교육 산술. 비용을 포함하면 헤지가 복리를 높인다는 보장 없음. 현금/국채도 실질구매력·금리·통화 위험이 있음.
+50%,-50%의 곱=.75; 산술평균 0과 복리 차이. 실제 다양한 경로와 장기 carry 비교. 모의 지급 외 실상품/헤지 성능 미검증.

## v3: 지급 함수와 경로
long put의 단순 만기 payoff=max(K−S_T,0)×contract multiplier×quantity, net payoff는 실제 premium·거래비용·통화/정산 및 기타 cash flow 차감. 기초가 100, K90, premium3이면 만기70의 순 지급17, 만기100은 −3(단위당, 비용 전). 이는 포트 전체 낙폭이나 return이 아님. hedge notional/underlying exposure, basis, maturity mismatch, financing, option delta/gamma/vega 및 IV skew·time decay, 조기청산/롤 가격과 실제 유동성, 거래정지와 결제 방식을 검증. 안전자산도 실질 구매력/금리·통화·신용 위험이 있고 장기채와 현금은 서로 다름. inverse/leveraged ETP는 daily reset 경로 및 수수료가 있어 정적 long put과 동일하지 않음.
산술 평균과 실현 복리: +50%,−50%의 wealth factor 1.5×.5=.75, 기간당 geometric return sqrt(.75)−1≈−13.40%. μ−σ²/2 근사는 작은 수익률/변동성의 단순 근사이며 큰 jump·near ruin·nonlinear hedge에서는 exact log returns/경로 평가가 필요. μ·σ만 동일해도 tail shape 및 연속 손실로 drawdown/유동성 위험이 달라질 수 있다. 헤지 비용을 빼고 σ만 줄인 근사는 지급의 timing·covariance·mean 변화와 premium/roll이 모델에 일관된다는 강한 가정. 단순 근사값의 증가만으로 헤지 채택·장기 복리 개선 확정 금지. D=.5의 회복 100%, D=1이면 남은 wealth 0이라 유한 recovery return 없음.
역사적 위기·가상 금리/FX/주식/IV/credit/liquidity 동시 충격을 별도 정의, 가격 경로·현금·margin call과 hedge settlement time, 반복 carry의 비용 및 hedge가 지급되지 않는 실패 경로를 함께 검토. 시장 분포의 꼬리 추정은 작은 표본/threshold 및 regime·극단 의존에 민감. risk mitigation의 목적(최대 낙폭 제한 가설, 유동성 확보, 장기 복리)과 경제적 비용을 구분하며 동일 목적의 비교군. 합성 recovery·invalid reduction 테스트 통과, 실제 옵션 가격·market path·장기 hedging 성과 미실행.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
