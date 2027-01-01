# 통계: 계산값과 추론의 범위를 구분
기존 통계 원전 앵커 유지(이번 전문 미열람).
## 표본
estimand(무엇을 추정), sample frame, 독립성·대표성·누락·측정오차. 평균의 표준오차 s/sqrt(n)은 독립 동일분포 근사 조건; clustered/time series에서는 단순 적용 금지. confidence interval의 반복 표본 coverage와 특정 모수의 확률 구별. 작은 표본/비대칭/희귀 사건은 적절한 구간과 가정.
## 비교
기준율, effect size·실질 의미, 사전 가설과 다중 비교·중간 확인. p-value는 귀무가설이 참일 확률이 아님. 상관과 인과, confounding/selection. 예: +2%p(10→12%)와 상대 +20%를 구별. 시뮬레이션은 가정의 결과이지 경험 데이터 대체 아님; seed/수렴/오차를 기록.
## 수치
정확한 단위, overflow/cancellation, float 비교는 절대/상대 오차, 확률 합과 극한 사례. 몬테카를로와 해석적 값의 독립 비교. fixture는 deterministic 합성 통계만 검증.

## v3 판단 보강 — 비율의 불확실성 및 표본 단위
[NIST binomial proportion confidence intervals](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm). 독립 Bernoulli 표본의 정규 근사 구간은 희귀 사건, 작은 표본, 0/100% 근처에서 부적절할 수 있다. Wilson score interval 또는 조건에 맞는 exact interval을 선택한다. 0/20 실패도 위험이 0이라는 증거가 아니다(95% 양측 Wilson 상한 약 16.1%). n=0은 0%가 아니라 추정 불가. 단일 비율 구간과 두 집단 차이의 구간/검정은 별도이며 두 개의 오차 폭을 단순 비교해 유의성을 판정하지 않는다. 사용자 반복 방문처럼 관측이 군집화되면 실험 배정 단위와 분석 단위를 일치시키고 군집 의존성을 반영한다. 관측 누락과 의도한 표본 frame의 차이를 구분한다.
실행 근거: Python fixture에서 0/20·20/20 대칭, 상한 0.161125..., n=0 거부 확인. 단일 비율 계산 검증이며 coverage simulation이나 인과 추론 검증은 아님.
