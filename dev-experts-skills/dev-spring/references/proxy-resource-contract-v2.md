# Spring의 런타임 경계
2026-12-31 · 전문 판단
[Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) 및 [rollback rules](https://docs.spring.io/spring/reference/7.0/data-access/transaction/declarative/rolling-back.html) 공식 발췌: 기본 proxy mode의 self-invocation은 advice 적용 대상이 아니다. AspectJ/실제 proxy 유형·메서드 visibility·설정에 따라 차이.
## 트랜잭션
annotation은 metadata이며 호출이 실제 transaction manager를 거치는지 관측. 기본 rollback은 일반적으로 unchecked exception/Error, checked exception은 설정/버전에 따라 별도. 예외를 삼키거나 반환값으로 바꿀 때 rollback 계약 검토. REQUIRED의 공유 물리 transaction과 rollback-only, REQUIRES_NEW의 독립 transaction/추가 connection, NESTED의 savepoint/manager 지원 구분. readOnly는 힌트일 수 있어 쓰기 금지 보장 아님.
## 경계와 자원
생성자 DI는 필수 의존성 표현에 유용, factory/optional injection 등 정당한 예외 허용. singleton bean에 요청별 mutable 상태 보관 금지. thread-bound transaction은 임의 async thread로 전달되지 않는다; reactive transaction은 별도 context 모델. 외부 HTTP/메일은 DB rollback과 별개. commit 후 callback도 내구성/실패 재처리 보장 아님. 필요하면 outbox.
## 검증
실제 Spring context와 DB에서 proxy 경유 호출, self-invocation, checked/unchecked rollback, propagation, pool 제한, transaction 종료 이후 side effect의 실패 검증. 단순 unit/mock으로 프록시 동작 증명 금지. 이번 Spring 런타임/DB는 미실행.

## v3 물리 transaction과 논리 scope
Spring reference의 REQUIRED에서 method마다 logical scope가 생길 수 있으나 하나의 physical transaction에 참여한다. inner scope의 rollback-only가 outer의 실제 commit을 불가능하게 만들면 outer가 정상 반환하더라도 호출자는 UnexpectedRollbackException을 관찰할 수 있다. outer와 같은 메서드에서 catch한 예외가 언제나 이 결과를 낳는 것은 아님. inner proxy가 예외를 관찰했는지, rollback rule과 resource failure, manager 상태에 의존한다. 참여 scope의 isolation/timeout/readOnly가 기존 transaction을 임의 변경하지 않는다. validateExistingTransaction 옵션 및 manager별 정책 확인.
REQUIRES_NEW는 outer resource를 유지한 채 독립 transaction을 시작할 수 있다. outer가 실패해도 inner의 commit은 살아남으며 outer 미커밋 row를 inner가 보지 못하거나 lock 대기하는 문제가 생길 수 있다. N개 outer가 각 연결을 가지고 inner 추가 연결을 기다리는 경우 pool 고갈. N+1은 단순 1단 중첩의 진행 가능성 출발점이지 모든 동시·중첩·lock 시나리오의 충분조건 아님. NESTED는 보통 JDBC savepoint 기반으로 동일 물리 transaction 안에서 부분 rollback; JPA persistence context의 메모리 변경까지 savepoint가 복원한다고 가정하지 않는다. 실제 manager/driver 지원 확인. @TransactionalEventListener AFTER_COMMIT은 commit 결과에 맞춰 실행하는 선택이지 내구성·publish 성공 보장 아님. 외부 효과와 DB rollback을 동일시하지 않는다.
통합 검증 설계: 실제 Spring-managed proxy bean과 동일 target의 self-call 비교; outer 없음/있음에서 transaction 활성과 DB 최종 상태; inner REQUIRED 실패 후 outer catch 및 rollback-only; REQUIRES_NEW 성공 후 outer 실패와 pool/lock; checked/unchecked/global rollback policy; flush/commit constraint failure, test-managed tx 없이 운영 호출 검증. Annotation 탐지나 mock repository만으로 증명하지 않는다. [공통 실험](../../../docs/refactoring-plan-v3/pilots/backend-contracts/README.md)은 FastAPI/SQLite에서 DB commit·receipt·outbox 원자성과 재전송을 확인한 별도 사례다. Spring/Java transaction manager 실행 아님.
공식 https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html 및 https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html (조회 시 7.1.1로 표시, 2027-01-01 관련 본문 직접 확인); 설치 버전에 맞춰 다시 대조. 실제 Spring context/DB/동시 부하 NOT_RUN.

## W7 정합성 교정
[Spring transaction-bound events](https://docs.spring.io/spring-framework/reference/7.0/data-access/transaction/event.html)에서 AFTER_COMMIT은 commit phase에 연결된 호출 시점이지 durable 전달 장치가 아니다. 필수 효과는 업무 상태와 outbox를 원자적으로 저장하고 별도 worker의 receipt·재처리 경로 설계. listener에서 별도 DB 기록 시 transaction 경계 및 전파를 실제 환경에서 검증. readOnly는 manager/provider 계약을 확인한다. Spring 런타임 미실행.
