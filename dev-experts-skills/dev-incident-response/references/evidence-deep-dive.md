# 장애 대응: 변경 책임·검증·종료 조건
Google SRE Managing Incidents S10(89–107행)는 지휘/운영/소통/계획 역할, live state document, 명확한 인계와 변경 담당 일원화를 설명한다. 소규모 팀도 역할을 한 사람이 겸임할 수 있으며, 승인되지 않은 변경을 여럿 동시에 적용하지 않도록 기록한다.

## 대응의 계약
impact와 evidence를 분리. 최근 배포와 장애 시각이 일치해도 인과 확정은 아니다. rollback·feature disable·traffic shift·queue pause의 기대 효과, 데이터/외부 효과 위험, 관찰 신호와 중단 조건을 기록하고 필요한 완화를 우선. 이미 비호환 schema나 새 데이터가 생성된 상황에서 이전 artifact만 실행하면 더 큰 장애가 가능. 검증된 호환 경로 또는 forward fix를 비교.
예: 수집기 health 회복과 기대 기간 누락 복구, 목적지 receipt·중복/충돌 reconciliation, 사용자 기능 회복은 각각 완료 조건. incident close는 지표 안정과 업무 데이터 정합 및 residual risk/후속 owner를 확인. 단일 조치 직후 회복만으로 원인 확정 금지. postmortem은 경쟁 가설·반증·재발 방지 작업·담당·검증 조건을 포함. 5 Whys는 질문 도구이지 인과 증명 기법이 아니다.
## 실물
old reader가 새 field를 읽지 못하는 합성 계약, live/ready/회복 HTTP 관측을 검사. 실제 운영 장애, 담당 인계, DB 복구, rollback 실행은 NOT_RUN. 승인된 tabletop에서 timeline과 조치 효과를 기록할 것.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
