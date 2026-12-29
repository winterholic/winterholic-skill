# PostgreSQL 격리·실행계획의 구체적인 판정

2026-12-30 확인: PostgreSQL 19 release notes(S07) 기준 2026-11-19 출시. 기존 프로젝트가 18 또는 다른 버전을 쓰면 해당 버전 문서 및 extension 호환을 우선한다. 최신 minor는 이번에 확인하지 않았다. 자동 업그레이드 권고가 아니다.

## 정합
PG19 Transaction Isolation(S08 §13.2.3)의 교차 SUM/INSERT 예제는 Repeatable Read에서 두 트랜잭션이 성공할 수 있지만 Serializable에서 한쪽이 실패하는 경우를 보여준다. 직렬화 가능성과 단순 row lock의 보호 범위를 구별한다. 실패 시 새 transaction 전체를 재실행하되, 외부 side effect는 DB transaction의 일부가 아니므로 멱등/사후 정합을 별도로 설계. 성공 commit 전의 값을 확정 결과처럼 외부에 보내지 않는다. 충돌률·retry 비용·업무 불변식으로 격리 수준을 선택한다.

## 실행계획
Using EXPLAIN(S09 §14.1.2)에서 반복/병렬 실행의 actual rows/time은 실행별 평균으로 제시될 수 있음을 설명한다. 예: actual rows=10, loops=100이면 처리 행수는 약 1000이며, 병렬 worker 시간 합은 wall time과 다르다. parent/child inclusive 시간을 무조건 합산하지 않는다. estimated cost는 ms가 아니다. 같은 plan도 데이터 분포, parameter, cache, I/O·lock, concurrent load에 따라 달라진다.
- Seq Scan: 작은 테이블, 높은 선택 비율, 순차 읽기 비용이 유리할 수 있다. 단순 Scan 이름으로 판정하지 않는다.
- Index: equality/range/order, selective predicate, 실제 plan, 쓰기·공간 비용. idx_scan=0은 관측 기간·reset·replica 사용·제약 보장·드문 핵심 질의를 확인할 신호이지 삭제 허가가 아니다.
- EXPLAIN ANALYZE는 쿼리를 실제 실행한다. 부수효과가 있는 쿼리는 허가된 격리 환경에서만. rollback이 모든 외부 부작용을 되돌리지 않는다.
- migration: 해당 버전의 lock/rewrite/복제·extension·upgrade 방식과 롤백 가능성을 확인한다.

PG19 원문을 부분 읽었으며 실제 PostgreSQL 서버/쿼리/격리 테스트는 실행할 수 없었다. 공유 SQLite 예제를 PG의 성능이나 MVCC 증거로 쓰지 않는다.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.
