# 값 의미와 JVM 실행 판단
record는 얕은 값 표현에 유용하나 mutable member의 깊은 불변성을 보장하지 않는다. equals/hashCode와 collection key mutation, defensive copy, BigDecimal scale/compareTo vs equals, 시간대/Instant/LocalDate의 도메인 의미. Optional의 반환 외 사용도 실제 serialization/framework/public contract에 따라 판단; null 자체를 기계적으로 모두 Optional로 바꾸지 않는다. 예외는 호출자 복구/업무 결과/시스템 장애·원인 보존·자원 정리로 설계.
## runtime
객체 allocation·GC·JIT warmup·boxing·collection 선택·lock·blocking I/O를 구분. stream은 표현적 처리에 유용하지만 primitive boxing·parallel workload·side effect/order 확인. 가상 스레드는 blocking I/O 중심 동시 작업의 thread 비용을 줄이는 후보이며 CPU 병렬도/DB connection/remote quota를 늘려주지 않는다. JDK별 pinning 등 runtime 변화는 [JEP 444](https://openjdk.org/jeps/444), [JEP 491](https://openjdk.org/jeps/491) 원문/실제 JDK에서 확인(전문 조사 후속). thread-local 및 작업별 자원 수명, interruption/cancellation.
## 실측
JDK/flags/GC·heap·warmup·input distribution·동시성 및 latency/throughput/memory를 기록. microbench는 JIT dead-code elimination 등을 고려(JMH 후보), 실제 app bottleneck과 구별. 합성 record fixture는 값/정밀도/복사 계약만 검증. 가상 스레드/GC 성능 미실행이면 보장하지 않는다.
