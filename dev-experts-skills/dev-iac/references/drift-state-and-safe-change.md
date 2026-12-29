# Drift와 state의 안전한 관리
[Terraform drift](https://developer.hashicorp.com/terraform/tutorials/state/resource-drift), [plan](https://developer.hashicorp.com/terraform/cli/commands/plan): configuration, state, 실제 resource의 세 요소를 구분. refresh-only는 실제 관측을 state에 반영하는 변경을 검토하는 방식이지 원하는 설정으로 infrastructure를 고치는 계획이 아니다. plan은 apply 자체가 아니며 승인 후 환경이 변할 수도 있다. provider/version/backend/workspace/account/region과 plan 생성 시점을 고정.
## 변경 의미
create/update/replace/delete·data-bearing resource 여부, dependency·downtime, unknown values, lifecycle의 제약 및 state migration. rename/move/import는 실제 object identity와 mapping 검토. state를 손으로 고치기보다 공식 지원 작업과 backup/lock/권한을 사용. 긴급 수동 완화가 필요한 경우 변경 기록 및 code/state reconciliation. 운영 apply나 destructive 변경은 명시 권한 없이 실행하지 않는다.
[민감 데이터](https://developer.hashicorp.com/terraform/language/manage-sensitive-data): sensitive 표시가 state/plan의 비밀 제거를 보장하지 않는다. 실제 provider가 지원하는 ephemeral/write-only 등의 적용 범위 확인. plan/state 접근 통제 및 안전한 redaction.
## 검증
격리된 fixture에서 plan diff, 의도치 않은 replace/delete, drift 및 두 번째 실행의 no-op, 변경 승인과 실제 artifact/환경 연결. Ansible check mode는 모든 module의 실제 결과를 보장하지 않는다. 이번 합성 변경 분류는 provider 실행이나 실제 apply 안전성 증거 아님.
