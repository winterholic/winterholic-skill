# IaC: 선언·실제 리소스·상태를 대조한다
2026-12-31 · 전문 판단
Terraform 공식 [State](https://developer.hashicorp.com/terraform/language/state), [Locking](https://developer.hashicorp.com/terraform/language/state/locking), [Backends](https://developer.hashicorp.com/terraform/language/state/backends) 검색 발췌 확인. locking은 backend 지원에 의존하며 state에는 민감 정보가 포함될 수 있다.
## 계약
코드/변수/provider lockfile/version, 대상 account/region/workspace, state의 권위·접근 제한·암호화·backup, 실제 resource ID. plan은 특정 관측/입력에 대한 변경 예측이며 apply 이후 상태를 보장하지 않는다. state drift·동시 변경·시간차로 계획이 달라질 수 있다. 생성/갱신/교체/삭제를 분리하고 삭제/재생성의 업무 영향, data migration, 복구 경로 검토.
## 운영
동시 state 쓰기 방지, lock 소유자 및 실패 원인 확인. lock 해제나 state 수동 변경을 편의로 수행하지 않는다. 모듈 경계와 provider version pinning, import/moved 등의 실제 지원 버전 확인. 운영 긴급 변경은 허가된 경우 최소 조치 후 코드/state와 재조정. Ansible의 check mode가 모든 task의 실제 실행을 예측하는 것은 아님.
## 검증
격리 workspace에서 validate/plan, 실제 적용 후 관측 및 재적용 no-change, drift/부분 실패/rollback. wave11의 local artifact manifest는 Terraform/Ansible 실행 검증이 아니다. 실제 계정/원격 state 변경 없음.

## v3 판단 — 승인한 변경과 실제 apply가 같아야 한다
[Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan), [lifecycle](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle), [locking](https://developer.hashicorp.com/terraform/language/state/locking). reviewed saved plan을 실제 apply의 입력으로 연결하되 account/region/workspace/provider lockfile와 최신 state 및 drift를 확인한다. plan 파일에 민감 값이 남을 수 있으므로 공개 artifact/로그에 노출하지 않는다. lock은 지원 backend의 state 동시 쓰기 제어이지 외부에서 리소스를 변경하지 못하게 막는 것은 아니다. 실패 lock 해제는 소유자와 실제 실행 종료 확인 후 승인된 경로에서만.
prevent_destroy는 설정이 남아 있는 동안 destroy plan을 막는 보호이며 resource 구성을 제거하는 경우에는 단독 보장이 아니다. DB 교체/삭제는 실제 서비스 deletion protection, 복구 가능한 백업, 이행·복원 및 권한 정책을 함께 검토. partial apply 후 기존 plan을 무조건 재사용하지 않고 실제 상태를 재관측·재계획한다.
로컬 artifact digest 검사 통과. Terraform/Ansible 및 원격 state/account apply NOT_RUN.
