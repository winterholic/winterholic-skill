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
실제 JDK/빌드 도구와 동등성/컬렉션·취소·동시 요청·자원 해제 테스트. 가상 스레드와 기존 모델은 동일 부하·외부 제한·JFR/latency/실패로 비교. 이번 Java 실제 컴파일/부하는 NOT_RUN.
