# JVM 값 계약과 동시성의 실제 비용

## 값과 참조의 불변식
record는 멤버의 참조를 바꾸지 못하게 하는 값 표현이지 멤버 객체까지 불변으로 만들지는 않는다. mutable list를 전달받는 record는 소유권이 외부에 남을 수 있다. canonical constructor에서 List.copyOf로 복사할 수 있지만 원소가 가변이면 그 원소는 공유된다. null을 허용해야 하는 업무 계약도 고려한다. hash 기반 collection의 key는 equals/hashCode에 관여하는 값이 collection에 있는 동안 안정적이어야 한다. BigDecimal의 equals와 compareTo는 scale 처리 의미가 다르다. 금액·단위·반올림 정책을 별도로 고정한다.

## 가상 스레드와 병목
Oracle Java 21 Virtual Threads 안내(S01) 및 Loom 발표 검색 발췌(S02)는 가벼운 동시 작업과 downstream 동시성 제한을 설명한다. 가상 스레드를 pool에 넣어 재사용하기보다 task 단위 사용을 검토하고 DB connection, 원격 quota, memory budget은 별도 제어한다. I/O 대기가 많으면 throughput이 좋아질 후보이나 CPU 연산의 병렬도·단일 요청 latency 개선을 보장하지 않는다. ThreadLocal에 비싼 자원을 캐시하면 많은 스레드에서 비용이 커질 수 있다. JEP 444/491 직접 접근 실패로 이번 pass에서는 JDK24+ pinning 세부를 독립 재검증하지 못했다. 설치 JDK별 공식 문서와 JFR에서 확인하며 'pinning 해소=모든 병목 해소'가 아니다.

## 검증
JvmContracts.java: mutable record와 복사본, scale 계약, 가상 스레드 task와 semaphore 제한을 실제 JDK21에서 검증할 작은 fixture. 처리량/GC/JIT/JDK24 pinning 측정이 아니다. 실행 환경·결과는 evidence에 기록한다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
Java 21 실제 컴파일·실행으로 BigDecimal의 명시적 HALF_UP 결과와 독립 Future의 실패·계속 실행을 확인했다. Executor와 취소/종료의 경계를 함께 설계하며 Spring/가상 스레드/부하 검증은 별도다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
