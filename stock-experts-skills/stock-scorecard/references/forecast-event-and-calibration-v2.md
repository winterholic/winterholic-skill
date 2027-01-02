# 사후채점: 예측의 사건을 고정한다
2026-12-31 · 기존 Tetlock/Brier 앵커 유지(원전 전문 재확인 없음). CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인.
사전 as_of, 고유 ID, 판단 사건/정확한 기간·기준(가격/총수익/benchmark), 관측 데이터, 확률 p(0~1), 무효화 조건과 종료 규칙. '매수후보'의 주관 확신도는 측정 가능한 사건 확률로 명시적으로 대응할 때만 Brier 입력. 50% 미만 예측도 가능. 0.25는 항상 .5를 예측하는 기준선이며 실제 기저율 baseline 별도.
Brier=mean((p-y)^2); 합성 .8에 y=1, .6에 y=0이면 (.04+.36)/2=.20. 미도래/판정 불가/누락/상폐 등 상태와 이유를 기록; 누락을 성공/실패로 변조하거나 제외 비율을 숨기지 않는다. 모든 예측/수정은 append-only, 동일 사건 수정 이력과 중복 표본 구분.
좋은 결과가 실력을, 나쁜 결과가 불운을 단일 사례로 확정하지 않는다. 과정 점수는 체크리스트 준수뿐 아니라 실제 근거와 가정 타당성·비용·권한. 표본 크기/의존/구간별 관측·기저율을 함께 평가. 기존 계산기 전문 수정/운영 ledger/독립 캘리브레이션 미실행.

## v3: 예측 확률, 결과, 평가의 단위
p는 명시한 사건 E가 horizon 내 발생할 확률. 예: p=.2가 상승 사건이고 실제 하락(y=0)이면 높은 품질의 예측일 수 있음. outcome=1의 비율은 사건 발생률이지 0.5를 기준으로 한 directional classification accuracy나 전략 수익률이 아니다. W7에서 오해 유발 출력 키를 수정했다. legacy 함수 hit_rate_by는 호출 호환용 alias이며 event_rate_by와 동일한 사건발생률을 반환한다. `적중률`→`사건발생률`, `실제적중률`→`실제사건발생률` 키 이관 필요. 분류 정확도는 별도 classification_accuracy(records, threshold=...) 함수에 사전 정의 임계값을 제공한다. 판정가능=false는 자동 품질 등급이 없다는 뜻. 0과 1도 유효 확률, 범위 밖/NaN 및 unresolved outcome은 거부. 전체 예측 수·resolved/pending/censored/invalid 및 이유를 별도 집계; event_id와 여러 revision의 평가 정책(최초/마지막/시간가중) 및 동일 사건 중복을 사전 고정한다.
Brier=mean((p−y)^2), binary scaling [0,1]. 항상 .5의 점수 .25는 비교군 하나일 뿐 base rate q의 고정 forecast는 q(1−q)의 기대점수를 가짐. rare event를 항상 낮게 예측해도 높은 classification accuracy가 가능하므로 Brier와 skill score 대비 기준선, class balance, resolution/reliability/uncertainty 분해를 평가. 낮은 Brier가 calibration만 개선됐다는 뜻이 아님. bins는 [0,1]을 겹침/누락 없이 분할, 마지막 구간은 1 포함. n=0은 빈 bin; 적은 n/상관된 사건에서 관측 비율의 불확실성. 동일 훈련 표본에서 확률 calibration과 평가를 반복하지 말고 시간축 및 holdout 분리.
사전 목표·기준·time zone/거래 가능한 가격, 기업행동과 총수익·benchmark, 무효화의 의미(실패 사건 또는 별도 censoring), 기간 종료·판정 기준을 먼저 고정. 단일 결과는 운/실력을 분리하지 못함. 과정 품질은 당시 근거·대안·비용·위험 판단, 실현 성과는 별도; 사건 결과를 사후 바꾸거나 실현 손익과 forecast label을 혼용하지 않는다. 스킬 변경 후 새 cohort로 평가, 수정 이전 결과를 소급 재평가하지 않음. scikit-learn https://scikit-learn.org/stable/modules/calibration.html 및 https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html 공식 검색 발췌 2027-01-01. 합성 Brier .20, p0/1 포함 4건·missing rejection 검증. 실제 forecast ledger/independent calibration 없음.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
