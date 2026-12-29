# Redis: 복제 확인과 데이터 보존의 경계

Redis 공식 replication 문서 S01(100–102,112–122행)는 비동기 복제, WAIT의 확인 범위, persistence 없이 primary가 재시작할 때의 위험을 명시한다. WAIT의 성공은 강한 일관성이나 failover 이후 쓰기 보존을 보장하지 않는다. 재구성 가능한 cache와 유실이 곧 사용자 피해인 session/workflow/queue를 같은 retention·eviction 정책으로 판단하지 않는다.

## 읽기/무효화의 경쟁
DB v1을 읽은 요청 A, v2를 commit하고 cache를 invalidation한 B, 뒤늦게 v1을 채우는 A의 순서에서는 cache-aside만으로 최신성이 보장되지 않는다. DB와 cache 사이의 업무 의미를 먼저 정한다. 허용 stale 기간, 버전별 key, authoritative generation, update/invalidation 전달의 지연·재처리, cache outage시 원천 보호를 비교한다. 단순히 현재 cache 값보다 revision이 높을 때만 허용하는 방식은 invalidation으로 값이 사라진 뒤 오래된 fill이 도착하면 실패할 수 있다. 필요한 경우 cache entry와 독립적인 version barrier를 유지하고 그 barrier 자체의 보존·원자성·복구 계약을 검증한다.
- miss burst: 한 key의 동시 채움 억제, TTL jitter, bounded backend concurrency를 비교. lease 만료 후 늦은 owner의 결과도 검사.
- negative cache: 실제 부재와 원천 오류를 분리. 재생성·삭제·권한 변경의 전파를 검사.
- read replica: stale 읽기 허용 여부와 read-your-writes의 책임. persistence와 replica 수, 복구 가능한 독립 사본, 운영 권한을 별도 결정.
- key cardinality와 payload 크기, allocator/fragmentation·복제 버퍼·eviction·p95 latency를 실제 workload로 측정. 기존 instance 재사용은 장애 도메인과 보존 계약이 같을 때만 검토.

## 검증
data_runtime_contracts.py의 version barrier는 순수 로컬 반례이며 Redis command·분산 동기화 구현이 아니다. 실제 Redis의 restart/failover/eviction/WAIT/원자적 비교와 지속성 시험은 NOT_RUN. 운영 데이터에 실험하지 않는다.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
