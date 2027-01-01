# 큐는 생산과 소비의 속도 차이를 다룬다
2026-12-31 · 전문 판단
AWS [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) 공식 검색 발췌: commit 이후 relay, 중복 가능성과 소비자 멱등성. 브로커별 세부 보장은 설치 버전 공식 문서 확인.
## 선택
DB queue는 업무 DB 원자성과 운영 단순성, stream/log는 replay/partition order, broker queue는 routing/ack/visibility 등의 기능. throughput·latency·ordering·retention·consumer 독립성·장애 복구·운영 비용 비교. FIFO/partition order는 전체 순서 보장과 다르다. 재시도·병렬 처리의 완료 순서도 별도.
## 소비 수명
처리 후 ack/offset commit, ack 손실 시 redelivery, 처리 시간보다 짧은 visibility/lease의 중복 가능성. dedup marker와 업무 효과를 동일 DB transaction으로; 외부 효과는 별도 idempotency. poison의 제한 재시도·격리·운영 알림·정정 후 replay. 모든 큐에 DLQ를 기계적으로 강제하지 말고 유실 금지/정체 허용/순서 계약에 맞는 처리 경로 명시.
## 과부하
lag count/age, oldest event, throughput, retry rate, inflight, partition skew. 100/s 입력·80/s 처리라면 60초 backlog 1200; 입력 제한/소비 용량/작업 비용 개선. 실제 브로커의 failover/rebalance/DLQ/replay는 NOT_RUN. 로컬 SQLite fixture는 duplicate/rollback만 검증.

## v3 판단 — 전송 확인, 소비 확인, 업무 완료의 분리
[RabbitMQ confirms](https://www.rabbitmq.com/docs/confirms) 공식 문서. publisher confirm은 broker가 발행을 어떻게 처리했는지에 대한 확인이고 consumer ack와 독립적이다. broker accept, routing 여부, durable 설정, 소비자의 durable 업무 effect, ack를 하나의 성공으로 합치지 않는다. prefetch/동시 소비의 상한을 두고 처리 시간·재전달·consumer crash를 관측한다. partition 내 도착 순서와 병렬 handler 완료 순서는 다르며, retry queue로 우회하는 경우에도 원래 순서 계약이 달라질 수 있다.
poison을 무한 requeue하지 않되, 격리 후 후속 이벤트 처리 시 업무상 gap 허용 여부를 결정한다. 이전 version의 이벤트가 필요한 상태 머신은 최신 이벤트만 임의 반영하지 않는다. ack 유실과 처리 결과 불명은 정상적으로 가능한 실패 경로; 외부 효과에는 제공자 멱등 또는 reconciliation이 필요. lag 건수뿐 아니라 oldest age/deadline 위반과 처리량을 관찰.
공용 SQLite inbox/effect 원자성·redelivery/충돌 probe 통과. 실제 broker 확인/ack/rebalance/failover/처리량·DLQ 테스트 미실행.
