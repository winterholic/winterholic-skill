# Spring 트랜잭션의 논리적 경계와 물리적 자원

Spring Framework reference(S03, lines 27–32, 42–43)는 REQUIRED가 기존 물리 transaction에 참여할 수 있으며 REQUIRES_NEW가 별도 자원을 획득하는 경우 connection pool 고갈 위험이 있다고 설명한다.

## 실제 호출 계약
외부 proxy 진입, self invocation, 직접 new로 만든 객체, AspectJ/프로그램적 transaction의 차이를 분리. 테스트에서 mock service를 호출한 것은 proxy와 DB commit 검증이 아니다. manager 선택, thread/reactive context, rollback rule, isolation, read-only hint를 확인한다. REQUIRED 안에서 실패가 rollback-only 상태를 만들면 outer에서 예외를 잡았다는 사실만으로 commit을 보장하지 않는다. NESTED는 실제 manager의 savepoint 지원이 필요하다. 외부 API 호출의 효과는 DB rollback으로 돌아가지 않는다.

## 자원 예산의 반례
outer 요청 N개가 각 connection을 잡고 동시에 REQUIRES_NEW가 추가 connection을 기다리면, pool=N에서 진행 불능이 될 수 있다. 한 층의 독립 transaction만 가정한 단순 모델에서도 N+1은 최소 진행 가능성의 후보일 뿐 latency, 추가 nesting, 다른 consumer를 보장하지 않는다. audit 기록을 독립 commit할지 업무 transaction에 넣을지 정책의 의미부터 결정한다. 장시간 I/O를 tx 안에 넣을 필요와 보상/아웃박스 대안을 비교한다.

## 실검증
Spring context 실제 bean→proxy→DB를 통한 self call, external call, checked/runtime 예외, rollback-only, pool pressure, async/context 경계 검증. 이번에는 실제 Spring dependency 및 DB integration을 실행하지 않는다. shared fixture의 pool 산술은 설명용이다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
