# Hibernate 조회 형태와 버전별 페이징

## 오래된 규칙의 교정
Hibernate ORM 7.4.18.Final HQL guide(S04 §4.5.1, 2409–2410행)는 7.4 이전에 many-valued fetch join과 limit의 문제가 있었으며, subquery에서 limit/offset을 지원하는 DB에서는 7.4에서 해결됐다고 명시한다. 미지원 DB는 여전히 메모리에서 제한할 수 있다. 따라서 "7.x에서 컬렉션 fetch join 페이지네이션은 항상 메모리 페이징"은 잘못된 일반화다. 실제 provider/version/dialect, 생성 SQL, count query, parent 수와 child completeness를 확인한다. 7.4 문서가 프로젝트의 실제 버전을 증명하지 않는다.

## 조회의 의미
예: 주문 A에 line 3개, B에 2개. join 결과 5행에서 LIMIT 2를 바로 적용하면 A만, 그것도 line 2개만 반환될 수 있다. parent ID를 stable order로 먼저 제한한 뒤 필요한 child를 모두 읽으면 root pagination과 collection completeness를 유지할 수 있다. 다만 두 단계 사이 데이터 변경과 정렬 보존, ID tie-break, transaction isolation·IN 크기·count query 비용을 확인. provider가 지원하는 single-query rewriting도 실제 plan으로 비교.
N+1은 SQL 수뿐 아니라 result row·payload·CPU·heap·batch size 비용을 측정. 여러 to-many join의 multiplicative fanout은 DISTINCT가 root 중복을 제거해도 SQL row 폭증을 없애지 못한다. flush는 commit이 아니고 bulk DML은 managed state를 stale하게 만들 수 있다. DTO/read model은 쓰기 unit of work와 목적이 다르다.

## 검증
runtime_contracts.py에서 실제 SQLite join/parent subquery의 차이를 검증한다. Hibernate SQL 생성이나 dialect 지원을 테스트한 것은 아니다. JPA context integration은 실제 entity mapping과 provider/DB의 버전으로 실행한다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
