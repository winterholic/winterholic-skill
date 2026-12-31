# 사후채점: 예측의 사건을 고정한다
2026-12-31 · 기존 Tetlock/Brier 앵커 유지(원전 전문 재확인 없음). CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인.
사전 as_of, 고유 ID, 판단 사건/정확한 기간·기준(가격/총수익/benchmark), 관측 데이터, 확률 p(0~1), 무효화 조건과 종료 규칙. '매수후보'의 주관 확신도는 측정 가능한 사건 확률로 명시적으로 대응할 때만 Brier 입력. 50% 미만 예측도 가능. 0.25는 항상 .5를 예측하는 기준선이며 실제 기저율 baseline 별도.
Brier=mean((p-y)^2); 합성 .8에 y=1, .6에 y=0이면 (.04+.36)/2=.20. 미도래/판정 불가/누락/상폐 등 상태와 이유를 기록; 누락을 성공/실패로 변조하거나 제외 비율을 숨기지 않는다. 모든 예측/수정은 append-only, 동일 사건 수정 이력과 중복 표본 구분.
좋은 결과가 실력을, 나쁜 결과가 불운을 단일 사례로 확정하지 않는다. 과정 점수는 체크리스트 준수뿐 아니라 실제 근거와 가정 타당성·비용·권한. 표본 크기/의존/구간별 관측·기저율을 함께 평가. 기존 계산기 전문 수정/운영 ledger/독립 캘리브레이션 미실행.
