# growth-marketing — 시장·고객 판단 심화 (2026-12-30)

핵심 질문: 성장 실험의 실패 이유와 재투자 조건을 어떻게 구별할까?

기존 직무·발동 조건·참조를 유지하고 필요한 판단에 선택적으로 읽는다.

### 병목 진단
획득→첫 유효 방문→핵심 과업→반복 가치→수익/추천을 제품에 맞게 연결. 전환율이 낮으면 의도하지 않은 방문자, 약속과 landing 불일치, 기능 실패, 가치 부족, 측정 오류를 분리. 검색 유입을 늘리는 가설과 첫 결과물 품질 개선, 파트너 도입의 가설을 비교한다. 유입을 무조건 차단할 필요는 없으나 학습 실험과 검증된 확장은 다른 예산으로 관리.
### 실험 카드
hypothesis/eligible cohort/assignment unit/primary metric/guardrail/minimum decision-worthy effect/기간/중단/비용을 명시. 예: 소재 A와 B의 실제 유효 방문당 첫 완료를 비교하되 노출을 못 본 집단을 임의 제외하지 않는다. 노출 전후 지표나 채널 간 차이가 인과를 보장하지 않는다. 유료 확장은 증분 기여, 회수 시점, marginal cost와 지원·품질 용량에 연결.
### 합성 반례
가상 A 방문 1000→완료 100→반복 40. B 1500→완료 120→반복 30. 유입과 완료 건수는 증가했지만 반복 사용자 수와 완료→반복 비율은 악화(40%→25%). 관측 기간·cohort maturity가 같은지 확인 후 다음 실험을 선택. 변화 원인은 미확인. 가입만 늘리는 기만적 소재나 강제 추천 금지. fixture는 계산과 의사결정 반례만 점검.

## 근거와 검증 범위
- https://support.google.com/google-ads/answer/12003020?hl=en — About Conversion Lift. 공개 검색 발췌의 확인 범위: 노출군과 대조군을 사용해 광고로 증가한 전환을 추정하는 실험을 설명한다.
- 출처 전체 및 과거 사례는 재검증하지 않았다. 위 수치·상황·스토리보드는 가상의 설계 예제이며 실제 캠페인/고객/실물/독립 A/B/C 증거가 아니다.
- [공통 시장·고객 실습](../../../docs/refactoring-plan-v2/staging/examples/market-customer-lab.md), [실행 가능한 계산 검증](../../../docs/refactoring-plan-v2/staging/examples/market_customer_contracts.cjs).

## 2차 판단 반례 실행 (2026-12-30)
가상 캠페인의 attribution 기반 기여 +91,200과 증분 기여 -4,800을 비교했다. lift의 불확실성은 0을 포함하며 실제 캠페인 성과를 주장하지 않는다. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase2-biz-decisions-20261230/audit.md). 실제 사업 및 독립 A/B/C 검증 대기.
