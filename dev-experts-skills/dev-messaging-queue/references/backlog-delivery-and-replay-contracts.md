# 큐의 처리량·지연·재처리 계약
## 용량
arrival λ, sustained service μ, 처리 병렬도·편차, backlog age와 queue depth. 장기 λ≥μ면 backlog가 감소하지 않는다(단순 정상상태 가정). backlog 6000, incoming 100/s, processing 150/s이면 이상적 drain 120s; retry/partition hotspot/불균등 처리로 달라짐. Little's Law L=λW는 안정 상태 평균의 관계이지 급격한 과부하의 p99 계산식이 아니다. deadline/visibility timeout/lease, 배치·prefetch/backpressure.
## 선택
DB queue는 업무 row와 transaction·낮은 인프라 비용, 다만 lock/cleanup/DB 부하. streams/log broker는 durable replay/consumer group/partition order, 운영·보존 비용. 일반 work queue는 routing/ack/visibility/재전송, replay 의미가 다를 수 있다. DLQ는 처리 불가 항목을 격리하는 방법 중 하나; 순서가 필수인 업무는 중단/격리 후 수동 해결이 더 적절할 수 있다. 자동 redrive는 원인 제거/멱등/권한/관찰 없이는 금지.
## 보장
[Kafka design](https://kafka.apache.org/design/)의 partition offsets, transactional producer, read_committed 범위. ack/offset commit 전후 crash와 DB transaction/외부 side effect를 구분. 같은 partition의 순서도 여러 worker의 비동기 업무 완료 순서와 다르다. idempotency/receipt 및 재처리 가능한 versioned envelope.
검증: duplicate, crash-before/after commit, poison, late/reordered, partition skew, consumer restart, lag recovery·oldest age, source/target reconciliation. 실제 broker가 없으면 모형 결과만 표시.
