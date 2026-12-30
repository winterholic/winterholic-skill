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
