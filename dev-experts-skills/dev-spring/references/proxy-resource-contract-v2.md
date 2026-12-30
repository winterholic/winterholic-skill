# Spring의 런타임 경계
2026-12-31 · 전문 판단
[Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) 및 [rollback rules](https://docs.spring.io/spring/reference/7.0/data-access/transaction/declarative/rolling-back.html) 공식 발췌: 기본 proxy mode의 self-invocation은 advice 적용 대상이 아니다. AspectJ/실제 proxy 유형·메서드 visibility·설정에 따라 차이.
## 트랜잭션
annotation은 metadata이며 호출이 실제 transaction manager를 거치는지 관측. 기본 rollback은 일반적으로 unchecked exception/Error, checked exception은 설정/버전에 따라 별도. 예외를 삼키거나 반환값으로 바꿀 때 rollback 계약 검토. REQUIRED의 공유 물리 transaction과 rollback-only, REQUIRES_NEW의 독립 transaction/추가 connection, NESTED의 savepoint/manager 지원 구분. readOnly는 힌트일 수 있어 쓰기 금지 보장 아님.
## 경계와 자원
생성자 DI는 필수 의존성 표현에 유용, factory/optional injection 등 정당한 예외 허용. singleton bean에 요청별 mutable 상태 보관 금지. thread-bound transaction은 임의 async thread로 전달되지 않는다; reactive transaction은 별도 context 모델. 외부 HTTP/메일은 DB rollback과 별개. commit 후 callback도 내구성/실패 재처리 보장 아님. 필요하면 outbox.
## 검증
실제 Spring context와 DB에서 proxy 경유 호출, self-invocation, checked/unchecked rollback, propagation, pool 제한, transaction 종료 이후 side effect의 실패 검증. 단순 unit/mock으로 프록시 동작 증명 금지. 이번 Spring 런타임/DB는 미실행.
