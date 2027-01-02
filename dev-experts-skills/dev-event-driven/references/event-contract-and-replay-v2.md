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

## v3 판단 — 이벤트 identity, crash window, 재처리
[AWS transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). outbox는 업무 transaction과 발행 의도의 원자성이지 broker까지 단일 commit 또는 exactly-once가 아니다. publish 성공 후 sent marker 실패 시 재발행 가능. 소비자도 업무 효과와 inbox marker를 동일 DB transaction에 두고 ack는 commit 이후에 보낸다. marker만 먼저 commit하면 효과 유실, 효과만 먼저 commit하면 중복 가능.
identity에는 producer namespace/이벤트 ID 및 안정적 payload 의미를 포함. 동일 ID의 payload 충돌을 스킵하면 원본 오류를 숨긴다. version 8 다음 10을 받으면 9를 기다리거나 authoritative snapshot으로 재조정할지 업무 계약에 따라 정한다. 과거 이벤트 replay는 읽기 projection 재생성용 효과와 실제 메일/외부 결제 같은 비가역 효과를 구분한다.
공용 SQLite probe: rollback 시 item/outbox 함께 없음, 효과 실패 시 inbox도 rollback, redelivery에서 효과 중복 없음 및 ID 충돌 거부. 실제 broker/CDC/외부 효과/partition 순서 미실행.

## W7 정합성 교정
업무 데이터와 outbox를 같은 DB commit에 기록; rollback 시 둘 다 없음. publish 이후 발행 표시 전 crash는 재전달 가능. consumer inbox 키 삽입과 업무 효과를 한 트랜잭션에 기록하고 payload/version 충돌을 확인. SQLite 합성 예제에서 rollback 후 두 테이블 비어 있음, 정상 commit 후 outbox 보존, 중복 소비 시 ledger 1회 반영 확인. 브로커 내구성·DLQ·외부 지급 등은 별도. in-process after-commit callback도 crash 유실 가능.
