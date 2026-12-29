# IaC: state와 실제 객체를 보호하는 변경 계약
Terraform lifecycle reference S04(237–240행)는 prevent_destroy가 설정에 존재할 때 destroy 계획을 거절하지만 해당 리소스의 설정을 제거하면 보호하지 못한다고 설명한다. 이것을 데이터 보존 보장으로 사용하지 않는다.

## 검토 단위
configuration(원하는 상태), state(객체 mapping), 실제 resource를 구분. rename/refactor와 실제 교체를 혼동하지 않도록 plan의 action, identity, dependencies와 unknown values를 검토. state backend/workspace/account/region/provider version 및 plan 시점을 기록. plan 이후 실제 인프라가 바뀌면 오래된 계획의 가정이 무효화될 수 있다.
예: DB의 모듈 주소를 바꾸면 mapping이 달라져 기존 객체와 새 객체가 create/delete로 표현될 수 있다. 공식 state migration 기능과 객체 식별을 검토하며, state에서 제거하는 동작과 실제 삭제를 구분. lifecycle 규칙·클라우드의 deletion protection·권한 제한·독립 복구 및 실제 plan 검토를 함께 설계. 운영 apply는 승인된 범위만 실행.
emergency 변경이 합리적인 경우 기록/owner/reconciliation을 남긴다. sensitive 표시를 plan/state에서 값이 사라지는 것으로 이해하지 않는다. 원격 state의 암호화/접근/lock/backup 및 실제 backend 지원을 확인.

## 검증
Terraform/Ansible provider 실행 없음. 격리 fixture에서 create→no-op, rename/move, remove, state drift, 계획과 승인 대상 identity 및 protected resource 삭제 탐지 검증을 수행할 것. 실제 운영 삭제/상태 조작 미실행. 기존 100% code 경유 규칙의 예외는 비상 조치와 복구 계획이 있는 경우다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
