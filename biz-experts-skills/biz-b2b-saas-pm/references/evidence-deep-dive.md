# b2b-saas-pm — 제품 판단 심화 (2026-12-30)

핵심 질문: 조직 도입의 실제 가치와 계약 매출의 괴리를 어떻게 관리할까?

기존 역할/진입점/참조 문서를 보존하고 본 문서는 필요한 판단에 선택적으로 읽는다. 다른 직군의 책임을 대체하지 않는다.

### 조직 내 역할별 가치 교환
구매 담당자는 ROI와 계약 위험, champion은 팀 내 설득과 빠른 pilot, 현업은 일상 업무/수정/속도, 관리자는 권한·감사·데이터 회수, 보안/IT는 통합과 운용 책임. 같은 사람일 수도 있지만 하나의 의견으로 모든 역할을 대표시키지 않는다. 구매 계약→접근 가능→첫 과업→팀 반복→갱신을 서로 다른 상태로 추적.
### 맞춤 요구 선택
고객 한 곳이 특정 승인 양식을 원할 때 하드코딩, 구성 가능한 공통 승인 계약, 외부 통합, 수동 지원, 거절을 비교. 계약 매출만 아니라 코드 유지·업그레이드·다른 고객 UX·지원 업무·유지 책임을 비용으로 계산한다. 분리 가능한 커스텀 확장은 공통 제품 정책을 훼손하지 않을 때만.
### 고객/매출의 이중 진단
합성 기존 MRR 100, 확장 30, 축소 5, 이탈 10 → NRR 115%, GRR 85%. 신규 고객 MRR은 제외. NRR이 100%를 넘더라도 고객 이탈과 실제 사용 저하를 조사해야 한다. 가격 인상/seat 증가로 인한 성장과 과업 가치 개선을 동일시하지 않는다.
pilot에는 실제 팀 업무 성공·도입 기간·데이터 이전·사용자별 도움·관리자 과업을 포함. seat 수나 서명 계약을 activation으로 세지 말고 갱신 가능성은 별도의 가설로 남긴다. 실제 기업 시스템/계약 자료 없이는 ROI를 보증하지 않는다.

## 근거 범위와 실제 검증
- https://stripe.com/resources/more/net-revenue-retention — NRR vs GRR and example of price increase with customer loss. 확인된 공개 검색 발췌 범위: 기존 고객 매출 유지율은 고객 수 유지와 다르고 확장 매출이 이탈을 가릴 수 있다. 전체 원문이나 다른 주장을 확인한 것으로 보지 않는다.
- 위 판단·계산·대조는 합성 사례/설계 제안. 실제 고객 연구, 배포, 성과, 독립 A/B/C는 미실행.
- [공통 비교 사례](../../../docs/refactoring-plan-v2/staging/examples/product-decision-lab.md) 및 [정량 합성 검증](../../../docs/refactoring-plan-v2/staging/examples/product_decision_contracts.cjs)을 필요 시 사용한다.

## 2차 판단 반례 실행 (2026-12-30)
고객별 opening/closing MRR bridge에서 expansion 10, contraction 10, churn 10, new 40을 정합 확인했다. 신규·재활성 및 기존 cohort 구분은 별도 정책으로 정의한다. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase2-biz-decisions-20261230/audit.md). 실제 사업 및 독립 A/B/C 검증 대기.
