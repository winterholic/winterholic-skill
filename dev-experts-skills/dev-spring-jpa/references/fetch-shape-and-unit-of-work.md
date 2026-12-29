# 조회 형태와 Unit of Work
JPA entity의 identity·managed/detached/removed, flush와 commit을 구분. flush는 SQL 반영 시점이며 commit 성공은 별개. dirty checking/merge의 의미: merge 결과 관리 객체와 원본 객체가 같다고 가정하지 않는다. FK mapping의 owning side는 실제 mapping으로 확인; 양방향 연관의 객체 일관성 별도. cascade/orphanRemoval을 업무 소유권과 삭제 의도에 맞춘다.
## 읽기 전략
| 조회 목적 | 후보 | 위험 |
|---|---|---|
| 단일 aggregate | entity + 필요한 fetch | lazy 이후 context 종료 |
| 목록/집계 | DTO projection/별도 쿼리 | 중복/정렬/변경 계약 |
| 관계 묶음 | fetch join/entity graph/batch | collection fanout·cartesian product·페이지 왜곡 |
LAZY는 불필요 조회를 줄일 후보이지 실제 쿼리 수를 보장하지 않는다. EAGER도 단일 SQL 보장 아님. fetch join과 pagination/여러 collection, row multiplicity를 실제 SQL에서 확인. OSIV 선택은 serialization 단계 lazy loading·연결 수명·트랜잭션 밖 조회 위험을 고려. bulk DML은 기존 persistence context의 stale 상태와 version/콜백 차이. optimistic version/pessimistic lock은 경쟁 패턴과 실패 복구에 맞춰 선택.
## 검증
대표 데이터로 count·SQL·실제 페이지/중복·heap/latency, flush/rollback, detached merge, concurrent update, bulk update 뒤 재조회. [Jakarta Persistence spec](https://jakarta.ee/specifications/persistence/) 및 실제 Hibernate/Spring Data 문서를 버전별 확인할 후속 원전. 실제 JPA provider/DB 실행 전 미검증; SQLite/Python이나 Java 순수 객체 테스트를 JPA 검증으로 쓰지 않는다.
