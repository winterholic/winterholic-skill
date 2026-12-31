# 포트폴리오: 종목 수보다 공통 위험
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. Markowitz/Kelly 기존 앵커 전문 미재확인.
가중치·순/총 익스포저·레버리지·업종/통화/팩터·기초자산 중복. long-only fully invested 가정 HHI=sum(w²), effective N=1/HHI는 종목 집중 척도일 뿐 독립 위험 개수 아님. short/레버리지에는 gross 기준 등 정의를 별도 명시. 공분산 추정 기간과 상관 변화.
합성 50/50 두 종목, 각각 변동성 20%, 상관 0이면 포트 약 14.14%; 상관 1이면 20%. 스트레스에서 동시 하락·환율·거래정지·유동성·증거금 요구 등 검토. VaR는 특정 가정/기간의 분위수이며 최대손실 보장 아님. ES는 꼬리 평균 추정.
정해진 손실/유동성/노출 제약을 실제 코드 검증과 연결하되 추정치 기반 사이징은 오차를 포함. Kelly는 모형·확률·손익 추정에 민감. 실제 계좌·최적화 성과 미검증.
