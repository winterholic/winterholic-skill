# 결제: 순서 없는 이벤트와 원장의 신뢰성

Stripe Webhooks S09(516,522–536행)는 event 생성 순서대로 전달된다는 보장이 없으며 중복 delivery의 식별과 누락 객체 조회가 필요할 수 있음을 설명한다. Stripe의 계약을 다른 PG에 자동 적용하지 않는다.

## 상태 계약
사용자 화면의 성공, 공급원 조회 결과, 승인/매입/취소·환불/정산, 내부 원장을 분리한다. 승인된 서버의 주문 금액·통화·가격 version, logical attempt 및 provider 거래 ID를 연결. 외부 결과가 불명확하면 임의 실패나 성공으로 판정하지 말고 공식 SDK/공급원 조회와 대사를 이용한다.
동일 event receipt와 실제 업무 처리의 local commit이 분리되면 receipt만 남고 업무가 누락될 수 있다. 가능한 local transaction에서 함께 기록하고, 외부 효과는 별도의 정합 및 복구 계약을 갖춘다. 단순 timestamp 정렬만으로 공급원 상태 전이를 재구성하지 않는다. 부분 환불/수수료/정산 차이, 통화 minor unit과 반올림은 provider별 업무 정책과 정확한 합계로 확인.
## 실물
operational_contracts.py의 SQLite transaction에서 합성 receipt와 ledger 기록을 함께 rollback하고 재실행 후 한 번만 반영되는 것을 검사했다. 단일 thread·한 transaction의 예제이며 실제 동시 소비, 이벤트 인증, 결제·환불·금전 이동, PG sandbox 및 정산은 NOT_RUN. 실제 자금 이동은 명시 승인 없이 하지 않는다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
