# Kubernetes: 선언과 실제 실행 상태의 차이
2026-12-31 · 전문 판단
공식 [Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/), [Disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) 검색 발췌 확인. startup 성공 전 다른 probe를 지연; readiness 실패는 traffic 제외, liveness 실패는 restart 조건. PDB는 voluntary eviction 중심이며 모든 장애나 Deployment rollout의 가용성을 보장하지 않는다.
## 실행
desired/current/ready/available 구분, events·pod/container state·exit/previous logs·endpoint. readiness는 처리 가능성, liveness는 재시작으로 회복 가능한 실패, startup은 느린 초기화. dependency 장애를 liveness에 그대로 연결하면 연쇄 재시작 가능. requests는 scheduling, limit은 자원 상한/동작(자원별 차이), HPA의 metric과 request 관계·startup/scale lag 관측.
## 배포
image digest/target revision, rollout maxSurge/maxUnavailable, PDB·node drain·zone 장애·실제 여유 용량. 종료 시 새 요청/기존 요청과 grace period, preStop과 앱 cleanup, 외부 queue ack/재처리. StatefulSet/PVC와 데이터 migration은 Deployment rollback과 별도 계약.
## 검증
격리 cluster에서 startup/ready/fail/restart, drain·rolling upgrade·rollback, node/zone 실패 및 데이터 검증. wave11의 probe/PDB 판단 예는 합성 계약이며 실제 Kubernetes cluster 미실행.

## v3 판단 — readiness, 종료, rollout의 서로 다른 타임라인
[Kubernetes Pod termination](https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/), [Disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/). terminating endpoint는 즉시 완전히 사라지는 것으로 가정하지 않는다. 기존 connection, endpoint propagation, preStop, TERM, grace deadline, 강제 종료까지 분리하고 처리 중인 요청/메시지의 완료와 durable ack/retry를 명시. preStop 시간도 grace budget에 포함될 수 있으므로 길게 sleep만 하는 drain을 안전 증거로 보지 않는다.
readiness는 트래픽 대상 여부이고 liveness는 restart로 복구되는 실패를 판정한다. shared dependency 전체 장애에서 모든 pod를 unready 처리하는 정책이 fallback/축소 응답을 막는지 검토. startup은 느린 초기화를 보호한다. PDB는 Eviction API 경로의 voluntary disruption 제한이지 Deployment rollout의 maxUnavailable이나 involuntary failure 보호가 아니다. replica/zone topology와 실제 여유 capacity, drain blocked 조건을 함께 평가.
로컬 SIGTERM 종료 probe만 실행. 실제 Kubernetes endpoint/cluster/rollout/PDB/StatefulSet 시험 NOT_RUN.
