# SQL의 정확성은 grain과 관계에서 시작
2026-12-31 · 전문 판단
[PostgreSQL 18 window functions](https://www.postgresql.org/docs/18/functions-window.html) 공식 발췌: partition/order/frame 및 peer semantics. DB 버전별 SQL 기능 차이 확인.
## 집합과 NULL
WHERE는 TRUE만 보존. nullable subquery의 NOT IN은 UNKNOWN 때문에 예상과 다를 수 있으므로 의도에 맞는 NOT EXISTS 또는 null 정책. LEFT JOIN 오른쪽 필터를 WHERE로 옮기면 매칭 없는 행 탈락 가능. COUNT(*)는 행, COUNT(column)은 non-null. SUM의 빈 집합/NULL을 0으로 표현할지는 계약.
## grain
주문 100/200, 첫 주문 item 2개, 둘째 1개: join 후 주문 금액 합 400, 원래 300. order grain에서 합산하거나 item 금액을 사용. DISTINCT amount는 같은 금액의 별도 주문을 제거할 수 있음. window의 ORDER BY 동률 및 기본 frame은 running aggregate에 영향을 준다. 순서가 의미 있으면 unique tie breaker와 ROWS frame 명시.
## 성능·페이지
keyset은 연속 탐색에 유리하나 임의 페이지 이동/작은 결과의 offset도 유효. 안정적인 정렬 및 복합 cursor·NULL 순서, 변경 중 중복/누락 허용 정책. 함수 술어도 expression index와 엔진 기능이 맞으면 사용 가능. EXPLAIN 실제 rows/loops·통계·IO·lock; 실행이 부수효과를 낼 수 있는 분석 명령은 격리된 읽기/테스트 환경에서만.
## 검증
wave8 SQLite fixture에서 NULL·join·window 순서와 rollback을 실제 SQL로 검사. PG/MySQL optimizer·동시성·dialect 성능은 별도 실측.

## v3: 결과 grain은 성능보다 먼저 검증
업무가 요구하는 결과의 단위(주문, 주문 항목, 주문×날짜, 고객)를 명시. one-to-many join은 행을 증식시키며 SUM(order.amount)는 item 수만큼 중복될 수 있다. DISTINCT amount는 값이 같은 서로 다른 주문을 합쳐버리므로 entity/업무 키 distinct와 다르다. 실제 fixture에서 주문 1=100, 주문 2=100, 주문 3=200; item은 주문1 두 개, 주문2 한 개, NULL 참조 한 개. 매칭된 주문의 합은 200, naive join sum 300, SUM(DISTINCT amount) 100. 대상 주문을 EXISTS로 선택하거나 필요한 grain에서 미리 집계. 두 개의 독립 to-many 관계를 한 join으로 붙이면 product fanout 가능; 각각 집계 후 부모에 조인하거나 다른 요구에는 별도 row set. 결과 row count/합계/분모와 빈/부분 매칭·중복 키를 fixture에서 검증.
## v3: 3치 논리와 NULL 계약
SQL WHERE는 TRUE만 보존한다. scalar NOT IN의 RHS에 NULL이 있고 equal match가 없으면 UNKNOWN, equal match가 있으면 FALSE. NOT EXISTS는 predicate를 TRUE로 만드는 row가 있는지 보며 nullable RHS가 전체를 오염시키지 않는다. 다만 nullable LHS는 일반 equality가 TRUE가 되지 않으므로 NOT EXISTS에서 포함될 수 있다. NULL끼리 동일 취급이 필요한 경우 엔진의 null-safe equality 및 업무 의미를 명시. row-value NOT IN에서 일부 component NULL이어도 다른 component 불일치로 FALSE인 비교가 가능하므로 scalar 설명을 일반화 금지. empty input/COUNT(*) vs COUNT(nullable)/SUM(NULL)/zero를 데이터 없음과 금액 0으로 혼동하지 않는다. LEFT JOIN 조건을 ON vs WHERE에 둘 때 부모 보존 의미를 확인.
## v3: 정렬/시간/실행 의미
keyset은 stable total order(동률 고유 키, 방향·NULL 정렬 및 비교 연산 일치), filter/sort scope와 cursor validation을 필요로 한다. mixed direction은 같은 방향 tuple 비교를 복사하면 틀릴 수 있다. 변경 중 snapshot이 유지되지 않는 페이지에는 누락/중복/이동 가능성의 계약 필요. 임의 페이지 접근·작은 결과면 offset도 유효. 날짜 필터는 timestamp/timestamptz/현지 날짜·DST의 실제 의미를 고정하고 half-open interval의 두 경계를 올바른 시간대로 계산. UTC 24h 더하기가 모든 현지 날짜 구간을 표현하지 않는다. expression index/implicit cast는 실제 엔진·타입과 조건에 따라 판단.
sequence 소진은 max(id)만 보면 안 된다. cache/rollback/삭제/건너뛰기/복제·증분/cycle 및 column vs sequence 한도, 발급률과 migration lead time의 관계. BIGINT도 영구 무한은 아니며 데이터 분포·외부 표현/JS safe integer/FK migration을 함께 검토.
## 실제 검증
[backend_contracts.py](../../../docs/refactoring-plan-v3/pilots/backend-contracts/backend_contracts.py) SQLite 3.46.1에서 grain 300/200/100과 nullable NOT IN 0 vs NOT EXISTS 1을 실제 assert. ORM stale 객체/transaction rollback 및 동시 writer 검증도 수행. 다른 엔진에서 optimizer/row locking/plan은 미실행. PG18 https://www.postgresql.org/docs/18/functions-subquery.html §9.24.2–3의 scalar/row comparison 관련 본문 2027-01-01 확인. SQL 표준 유료 전문/전체 dialect 및 역사적 장애 재확인 없음.

## W7 정합성 교정
Keyset은 고유 정렬키·방향·NULL 순서·비교 조건·동일 snapshot 계약을 명시. 1차 (score,id)=(10,1),(20,2)를 읽고 1번 score를 40으로, 아직 안 읽은 3번을 5로 바꾸면 다음 cursor (20,2) 이후 1번 재등장, 3번 누락. SQLite 실제 재현. 일관 export는 snapshot/immutable version으로 고정; 실시간 feed는 재등장·누락 허용 범위와 dedup/reconciliation을 설계. index 접근과 filter selectivity에 따라 실행 비용 달라짐.
