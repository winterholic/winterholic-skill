# Kubernetes: probe가 회복시키는가, 장애를 확대하는가
공식 Probes 문서의 도구 제공 재구성 텍스트(S02,932–949,959–969행)는 startup, liveness, readiness의 차이와 liveness 오설정의 연쇄 장애 가능성을 설명한다. 직접 원문과 설치 버전은 별도 확인.

## 상태와 행동
startup: 초기화 완료까지 다른 probe를 지연. liveness: restart가 도움이 되는 자체 회복 불가 상태. readiness: 지금 업무 요청을 받을 수 있는지. 단순 DB의 일시 오류를 liveness에 연결하면 모든 replica가 재시작하고 초기화 부하를 더할 수 있다. readiness로 traffic 차단이 맞는지, 일부 기능을 degraded mode로 제공할지 사용자 계약으로 결정. TCP 또는 HTTP status만 성공해도 실제 저장/답변 품질을 증명하지 않는다.
rollout은 controller의 available replica와 실제 업무 성공을 함께 평가. maxSurge/maxUnavailable·종료 drain·구버전/신버전의 DB 호환·node capacity를 동시에 검토. resource request는 scheduling, CPU limit은 throttling, memory limit은 OOM 위험의 별도 판단. PodDisruptionBudget은 모든 장애를 방지하는 수단이 아니다. HPA scale-up의 지연과 DB connection 예산, dependency overload, startup cost를 포함. StatefulSet의 identity와 storage 복원은 별도다.

## 검증
infra_contracts.py의 loopback HTTP 서비스는 /live=200, /ready=503에서 회복을 실제 관찰. kubelet/EndpointSlice·rollout/PDB/HPA/cluster는 미실행. 실제 격리 cluster에서 startup 지연, 일시 의존 장애, traffic drain, mixed-version, resource pressure, 업무 저장 확인을 테스트. 버전 지원선은 배포판 공식 정책을 별도 확인.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.

## 2차 실행 검증 (2026-12-30)
로컬 HTTP에서 live=200, ready=503, 준비 완료 후 ready=200을 확인했다. kubelet probe, Service endpoint 제거 및 rollout은 실제 Kubernetes 실행이 없어 미검증. liveness와 readiness를 같은 신호로 취급하지 않는다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
