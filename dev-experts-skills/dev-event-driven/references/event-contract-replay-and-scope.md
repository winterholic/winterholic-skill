# 이벤트 계약과 replay 범위
broker의 delivery와 handler 처리/DB commit/외부 side effect는 별도. 제한된 transactional 범위에서 exactly-once semantics가 가능할 수 있으나 end-to-end 모든 부수효과 보장을 가정하지 않는다. at-most/at-least-once의 허용 손실·중복, per-key order/partition 이동·offset/ack 의미를 명시.
Event envelope(id, type, version, aggregate, occurred_at, recorded_at, source, correlation)와 도메인 계약. 시계 차이·재수신·과거 이벤트/late arrival·schema evolution·삭제 정책. outbox는 상태 변경과 발행 기록을 같은 transaction에 두는 후보; 실제 relay 중복·정리·lag·재시도/복구는 별도. replay는 원래 결과 재구성과 외부 알림/결제 재실행을 구분. idempotency key의 scope/기간, 충돌/부수효과·DLQ 복구.
합성 원장의 commit 전/후 crash, 중복·역순·동시 처리·replay·schema version을 주고 최종 데이터와 수신 receipt 비교. stale event를 조용히 덮지 않는다. 실제 broker/DB 보장 범위는 선택 버전 공식 문서로 검증. 기존 사례 전문 재감사 미완료.
