# Django ORM과 트랜잭션의 실제 실행
2026-12-31 · 전문 판단
[Django transactions](https://docs.djangoproject.com/en/dev/topics/db/transactions/) 공식 발췌: atomic과 savepoint, on_commit은 성공한 외부 commit 이후 실행, rollback된 savepoint의 callback 제외. dev 문서이므로 실제 버전 확인.
## ORM과 정합
QuerySet lazy 평가, slicing/iteration/serialization가 SQL을 유발할 수 있다. select_related는 주로 단일 관계 join, prefetch_related는 별도 조회와 조립; N+1 줄여도 행 폭발/메모리 고려. F expression/conditional update는 일부 경쟁 방지에 유효, 복합 invariant에는 제약/lock/격리 선택. select_for_update는 DB별 지원 및 transaction 필요.
## 트랜잭션
atomic 내부 DB 오류를 삼키면 transaction이 깨진 상태에서 쿼리를 이어갈 수 있다. 필요한 savepoint 경계 밖에서 처리. in-memory 모델 필드는 rollback으로 자동 복구되지 않는다. cache/메일 등은 on_commit 후 처리; callback 실패가 이미 commit한 데이터까지 되돌리지 않는다. durable delivery는 outbox 등을 검토. TestCase의 감싸는 transaction과 TransactionTestCase/on_commit capture의 차이 확인.
## 변경
expand→backfill→switch→contract, migration 코드와 데이터량·lock·구/신 배포 호환. 작은 앱은 단순 model/view부터; 과도한 service/repository 강제 금지. 실제 DB에서 query count/rollback/migration/concurrency 실행. Django 설치 없음; 이번 SQLite 테스트를 Django 통과로 세지 않는다.
