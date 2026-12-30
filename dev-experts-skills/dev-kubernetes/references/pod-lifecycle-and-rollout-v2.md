# Kubernetes: 선언과 실제 실행 상태의 차이
2026-12-31 · 전문 판단
공식 [Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/), [Disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) 검색 발췌 확인. startup 성공 전 다른 probe를 지연; readiness 실패는 traffic 제외, liveness 실패는 restart 조건. PDB는 voluntary eviction 중심이며 모든 장애나 Deployment rollout의 가용성을 보장하지 않는다.
## 실행
desired/current/ready/available 구분, events·pod/container state·exit/previous logs·endpoint. readiness는 처리 가능성, liveness는 재시작으로 회복 가능한 실패, startup은 느린 초기화. dependency 장애를 liveness에 그대로 연결하면 연쇄 재시작 가능. requests는 scheduling, limit은 자원 상한/동작(자원별 차이), HPA의 metric과 request 관계·startup/scale lag 관측.
## 배포
image digest/target revision, rollout maxSurge/maxUnavailable, PDB·node drain·zone 장애·실제 여유 용량. 종료 시 새 요청/기존 요청과 grace period, preStop과 앱 cleanup, 외부 queue ack/재처리. StatefulSet/PVC와 데이터 migration은 Deployment rollback과 별도 계약.
## 검증
격리 cluster에서 startup/ready/fail/restart, drain·rolling upgrade·rollback, node/zone 실패 및 데이터 검증. wave11의 probe/PDB 판단 예는 합성 계약이며 실제 Kubernetes cluster 미실행.
