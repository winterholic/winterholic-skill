# MVCC·쿼리 계획·운영 변화
## 1. 정합 먼저
Read Committed는 statement snapshot 중심, Repeatable Read는 transaction snapshot, Serializable은 직렬 실행과 충돌 가능한 트랜잭션을 실패시킬 수 있다. DB/버전별 의미 차이. PostgreSQL serialization failure(40001)는 전체 transaction의 새 실행 후보이며 외부 부수효과/멱등 범위를 함께 고려. lost update, write skew, unique 충돌을 구분. [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) 원전의 적용 버전 확인. 긴 transaction은 vacuum 진행과 tuple 유지에 영향을 줄 수 있다.
## 2. 실행계획을 읽는 순서
쿼리/parameters·row count·분포·통계 freshness·동시 부하·cache 상태 고정. estimate와 actual rows의 차이, loops, buffer hits/reads·sort/hash spill·join 방식과 lock wait. EXPLAIN ANALYZE는 실제 statement 실행: 쓰기/부수효과 쿼리는 허가된 격리 환경에서만. sequential scan은 큰 비율 읽기/작은 테이블에서 적합할 수 있다. B-tree 복합 인덱스는 equality/range/order 및 실제 버전 optimizer 지원을 판단. expression/partial index는 predicate 호환성·쓰기 비용/선택도 확인. 인덱스 증가가 쓰기·vacuum/스토리지 비용을 키운다.
## 3. schema/운영
접속 풀은 DB connection budget와 app concurrency를 연결. lock 대기/long transaction·autovacuum·WAL·replica lag·disk/IO를 분리. schema 변경은 lock/scan/rewrite/구버전 앱과 호환 및 복구 범위 확인. WAL은 crash recovery/PITR의 기반이지 단독 백업이 아니다. [WAL](https://www.postgresql.org/docs/current/wal-intro.html). 
## 4. 검증
동일 데이터 분포에서 쿼리 결과와 plan/실측, 다른 선택도·쓰기 부하, 동시 update 및 serialization retry, expand/backfill/contract·restore. SQLite fixture를 PG 계획/lock/MVCC의 검증으로 사용하지 않는다. 실제 PG가 없으면 해당 항목 NOT_RUN.
