# 이벤트 기반 설계: 어디까지 원자적인가

Chris Richardson Transactional Outbox(S07, Context/Solution/Result context, 13–27, 38–57행)는 DB와 broker를 별도로 갱신할 때의 crash window, 동일 DB transaction의 발행 기록, relay의 중복 가능성을 설명한다. 2PC가 지원되는 환경도 있으나 결합·장애 비용을 고려한다. outbox 자체가 전달 성공, relay 생존, 정확히 한 번의 외부 효과를 보장하지 않는다.

## 실패 시점별 계약
| 경계 | 실패 | 기대 동작 |
|---|---|---|
| 업무 쓰기+outbox INSERT | commit 전 실패 | 모두 rollback |
| 업무 commit 후 relay 전 | 프로세스 중단 | outbox가 남아 재개 가능 |
| publish 후 sent 표시 전 | relay 중단 | 재발행 가능, 소비자 중복 제어 |
| 소비자 inbox INSERT + projection | commit 전 실패 | 둘 다 rollback, 재전달 가능 |
| 소비자 commit 후 ack 전 | ack 유실 | 재전달을 동일 ID로 처리 |
| 외부 side effect | 결과 불명 | 공급자 멱등 계약과 reconciliation 필요 |
이벤트 ID의 scope와 보존 기간, 동일 ID/다른 payload의 충돌 정책을 명시한다. 상태 snapshot을 SET하는 연산도 역순의 오래된 이벤트라면 새 상태를 덮을 수 있다. 필요한 경우 aggregate sequence/version과 gap·late arrival 정책을 적용한다. DLQ가 성공이나 자동 복구를 의미하지 않는다. replay 시 알림 같은 외부 효과를 별도 차단하거나 검증한다.

## 실제 로컬 트랜잭션 예제
architecture_evolution.py는 SQLite에서 업무 상태와 outbox를 실제 transaction으로 기록한다. relay crash window를 함수 호출로 모사해 두 번 발행하고 inbox/로컬 projection을 동일 transaction으로 반영. 소비자 rollback, duplicate 및 같은 ID의 상이한 payload 거절을 확인. broker, durable process-crash, 다중 consumer/DB 경쟁, ordering, 외부 효과의 정확히 한 번은 증명하지 않는다. 실제 배포에서는 chosen DB/broker의 버전/설정에서 확인한다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
동일 ID의 재전달과 다른 payload 충돌을 구분하고 로컬 트랜잭션 커밋 전후 중단 후 효과를 비교했다. DB 밖의 전송/청구/메일을 원자화하지 못하며 outbox relay, broker ack와 remote idempotency는 별도다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
