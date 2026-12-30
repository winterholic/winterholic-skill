# marketing-analytics — 시장·고객 판단 심화 (2026-12-30)

핵심 질문: 관측 기여와 인과 효과를 분리해 예산 결정을 내리려면?

기존 직무·발동 조건·참조를 유지하고 필요한 판단에 선택적으로 읽는다.

### 질문에 맞는 방법
어트리뷰션은 관측된 접점에 기여를 배분하는 규칙이다. MMM은 집계 데이터·모형·외부 요인·충분한 변동에 의존하며 채널 공선성에 민감. 무작위 holdout 또는 적절한 geo 실험은 반사실 추정에 더 직접적이지만 interference, 표본, 기간, 구현 오류, 개인정보 및 비용이 있다. 셋을 하나의 진실로 합치지 말고 서로 다른 가정을 대조한다.
### 계산과 불확실성
가상 treatment 1000명/70회 unique 전환, control 500명/25명: 7% vs 5%, 2%p, 상대 lift 40%, treatment 규모 환산 증분 20명. 비용 20만원이면 iCPA 1만원. 플랫폼 보고 전환 80명이면 attributed CPA 2500원과 다르다. 독립 이항 근사의 차이 표준오차 sqrt(.07*.93/1000+.05*.95/500)≈1.265%p, 단순 95% 구간은 약 -0.48~4.48%p로 0 포함. 실제 실험 설계/클러스터/반복 검정/누락에 따라 달라지므로 이 산술은 확정적 효과 증거가 아니다.
### 보고·검증
배정, 실제 노출, 동일 conversion window, 시차, ID 중복, refund, 동의·모델링된 관측을 점검. 예상 배정비와 실제 비율의 불일치 원인을 조사하고 의도한 분석 단위를 유지한다. 0 이하 또는 불확실 증분이면 iCPA로 무리하게 채널 순위를 매기지 않는다. 예산 조정은 비용, 기여이익, 신뢰구간 및 다음 실험의 정보 가치로 판단한다.

## 근거와 검증 범위
- https://support.google.com/google-ads/answer/14102450?hl=en — Understand your Conversion Lift measurement data. 공개 검색 발췌의 확인 범위: 증분 전환과 일반 어트리뷰션 전환을 구분하고 증분 CPA 계산을 설명한다.
- 출처 전체 및 과거 사례는 재검증하지 않았다. 위 수치·상황·스토리보드는 가상의 설계 예제이며 실제 캠페인/고객/실물/독립 A/B/C 증거가 아니다.
- [공통 시장·고객 실습](../../../docs/refactoring-plan-v2/staging/examples/market-customer-lab.md), [실행 가능한 계산 검증](../../../docs/refactoring-plan-v2/staging/examples/market_customer_contracts.cjs).

## 2차 판단 반례 실행 (2026-12-30)
96/800과 20/200을 비교해 정규화 증분 16건을 산출했다. 원시 건수 차이 76과 다르며 가상 추정 구간은 0을 포함한다. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase2-biz-decisions-20261230/audit.md). 실제 사업 및 독립 A/B/C 검증 대기.
