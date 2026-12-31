# 금융 ML: 시점에 맞는 정보와 독립 검증
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. López de Prado 원전 전문 미재확인.
feature 관측/공개/수집/실제 가용 시각, revision 및 label 시작/종료. 공개 후에도 가공/주문 지연 반영. 대안 데이터의 사용·재배포 권리와 대표성, 표본 선택·커버리지 변화. 개인정보/미공개 중요정보 사용 금지.
시간 분리와 겹치는 label 제거, 전처리/feature selection/튜닝은 훈련 구간 안에서, 최종 holdout 재사용 금지. CPCV/embargo는 모든 누수나 overfit을 제거하지 않는다. triple barrier는 동일 OHLC 봉에 두 장벽이 걸리면 순서 미확인. 거래 비용/미체결/시장 변화 반영, simple baseline 및 trial 기록, accuracy/F1과 경제적 성과 분리.
합성 train label [1,5], test [4,8] 겹침 → 제외; [1,3]은 시간 중첩 없음(다른 누수는 별도). 실제 모델·수익률·대안데이터 수집 미실행.
