# SQL 의미와 비용의 분리
## 1. 정답부터
JOIN의 1:N/N:M으로 금액/건수가 증폭되는지 확인. 집계 전 grain과 필요한 grouping key·NULL·중복/분모·time window를 정한다. WHERE의 outer join 오른쪽 필터는 null-extended row를 제거할 수 있음. NOT IN과 NULL의 three-valued logic; NOT EXISTS가 원하는 의미인지 확인. COUNT(*)와 COUNT(col), SUM(empty)·COALESCE의 의미 차이. DISTINCT는 증폭 원인을 가릴 수 있다. 정확한 키/조건/집계 선행으로 해결.
## 2. 조건부 최적화
sargable range는 일반 B-tree 후보이나 expression index/generated column/engine optimizer가 함수 술어를 지원할 수 있다. 실행계획과 데이터 분포를 확인. offset은 작은 목록/임의 페이지에 유효, keyset은 안정된 정렬/tie-breaker 및 동시 변경 계약 필요. window functions의 frame, tie 처리, NULL sort·방언 차이, 날짜 경계와 timezone. query 수정 시 정답 데이터와 계획/실측 둘 다 비교. [PG transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)은 concurrent pagination/조회 snapshot의 한 구현 참고.
## 3. 비교 실물
거래 2건과 거래별 태그 여러 개를 join하여 금액이 중복 합산되는 반례, NULL 있는 anti-join, 동률 정렬. 작은 독립 계산값으로 expected 정의. [공유 fixture](../../../docs/refactoring-plan-v2/staging/examples/data_contract_fixtures.py)는 SQLite에서 join/NULL/정렬 일부 검증. 실제 대상 엔진/버전의 SQL 의미 및 비용은 별도.
