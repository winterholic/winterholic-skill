# Java 값과 동시성의 계약
2026-12-31 · 전문 판단
[Virtual Threads](https://dev.java/learn/api/virtual-threads/) 공식 발췌: Java 21 final, blocking I/O 중심의 많은 동시 작업에 유용. CPU 자체 가속이나 외부 리소스 무제한 접근이 아니다.
## 값 모델
record는 얕은 불변; mutable List/array 구성요소는 defensive copy/노출 정책 필요. equals/hashCode는 쌍으로, hash key의 동등성에 참여하는 상태는 넣은 뒤 변경 금지. BigDecimal의 equals와 compareTo는 scale에 따라 결과가 다를 수 있어 금액 정규화 계약 결정. Optional은 반환에서 주로 유용하나 모든 내부 구조에서 금지되는 언어 규칙은 아니다.
## 실행
virtual thread를 pool처럼 재사용하지 않고 작업당 생성하는 모델을 검토; DB pool·외부 API 등 실제 제한 자원은 semaphore/queue로 제어. JDK 21과 이후 pinning 개선 차이, ThreadLocal 비용, JFR/stack 관측. interrupt는 협력 취소; catch InterruptedException 후 재전파하거나 호출 계약에 맞춰 interrupt flag 복구. CPU 병렬은 core/스케줄링/메모리 제한.
## 예외/리소스
try-with-resources에서 close 실패와 suppressed exception을 구분. Stream lazy evaluation과 재사용 불가, side effect를 병렬 stream에 섞지 않는다. checked/unchecked 선택은 호출자가 회복 가능한지 및 API 생태계와 일관성.
## 검증
실제 JDK/빌드 도구와 동등성/컬렉션·취소·동시 요청·자원 해제 테스트. 가상 스레드와 기존 모델은 동일 부하·외부 제한·JFR/latency/실패로 비교. 2027-01-01 Java 21 실제 컴파일/실행의 좁은 계약 검증 PASS. 실제 서비스 부하와 JDK 24+ pinning은 NOT_RUN.

## v3: 값의 동일성, 소유권, 평가 시점
Oracle Java 21 Record API의 shallow immutability 및 component access/equality 계약을 직접 확인. record의 final field는 참조 재할당을 막을 뿐 참조 대상의 변경을 막지 않는다. 생성자에서 List.copyOf는 외부 list의 후속 구조 변경을 차단하는 unmodifiable snapshot이며, list element가 mutable이면 내부 변경은 여전히 가능. null element 거부와 snapshot/view 차이도 API에 명시. Collections.unmodifiableList는 기존 list를 감싼 view라 원본 변경이 관찰될 수 있음. 배열은 default equals에서 참조 동등성을 사용: 같은 원소를 가진 다른 배열의 record가 같지 않을 수 있다. array copy만 해도 equals/hashCode 내용 계약까지 고쳐지는 것이 아님; 구성요소를 List/immutable value로 모델링하거나 내용 동등성과 hash 및 방어 복사를 명시. record에 민감한 값이 들어가면 자동 toString/로그도 점검. HashMap key는 equals/hashCode 참여 상태가 바뀌지 않아야 하고 record가 이를 자동 보장하지 않는다.
Optional.orElse의 인자는 호출 전에 평가되어 present인 경우도 부작용/비용 발생. orElseGet supplier는 필요할 때 실행. 데이터 없음, 요청 오류, 접근권한 없음과 빈 값은 별도의 도메인 결과일 수 있음. 모두 Optional.empty로 숨기지 않는다.
## v3: 실행과 자원의 서로 다른 수명
Java 21 virtual thread는 blocking I/O 대기에 유용하나 CPU 가속 장치나 외부 연결 증설이 아니다. per-task executor는 작업을 생성하는 선택이고 DB pool, 제한 API, 메모리·입장 queue, timeout과 retry는 별도의 backpressure 계약. semaphore는 동시 수행 중인 작업 수를 제한하지만 대기 task 수까지 제한하지는 않는다; admission/queue 크기와 거부/취소/종료 정책 별도. rate limit(시간당 요청)과 concurrency cap(동시 진행)은 다름. permit은 acquire 성공 이후 finally에서 반환, interrupt를 무시하면 자원 해제나 작업 종료가 늦어질 수 있다. executor.close가 모든 작업 종료를 기다릴 수 있으므로 무한대기 작업을 그대로 방치하지 않음. Future.get 실패와 작업 수명은 분리한다. 이미 외부에 발생한 효과를 interrupt가 롤백하지 않는다.
JDK 21~23 monitor pinning과 JDK 24 JEP 491 이후 동작 차이: 버전/의존 라이브러리 및 실제 JFR 관측을 전제로 선택. JDK23 Oracle 문서의 pinning/trace는 직접 관련 발췌 확인. JEP491 본문 접속 실패, 현행 저장소의 버전별 설명을 보존하되 24+ 실측으로 주장하지 않는다.
## 실제 재현과 한계
[RuntimeContracts.java](../../../docs/refactoring-plan-v3/pilots/language-runtime-contracts/RuntimeContracts.java): shallow record vs snapshot, 별도 배열 동등성, eager/lazy Optional, 12 virtual-thread tasks 및 semaphore cap 2, 완료/permit 반환. 실제 OpenJDK 21.0.12.1 javac/java PASS. synthetic sleep이며 DB/네트워크/CPU 처리량·메모리·pinning·부하 분포·프레임워크 미검증. 외부 원전: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html (2027-01-01 본문 확인), https://docs.oracle.com/en/java/javase/23/core/virtual-threads.html (관련 발췌), https://openjdk.org/jeps/491 (기존 참조, 이번 전문 미확인).
