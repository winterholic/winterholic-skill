# 캐시 정합과 Redis 보존 경계
## 용도별 계약
재구성 가능한 캐시는 TTL/eviction 허용 범위를 정의. session, idempotency record, queue, workflow state 등은 유실 의미와 retention을 먼저 결정한다. 모든 key에 TTL 강제 금지. 캐시와 필수 상태를 같은 memory/eviction domain에 두면 한쪽 부하가 다른 쪽을 지울 수 있다. 분리 비용과 장애 범위 비교.
## stale/miss 경쟁
cache-aside의 read-miss-fill과 DB update-invalidate가 교차하면 오래된 값이 재삽입될 수 있다. versioned values/조건부 update, 짧은 stale 허용, transactional event/invalidation, single flight의 조건과 실패 복구를 비교. TTL jitter는 동시 만료를 완화하지만 최신성의 확정 보장은 아님. stale-if-error는 사용자/데이터 유형별 허용. negative cache는 일시 오류와 실제 미존재 구분. lock/lease는 실제 소유권 검증 없는 correctness 보장으로 사용하지 않는다.
## 운영
[Redis key eviction](https://redis.io/docs/latest/develop/reference/eviction/): 정책과 메모리 계산 범위(복제/지속 버퍼 등)를 확인. [Persistence](https://redis.io/docs/latest/management/persistence/): RDB/AOF, fsync/복구/리라이트 비용. [Replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/): 비동기 복제와 failover/동기화 범위. RDB/AOF/replica가 독립 백업을 대체한다고 보지 않는다. 실제 버전/제품별 정책 확인.
## 검증
miss burst, invalidation race, timeout/remote 성공, memory pressure/eviction, restart/failover 시 허용 손실·stale·필수 상태 보존, TTL 분포와 backend 부하. 자체 테스트 인스턴스에서만 실행. Python 모형은 실제 Redis 동작 보증 아님.
