# PostgreSQL: 불변식과 실제 실행 비용
2026-12-31 · 전문 판단
[Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) 공식 검색 발췌: Serializable은 성공적으로 commit한 transaction의 순차 실행과 동등한 효과를 보장하며 serialization failure가 가능. 설치된 major의 문서와 설정을 확인.
## 일관성
Read Committed는 statement snapshot, Repeatable Read는 transaction snapshot 및 PostgreSQL의 구체 의미, Serializable은 추가 anomaly 방지와 전체 transaction retry 필요. unique/foreign key/check는 DB가 강제하는 영역의 불변식, nullable UNIQUE/제약의 실제 의미 확인. 조건부 UPDATE와 rowcount는 단순 잔량 보존에 적합할 수 있고 다중 row/범위 불변식은 적절한 lock/격리와 데이터 모델 검토. lock timeout/deadlock/serialization failure는 서로 다른 진단.
## 성능
EXPLAIN estimated/actual rows·loops, buffer hit/read, sort spill, 통계/분포·index selectivity, index maintenance 비용. 모든 seq scan이 문제는 아님. 장기 transaction은 old tuple 정리와 vacuum에 영향을 줌. pool은 replica/worker 총합과 실제 DB connection budget으로 산정; pool wait와 statement time 분리.
## 변경과 복구
기존 데이터 validation, expand/backfill/contract, DDL lock과 online index의 버전별 제약. backup/PITR은 restore 및 업무 정합성 검증 필요. replica lag·read-after-write·failover의 RPO/RTO를 계약화. 로컬 SQLite fixture는 SQL 원자성·제약의 축소 모델이며 PG의 MVCC/lock/실행계획 실측은 NOT_RUN.
