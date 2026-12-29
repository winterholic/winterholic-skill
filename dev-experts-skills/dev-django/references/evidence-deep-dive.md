# Django: transaction의 끝과 후속 작업의 신뢰성

Django 5.2 transaction 문서(S06,55–69,232–258,260–270행)는 autocommit, ATOMIC_REQUESTS, nested savepoint의 callback 취소, on_commit 실행 시점 및 TestCase의 특성을 설명한다.

## 업무 계약
예: 주문을 저장하고 후속 메시지를 전달한다. on_commit은 성공 commit 전 알림을 막는 데 유용하지만 callback이 실패해도 이미 저장된 주문은 되돌리지 않는다. commit 이후 프로세스 종료까지 고려해 반드시 수행해야 하는 작업이라면 durable outbox/queue 및 idempotent consumer 등의 계약을 검토한다. transaction 내부의 외부 I/O와 긴 lock을 무조건 유지하지 않는다.
nested atomic 안에서 발생한 오류는 해당 savepoint에서 rollback되고 그 구간 callback은 실행되지 않을 수 있다. 외부 block의 처리와 구분. ATOMIC_REQUESTS는 전체 미들웨어/stream 생성의 모든 실행을 포괄한다고 가정하지 않는다.
QuerySet은 평가와 결과 재사용을 구분. 관계 prefetch는 실제 query 수·row 수·큰 IN·메모리·query 간 일관성으로 판단. 여러 join의 aggregate 중복과 pagination의 root grain을 독립 기대값으로 확인.

## 검증
TestCase는 outer transaction rollback으로 실제 on_commit이 실행되지 않을 수 있으므로 captureOnCommitCallbacks 또는 TransactionTestCase를 목적에 맞게 선택. 실제 rollback/savepoint/on_commit, query count, migration 및 target backend 경쟁 갱신을 확인한다. 현재 Django 미설치: ORM/DB integration NOT_RUN. 이전 SQLite fixture는 Django runtime의 증거가 아니다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
