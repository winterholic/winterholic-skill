# Django ORM과 트랜잭션의 실제 실행
2026-12-31 · 전문 판단
[Django transactions](https://docs.djangoproject.com/en/dev/topics/db/transactions/) 공식 발췌: atomic과 savepoint, on_commit은 성공한 외부 commit 이후 실행, rollback된 savepoint의 callback 제외. dev 문서이므로 실제 버전 확인.
## ORM과 정합
QuerySet lazy 평가, slicing/iteration/serialization가 SQL을 유발할 수 있다. select_related는 주로 단일 관계 join, prefetch_related는 별도 조회와 조립; N+1 줄여도 행 폭발/메모리 고려. F expression/conditional update는 일부 경쟁 방지에 유효, 복합 invariant에는 제약/lock/격리 선택. select_for_update는 DB별 지원 및 transaction 필요.
## 트랜잭션
atomic 내부 DB 오류를 삼키면 transaction이 깨진 상태에서 쿼리를 이어갈 수 있다. 필요한 savepoint 경계 밖에서 처리. in-memory 모델 필드는 rollback으로 자동 복구되지 않는다. cache/메일 등은 on_commit 후 처리; callback 실패가 이미 commit한 데이터까지 되돌리지 않는다. durable delivery는 outbox 등을 검토. TestCase의 감싸는 transaction과 TransactionTestCase/on_commit capture의 차이 확인.
## 변경
expand→backfill→switch→contract, migration 코드와 데이터량·lock·구/신 배포 호환. 작은 앱은 단순 model/view부터; 과도한 service/repository 강제 금지. 실제 DB에서 query count/rollback/migration/concurrency 실행. Django 설치 없음; 이번 SQLite 테스트를 Django 통과로 세지 않는다.

## v3 판단 — 커밋 경계와 조회 예산
[Django 5.2 transactions](https://docs.djangoproject.com/en/5.2/topics/db/transactions/)의 savepoint/on_commit 계약 기준. 주문 저장 → 외부 알림: atomic 안에서 발송하면 rollback된 주문이 발송될 수 있다. on_commit은 이를 피하지만 commit 직후 프로세스가 사라지면 전달 보장이 없다. 알림 유실 불허라면 주문과 durable outbox를 같은 DB 트랜잭션에 기록하고 relay를 별도로 운영. 반대로 실패해도 재생성 가능한 캐시 무효화는 별도 복잡한 outbox의 필요성을 평가한다. callback 예외는 이미 성공한 commit을 되돌리지 않는다. 중첩 atomic의 내부 rollback으로 등록된 callback이 제외되는 경우를 테스트한다.
조회: 동일 QuerySet이 평가되면 cache를 활용할 수 있으므로 exists→전체 순회는 오히려 추가 round trip이 될 수 있다. select_related는 join으로 단일 관계, prefetch는 별도 쿼리와 메모리 조립; 페이지 크기·fanout·실제 SQL·메모리를 관측하고 결정. prefetch 이후 관계에 다른 filter를 걸면 별도 쿼리 가능.
반례/검증: 공용 SQLite probe의 outbox rollback/중복/조건부 update는 업무 계약만 재현. 실제 Django TestCase의 외부 transaction, captureOnCommitCallbacks, TransactionTestCase, 운영 DB의 lock/격리, migration은 설치 환경에서 별도 실행해야 한다.
