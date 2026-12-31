# 장중 분석: 관측 해상도가 체결을 결정하지 않는다
2026-12-31 · SEC [Order Types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders), CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인.
OHLC는 봉 내부 순서를 복원하지 못한다. 합성 봉 O100/H108/L94/C104에서 stop 95와 target 107을 모두 통과해도 무엇이 먼저인지 모름; 상세 데이터 또는 불리한/유리한 경계 시나리오, 미확인 처리. 호가/틱·세션·수수료·세금·슬리피지·부분체결·거절 포함. 캔들 모양으로 특정 기관의 실제 주문 의도 단정 금지.
손익분기 승률=(손실폭+왕복 비용)/(이익폭+손실폭), 일정한 손익/비용 가정. 가상 +2/-1, 비용 .2이면 40%, 추정 승률의 표본 불확실성 별도. 실현손익/기대값/최대손실 구분. 실제 주문/시장 replay 미검증.
