# Redis의 역할에 맞는 데이터 계약
2026-12-31 · 전문 판단
공식 [eviction](https://redis.io/docs/latest/reference/eviction/) 및 [persistence](https://redis.io/docs/latest/manual/persistence/) 검색 발췌: maxmemory 정책과 키 만료는 다른 개념, RDB/AOF의 손실 창·복구/자원 비용은 설정에 따름.
## 데이터 역할
캐시(원본 복원 가능), 세션(유실 시 재인증 등 명시), rate/accounting state, queue/stream, 권위 데이터의 서로 다른 계약. 모든 키 TTL은 잘못된 일반화. 수명·용량·eviction 가능 여부와 복구를 키 유형별로 정한다. TTL 없는 키도 allkeys 정책에서 eviction 가능. persistent key의 사용 목적과 용량 상한을 정의.
## 캐시 정합
cache-aside의 동시 miss/stampede, write 후 invalidation과 오래된 조회의 늦은 cache fill, negative cache, TTL jitter, versioned value와 허용 stale. 캐시 실패 시 DB에 무제한 우회하지 않는다. hot key·big key·serialization, latency/eviction/hit rate와 원본 비용을 관찰. cache hit 비율만으로 사용자 성능 판정 금지.
## 원자성과 영속성
단일 명령/transaction/script의 실제 보장과 cluster key slot, long-running script 비용 구분. 분산 락의 expiry/작업 시간/이전 writer와 fencing 문제; 업무 정합은 권위 저장소의 제약·버전 등 별도 보호. RDB/AOF/replication/failover 설정별 데이터 손실 가능성 및 restore 검증. 실제 Redis 인스턴스/cluster/부하 미실행.
