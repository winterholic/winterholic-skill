# 이벤트는 계약과 복구 경로가 먼저다
2026-12-31 · 전문 판단
AWS [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) 검색 발췌: 업무 상태와 outbox를 동일 transaction으로 commit; relay 중복 가능, 소비자 멱등 처리 필요.
## 모델
event_id, aggregate_id, version/sequence, type/schema version, occurred_at/recorded_at, payload와 trace correlation. command는 의도, event는 발생 사실. 같은 ID/다른 payload는 무조건 중복으로 처리하지 말고 충돌로 기록. schema 변경은 구버전 소비자의 처리 계약과 호환성 검사. 업무 순서와 broker 도착 순서 구별.
## 실패 표
| 실패 | 기대 |
|---|---|
| business update 후 commit 전 종료 | update와 outbox 모두 rollback |
| publish 성공 후 relay 상태 저장 전 종료 | 재발행 가능 |
| 소비자 효과 commit 후 ack 전 종료 | 중복 전달에서 효과 중복 방지 |
| 누락/역순 | 버전 gap 관측·재시도/격리/재조정 |
소비자 inbox marker와 DB 업무 변경을 동일 transaction에 두어 crash window 제거. 외부 효과는 해당 시스템의 멱등/상태조회 또는 별도 durable workflow 필요. replay에서 메일/결제 등 외부 효과를 다시 실행하지 않도록 분리.
## 운영
outbox backlog age, publish/consume lag, poison event, dedup retention, replay 범위 및 원본 보존. 이 fixture의 자체 SQLite 예제는 local atomicity와 중복 효과 검출만 실제 검증. broker 장애/CDC/외부 효과는 미실행.
