# 큐는 생산과 소비의 속도 차이를 다룬다
2026-12-31 · 전문 판단
AWS [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) 공식 검색 발췌: commit 이후 relay, 중복 가능성과 소비자 멱등성. 브로커별 세부 보장은 설치 버전 공식 문서 확인.
## 선택
DB queue는 업무 DB 원자성과 운영 단순성, stream/log는 replay/partition order, broker queue는 routing/ack/visibility 등의 기능. throughput·latency·ordering·retention·consumer 독립성·장애 복구·운영 비용 비교. FIFO/partition order는 전체 순서 보장과 다르다. 재시도·병렬 처리의 완료 순서도 별도.
## 소비 수명
처리 후 ack/offset commit, ack 손실 시 redelivery, 처리 시간보다 짧은 visibility/lease의 중복 가능성. dedup marker와 업무 효과를 동일 DB transaction으로; 외부 효과는 별도 idempotency. poison의 제한 재시도·격리·운영 알림·정정 후 replay. 모든 큐에 DLQ를 기계적으로 강제하지 말고 유실 금지/정체 허용/순서 계약에 맞는 처리 경로 명시.
## 과부하
lag count/age, oldest event, throughput, retry rate, inflight, partition skew. 100/s 입력·80/s 처리라면 60초 backlog 1200; 입력 제한/소비 용량/작업 비용 개선. 실제 브로커의 failover/rebalance/DLQ/replay는 NOT_RUN. 로컬 SQLite fixture는 duplicate/rollback만 검증.
