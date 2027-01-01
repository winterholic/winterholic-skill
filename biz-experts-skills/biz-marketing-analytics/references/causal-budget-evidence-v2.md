# 마케팅 측정: 귀속과 인과를 분리
2026-12-31 · 판단 지식
Google Meridian https://developers.google.com/meridian/ 및 https://developers.google.com/meridian/docs/post-modeling/model-fit (검색 발췌): 실험 정보를 MMM 보정에 활용하고 예측 적합도와 인과 추정 목적을 구분. Google Conversion Lift https://support.google.com/google-ads/answer/14102450 (검색 발췌): standard attribution과 incremental conversion 구분.
## 측정 도구
| 질문 | 도구 | 한계 |
|---|---|---|
| 어떤 접점에 배분되는가 | MTA/last click | 관측 누락·선택 편향 |
| 특정 캠페인이 만들었는가 | 랜덤 holdout/geo experiment | 오염·간섭·표본·시간창 |
| 장기 채널 예산의 효과 | MMM+실험 보정 | 공선성·prior·교란·외삽 |
동일 주문 ID/통화/환불·event window·identity·동의와 source grain. 플랫폼별 자기 기여 수치를 그대로 합산하지 않는다. 모델링된 전환과 직접 관측을 분리하고 불확실성을 표시.
## 합성 lift
test 1000명 중 100 전환, control 500명 중 40 전환. test rate 10%, control 8%, rate difference 2%p, 상대 lift 25%, test 규모 기준 증분 20건. 단순 차이 60건은 집단 크기 오류. 비용 200이면 증분 CPA 10(불확실성/조건 제외). 실험 할당·노출·분석 단위, pre-period, SRM·spillover·검정력·기간/중단 규칙. 증분 효과가 0 또는 음수인 경우 CPA는 일반적인 효율 지표로 해석 불가.
## MMM
시간/지역 grain, 계절·프로모션·가격·공급·채널 spend/reach, lag/saturation·prior 및 신뢰 범위. 높은 R²가 인과 타당성을 보장하지 않는다. 실제 실험과 prior의 적용 범위·시기 차이를 확인. 예산 최적화는 관측된 spend 범위와 시나리오/불확실성 내에서만. 실제 모델 fitting/실험 없음.

## v3: 경로 귀속은 회계 배분이다
관측 경로 A→B→A에 대한 위치 기반 배분은 A .8, B .2; first/last/linear도 각각 전체 1을 보존하지만 결과는 다르다. 이는 이미 발생한 전환의 credit 규칙이며 채널 제거의 반사실이 아니다. cross-device identity·광고 동의·추적 손실·lookback window·중복 주문과 환불, offline event의 연결 및 unattributed 별도 집계. 플랫폼별 기여 전환은 동일 주문을 중복 귀속할 수 있어 단순 합산 금지. `attribution.py`는 빈 경로를 거부하고 모든 모델의 반복 채널·singleton 보존을 검증했다. 빈 경로를 direct로 임의 변환하지 않는다.
무작위 배정과 실제 노출, 결과 관측, 분석 대상은 분리. 서로 다른 집단 크기의 예 test 100/1000 vs control 40/500: rate difference .02, test 규모 기준 20건, 비용200이면 조건부 iCPA10. 단순 전환수 차60은 잘못된 비교. 실제 실험에서는 assignment 단위/층화·불균형/결측, noncompliance, geo spillover, 사전 기간과 결과 측정창, 표본·불확실성/중단 규칙을 고려. lift가 0/음수 또는 구간이 0을 포함할 때 iCPA를 안정적인 효율 지표로 해석하지 않는다. MMM은 광고 투자와 자연수요·시즌·가격/공급·프로모션의 공변동, carryover/saturation 및 prior 선택에 의존. 예측력이 좋다고 causal identification이 된 것은 아니고 실험 보정의 대상·시기·조건을 맞춰야 한다. 관측 범위 밖의 budget optimum은 불확실성 표시. Google Ads Conversion Lift 공식 본문 https://support.google.com/google-ads/answer/14102450 및 Meridian https://developers.google.com/meridian/ 검색 발췌(2027-01-02). [실행 사례](../../../docs/refactoring-plan-v3/pilots/marketing-decision-contracts/README.md)는 산술/credit 보존이며 실제 MMM fitting·lift 실험 없음.
