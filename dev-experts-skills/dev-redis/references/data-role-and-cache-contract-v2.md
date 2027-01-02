# Redis의 역할에 맞는 데이터 계약
2026-12-31 · 전문 판단
공식 [eviction](https://redis.io/docs/latest/reference/eviction/) 및 [persistence](https://redis.io/docs/latest/manual/persistence/) 검색 발췌: maxmemory 정책과 키 만료는 다른 개념, RDB/AOF의 손실 창·복구/자원 비용은 설정에 따름.
## 데이터 역할
캐시(원본 복원 가능), 세션(유실 시 재인증 등 명시), rate/accounting state, queue/stream, 권위 데이터의 서로 다른 계약. 모든 키 TTL은 잘못된 일반화. 수명·용량·eviction 가능 여부와 복구를 키 유형별로 정한다. TTL 없는 키도 allkeys 정책에서 eviction 가능. persistent key의 사용 목적과 용량 상한을 정의.
## 캐시 정합
cache-aside의 동시 miss/stampede, write 후 invalidation과 오래된 조회의 늦은 cache fill, negative cache, TTL jitter, versioned value와 허용 stale. 캐시 실패 시 DB에 무제한 우회하지 않는다. hot key·big key·serialization, latency/eviction/hit rate와 원본 비용을 관찰. cache hit 비율만으로 사용자 성능 판정 금지.
## 원자성과 영속성
단일 명령/transaction/script의 실제 보장과 cluster key slot, long-running script 비용 구분. 분산 락의 expiry/작업 시간/이전 writer와 fencing 문제; 업무 정합은 권위 저장소의 제약·버전 등 별도 보호. RDB/AOF/replication/failover 설정별 데이터 손실 가능성 및 restore 검증. 실제 Redis 인스턴스/cluster/부하 미실행.

## v3 판단 — stale fill과 역할별 실패 정책
[Redis eviction](https://redis.io/docs/latest/develop/reference/eviction/) 공식 문서. TTL과 eviction은 다른 계약이다. allkeys 정책은 TTL이 없는 키도 제거할 수 있고, noeviction의 쓰기 오류는 무제한 원천 fallback으로 해결하지 않는다. 캐시, 재인증 가능한 세션, durable queue/권위 상태는 각각 손실 허용량·복구 전략·메모리/영속 설정이 다르므로 별도 역할 또는 인스턴스를 검토.
cache-aside 반례: reader가 miss 후 원천 v1을 읽음→writer가 v2 commit 및 cache delete→reader가 늦게 v1 SET. delete만으로 stale 방지 실패. cache generation을 읽기 전에 기록하고 fill 때 같은 generation인지 원자적으로 검사하는 정책, 버전이 포함된 키, 권위 저장소 재조회, 또는 약한 정합성의 명시적 허용 중 선택. version/generation과 DB commit의 동기화도 별도 실패 경계이며 이를 해결하지 않으면 강한 일관성을 주장하지 않는다. 동시 재계산 lease는 중복 감소용; 권위 DB의 조건부 쓰기를 대체하지 않는다.
공용 pure Python 모델에서 세대 불일치 stale fill 거절, 동일 세대 정상 fill 확인. 실제 Redis 원자 연산, 네트워크/eviction/영속·failover 검증은 미실행.

## W7 정합성 교정
[Redis lock 공식 문서](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/)에서 asynchronous replication failover의 상호배제 실패와 random token 기반 원자적 소유자 확인/해제를 설명. lease 만료 후 오래된 worker는 계속 실행할 수 있으므로 권위 자원의 쓰기는 monotonic fencing token 또는 version CAS를 자원 측에서 강제할 때만 보호된다. lock 소유 토큰은 fencing token 자체가 아니다. stale 캐시 덮어쓰기와 결제 같은 비가역 효과의 위험 허용량은 다름. 실제 Redis 장애 실험 미수행.
