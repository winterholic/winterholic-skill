# IaC: 선언·실제 리소스·상태를 대조한다
2026-12-31 · 전문 판단
Terraform 공식 [State](https://developer.hashicorp.com/terraform/language/state), [Locking](https://developer.hashicorp.com/terraform/language/state/locking), [Backends](https://developer.hashicorp.com/terraform/language/state/backends) 검색 발췌 확인. locking은 backend 지원에 의존하며 state에는 민감 정보가 포함될 수 있다.
## 계약
코드/변수/provider lockfile/version, 대상 account/region/workspace, state의 권위·접근 제한·암호화·backup, 실제 resource ID. plan은 특정 관측/입력에 대한 변경 예측이며 apply 이후 상태를 보장하지 않는다. state drift·동시 변경·시간차로 계획이 달라질 수 있다. 생성/갱신/교체/삭제를 분리하고 삭제/재생성의 업무 영향, data migration, 복구 경로 검토.
## 운영
동시 state 쓰기 방지, lock 소유자 및 실패 원인 확인. lock 해제나 state 수동 변경을 편의로 수행하지 않는다. 모듈 경계와 provider version pinning, import/moved 등의 실제 지원 버전 확인. 운영 긴급 변경은 허가된 경우 최소 조치 후 코드/state와 재조정. Ansible의 check mode가 모든 task의 실제 실행을 예측하는 것은 아님.
## 검증
격리 workspace에서 validate/plan, 실제 적용 후 관측 및 재적용 no-change, drift/부분 실패/rollback. wave11의 local artifact manifest는 Terraform/Ansible 실행 검증이 아니다. 실제 계정/원격 state 변경 없음.
