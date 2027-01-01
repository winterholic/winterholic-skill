# 포트폴리오: 종목 수보다 공통 위험
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. Markowitz/Kelly 기존 앵커 전문 미재확인.
가중치·순/총 익스포저·레버리지·업종/통화/팩터·기초자산 중복. long-only fully invested 가정 HHI=sum(w²), effective N=1/HHI는 종목 집중 척도일 뿐 독립 위험 개수 아님. short/레버리지에는 gross 기준 등 정의를 별도 명시. 공분산 추정 기간과 상관 변화.
합성 50/50 두 종목, 각각 변동성 20%, 상관 0이면 포트 약 14.14%; 상관 1이면 20%. 스트레스에서 동시 하락·환율·거래정지·유동성·증거금 요구 등 검토. VaR는 특정 가정/기간의 분위수이며 최대손실 보장 아님. ES는 꼬리 평균 추정.
정해진 손실/유동성/노출 제약을 실제 코드 검증과 연결하되 추정치 기반 사이징은 오차를 포함. Kelly는 모형·확률·손익 추정에 민감. 실제 계좌·최적화 성과 미검증.

## v3: 노출과 위험 분포
단일 종목 weight는 NAV 분모, gross=sum(abs(exposure))/NAV, net=sum(exposure)/NAV. derivatives의 계약 notional과 delta-equivalent, option gamma/vega 및 collateral/margin은 별도. 예: long 150/short 100/NAV100이면 net .5, gross 2.5; 방향 중립이라는 이름만으로 liquidity/correlation/tail 위험이 작지 않다. 펀드/ETF look-through 및 겹치는 underlying, currency/sector/factor exposure, 현금과 차입·증거금·담보. HHI의 effective N은 long-only 정규화에 대한 집중 척도이며 independent bets 아님. covariance Σ와 weight w에서 variance=wᵀΣw; risk contribution to volatility=w_i(Σw)_i/σ_p. short/hedge의 음의 기여도 가능. risk parity와 capital parity는 다르며 covariance 추정 안정성, constraints/transaction costs·liquidity를 검증.
정규 signed loss L=−V R, R~N(μ,σ²)에서 VaR_c=−V(μ+σΦ⁻¹(1−c)), ES_c=−V(μ−σφ(Φ⁻¹(1−c))/(1−c)). σ=0, μ=.1, V100의 VaR −10은 가정상 확정 이익이지 위험 오류/손실 음수 금지라는 뜻 아님. loss sign과 currency/time basis, net P&L vs return, cash flows 명시. 정규 가정은 fat tails를 놓칠 수 있지만 분포에 따라 VaR 과대도 가능. ES>=VaR가 해당 정의에서 성립; empirical ES는 이산 경계의 확률질량/표본 부족, extreme dependence 및 tail sample uncertainty를 반영. actual exceptions backtest와 severity, stressed revaluation, margin/liquidity/option nonlinear payoff, FX와 correlated shocks를 포함. 독립 동일 분포 등의 가정 없이 sqrt(time) scaling 금지.
Kelly (μ−rf)/σ²는 특정 diffusion/작은 return 등 모형의 근사적 log growth 해이며 mean/variance/시계 일치 필요. binary odds b·p 공식은 해당 payoff가 반복된다는 가정; 음수 f와 높은 leverage가 실제 권장 비중이 아님. fractional Kelly의 단순 비례는 추정오차·거래/대차·실제 파산 가능·현금 제약을 해결하지 않는다. risk limit는 미래 최대 손실 보장 아님. realized vol이 0/미확정이면 target ratio를 계산하지 않는다. 실제 데이터가 없으면 비중 최적화를 했다고 주장하지 않음. synthetic signed normal VaR/ES 및 invalid Kelly/vol tests 통과. 실제 포트 최적화·HAC/market stress/계좌 검증은 미실행.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
