# SQL: 행의 의미를 보존하는 쿼리 검증

PostgreSQL 19 Row and Array Comparisons S03(39–55행)은 NOT IN에서 비교 결과가 UNKNOWN이 되는 조건을 명시한다. NULL이 있는 집합을 배제할 때 NOT EXISTS는 흔한 대안이지만, 왼쪽 NULL을 포함해야 하는지 등 업무 조건부터 명시한다.

## 금액을 합산하는 실제 반례
주문 A=100, B=100, A의 태그 2개, B의 태그 1개. tag JOIN 후 SUM(amount)=300. SUM(DISTINCT amount)=100이므로 DISTINCT로 중복을 제거하는 처방도 잘못이다. 주문 단위의 합계=200. 관계가 존재하는지만 검사하는 semijoin/EXISTS, 키별 선행 집계, 필요에 맞는 join을 선택. child 속성을 함께 집계한다면 child의 grain과 중복 정책을 따로 정한다.
- LEFT JOIN에서 child 조건을 WHERE에 놓을 때 누락되는 부모의 의미, NULL과 0, COUNT(*)와 COUNT(column), 빈 집합의 집계를 구별.
- window frame와 tie 처리: 정렬에 stable tie-breaker를 추가할지 peer group을 유지할지 업무 정의. keyset pagination은 정렬/NULL/데이터 변경과 snapshot 계약을 정한다.
- 인덱스보다 먼저 쿼리 결과의 독립 oracle, grain·행수·합계/중복을 검사. 실제 plan의 estimate/actual·loops·buffer·spill·lock과 workload를 비교. EXPLAIN 없이 모든 변경을 금지하지 말고 관측하지 못한 비용을 명시.

## 실물
data_runtime_contracts.py에서 SQLite join fanout, 동일 금액 DISTINCT의 오류, EXISTS 합계, NULL anti-join, 시점별 revision을 실제 SQL로 실행했다. PostgreSQL/MySQL plan 및 운영 성능은 NOT_RUN.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
실제 10만 행에서 동일한 독립 oracle 결과와 강제 실행 계획(SCAN/SEARCH)을 확인했다. 선택적인 warm read의 비용만 비교했으므로 인덱스 유지·쓰기/저장·다른 분포 및 엔진별 최적화는 별도다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
