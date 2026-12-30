# crm-lifecycle — 시장·고객 판단 심화 (2026-12-30)

핵심 질문: 시점과 동의가 맞는 메시지의 실제 추가 가치를 어떻게 측정할까?

기존 직무·발동 조건·참조를 유지하고 필요한 판단에 선택적으로 읽는다.

### 상태 전이 기반 메시지
사용자 상태를 NEW/STARTED/COMPLETED/DORMANT 등 제품 과업으로 정의하고 실제 이벤트의 freshness와 version을 확인. 선택적 활성화 메시지는 STARTED이며 미완료이고 현재 동의가 있으며 frequency cap 이내인 경우만 후보. 완료·수신 거부·계정 삭제·지원 중 민감 상황은 suppression. 예약 당시 동의가 아니라 발송 직전 상태를 다시 확인하고 중복 ID를 통제한다. 중요 계약/보안 안내의 의무는 광고 캠페인과 구분하며 관할 규정 확인.
### 증분성과 비용
가상 발송군 800명 중 96명 완료, holdout 200명 중 20명 완료: 12% vs 10%, 동일 비교 조건에서 발송군의 증분 완료 추정 16명. 메시지 열람자를 분모로 바꾸지 않는다. 800건 × 30원 비용, 증분 완료당 1500원. 실제 통계적 불확실성, 겹치는 캠페인, 반사실 및 시차를 확인한다. 16명은 실제 인과 확인 전 점 추정.
### 피로와 검증
도움 메시지/제품 내 자발적 복귀/무발송을 비교하고 opt-out, 신고, 재문의, 완료와 장기 유지 및 고객 부담을 함께 관측. 실제 전송 전 consent·exit·quiet hours·재시도 모의 테스트 및 최종 수신 확인. 가상 fixture에서 허용되지 않은 발송이 일어나지 않는지만 검증하며 실제 외부 메시지는 전송하지 않는다.

## 근거와 검증 범위
- https://docs.customer.io/messaging/send/workflows/holdout-test/ — Holdout tests. 공개 검색 발췌의 확인 범위: 메시지를 받지 않는 집단의 목표 행동도 같은 관측 기간에서 측정한다.
- 출처 전체 및 과거 사례는 재검증하지 않았다. 위 수치·상황·스토리보드는 가상의 설계 예제이며 실제 캠페인/고객/실물/독립 A/B/C 증거가 아니다.
- [공통 시장·고객 실습](../../../docs/refactoring-plan-v2/staging/examples/market-customer-lab.md), [실행 가능한 계산 검증](../../../docs/refactoring-plan-v2/staging/examples/market_customer_contracts.cjs).

## 2차 판단 반례 실행 (2026-12-30)
노출자만의 40%와 전체 할당 treatment 12%의 차이를 합성 데이터로 검증했다. 발송/노출 여부의 사후 선택은 할당 기준 효과와 다르다. 실제 동의 상태와 전달, 무작위화는 별도. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase2-biz-decisions-20261230/audit.md). 실제 사업 및 독립 A/B/C 검증 대기.
