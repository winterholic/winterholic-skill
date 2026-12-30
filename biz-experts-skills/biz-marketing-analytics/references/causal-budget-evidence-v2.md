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
