# 조정 루프와 서비스 준비 계약
[Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)의 startup/readiness/liveness 역할을 구분. startup은 초기 준비 시간 보호, readiness는 트래픽 수용 여부, liveness는 재시작이 회복에 도움이 되는 비복구 상태. 단순 downstream DB 지연을 liveness 실패로 만들어 집단 restart를 유발하지 않는다. 단순 crash가 이미 restartPolicy로 처리된다면 추가 liveness가 필요 없는 경우도 있다.
## capacity와 rollout
requests는 scheduling의 주요 입력, limits의 CPU throttling과 memory OOM은 다른 현상. 실제 node allocatable·pod overhead·quota·HPA metric/scale delay, downstream DB 한도 확인. PodDisruptionBudget은 voluntary disruption의 범위에 적용되며 모든 장애를 예방하지 않는다. rolling update의 maxUnavailable/surge, readiness, termination/drain, 구버전 호환·migration. mutable tag 대신 artifact digest와 실제 workload image 연결.
## 상태
Deployment/StatefulSet/Job의 identity·수명 및 volume reclaim policy/backup, restart·retry가 외부 부수효과를 되돌리지 않음을 확인. reconcile 성공이 업무 처리 성공 아님. pod event·controller status·app trace·user journey를 함께 본다. 작은 서비스는 compose/managed runtime과 총비용 비교.
## 검증
허가된 test cluster에서 slow startup, 일시 dependency failure, rolling/drain, failed release, capacity/eviction 및 restore. 실제 클러스터가 없으면 합성 상태 모델과 문서 검사만 수행. [공유 fixture](../../../docs/refactoring-plan-v2/staging/examples/architecture_contracts.py)의 probe 모델은 Kubernetes 실행 증거가 아니다.
