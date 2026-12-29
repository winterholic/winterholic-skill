# 트랜잭션 경계와 컨텍스트
## 프록시와 업무 경계
constructor injection은 필수 의존성과 테스트 가능성을 드러내는 기본 후보. optional/setter/configuration/factory의 적합성을 판단; 순환 의존을 주입 방식만 바꿔 감추지 않는다. [Spring @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html): 기본 proxy mode는 외부 호출을 가로채고 self-invocation은 별도 intercept되지 않는다. weaving/프로그램적 트랜잭션 등 다른 모드는 별도. proxy 타입/메서드 visibility·final 및 실제 bean/context를 확인. 
## 실패와 부수효과
REQUIRED/REQUIRES_NEW/NESTED의 실제 manager 지원·rollback-only/connection budget·savepoint를 확인. inner failure를 catch해도 outer commit 가능성을 당연시하지 않는다. checked/runtime 예외 rollback 규칙과 명시 설정·실제 version. DB transaction 안 외부 요청은 DB rollback으로 복구되지 않는다. 업무 불변식/commit 후 이벤트·outbox 등 선택, timeout/locking 및 중복. readOnly는 최적화 hint/manager 동작과 권한/쓰기 금지 계약을 구분. @Async/별도 thread/reactive context 경계를 동일 transaction 전파로 가정하지 않는다.
## 검증
실제 context의 proxy call/self call, rollback/commit, propagation, concurrent update, 외부 side effect, pool starvation, transaction 완료 후 작업. mock 단위 테스트만으로 transaction 동작 입증 금지. Spring/JDK/DB/manager version·SQL/트랜잭션 관측 증거. 실제 통합 실행 전 미검증.
