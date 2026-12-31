# 현대 Java — record/sealed/패턴 매칭/가상 스레드·8→25 대응표 (SKILL.md 비중복)

## 8→25 관용구 대응표 (옛 코드를 읽고 새 코드를 쓰기)

| Java 8 시절 | Java 21~25 |
|---|---|
| POJO + getter/equals 수동 | `record` |
| 타입별 instanceof + 캐스팅 체인 | `sealed` + 패턴 매칭 `switch (e) { case Tick t -> ...; case Halt h -> ... }` (default 없이 완전성 검사) |
| 익명 클래스 콜백 | 람다·메서드 참조 (8부터지만 여전히 혼재) |
| `new Thread()`/풀 튜닝 (I/O) | 가상 스레드 executor |
| null 체크 사다리 | `Optional` 반환 + `Objects.requireNonNull(x, "msg")` 진입 검증 |
| 문자열 연결 SQL/JSON | 텍스트 블록 `"""` |
| 명시 타입 장황 선언 | `var` (지역, 우변이 자명할 때만 — 가독성 우선) |
| 외부 라이브러리 HTTP | `java.net.http.HttpClient` (11+, 타임아웃 명시 의무는 동일) |

## record 심화

```java
record Candle(String code, LocalDate day, long close) {
    Candle {                                  // compact constructor - 검증 지점
        Objects.requireNonNull(code);
        if (close < 0) throw new IllegalArgumentException("close < 0: " + close);
    }
    long won() { return close; }              // 파생 메서드 자유
}
```

- 검증은 compact constructor에 — 생성 시 선언한 조건 검증(깊은 불변/모든 도메인 유효성 자동 보장 아님)(dev-ddd 값 객체의 Java 구현).
- 컬렉션 필드는 생성자에서 `List.copyOf(items)` — record여도 참조 필드의 가변성은 직접 막아야 한다.
- JPA 엔티티로는 못 쓴다(기본 생성자·프록시 요구) — DTO·도메인 값에 쓰고 엔티티는 dev-spring-jpa 규칙.

## sealed + 패턴 매칭 표준형

```java
sealed interface MarketEvent permits Tick, Halt, Resume {}

String describe(MarketEvent e) {
    return switch (e) {
        case Tick t -> "tick " + t.code();
        case Halt h -> "halted " + h.code();
        case Resume r -> "resumed " + r.code();
    };  // 새 변형 추가 -> 여기 컴파일 에러 = 처리 누락 불가능
}
```

default를 넣는 순간 완전성 검사가 꺼진다 — 정말 "나머지 전부 동일 처리"일 때만.

## 가상 스레드 사용 규칙 (21+)

```java
try (var ex = Executors.newVirtualThreadPerTaskExecutor()) {
    List<Future<Quote>> fs = codes.stream().map(c -> ex.submit(() -> fetch(c))).toList();
    ...
}
```

- **풀링하지 않는다** — 가상 스레드는 1작업 1스레드가 설계 의도(만들고 버린다).
- 피닝은 JDK별: 21~23 monitor 안 blocking에서 발생할 수 있고 24+ JEP491 개선은 기존 SKILL의 버전별 설명 참조. 실제 JFR/버전 확인 후 필요한 경우에만 lock 변경. 진단 플래그도 버전별 지원 확인.
- CPU 바운드의 CPU 처리량이 virtual thread만으로 늘지 않는다. 코어/작업·메모리와 실제 executor 제한을 측정.
- ThreadLocal 남용 코드와 궁합 나쁨(수백만 스레드 × ThreadLocal) — ScopedValue(25 시점 상태 확인 필요)가 후속.

## 스트림 컬렉터 레시피

```java
Map<String, List<Candle>> byCode = candles.stream().collect(groupingBy(Candle::code));
Map<String, Long> lastClose = candles.stream()
    .collect(toMap(Candle::code, Candle::close, (a, b) -> b));   // merge 함수 - 키 중복 IllegalState 방지
double avg = candles.stream().mapToLong(Candle::close).average().orElse(0);
```

- 중복 키가 불변식 위반이면 toMap의 예외 유지. 합치기가 도메인 계약이면 명시적 merge(순서/결정성/병렬 결합 검증).
- 스트림 안 검사 예외는 시그니처 지옥 — 그 지점만 루프로 풀거나 언체크 래핑 헬퍼.
