# Kotlin의 경계와 coroutine 수명
2026-12-31 · 전문 판단
[Kotlin Cancellation and timeouts](https://kotlinlang.org/docs/reference/coroutines/cancellation-and-timeouts.html) 공식 발췌: 협력적 취소, 자식 종료 대기, CancellationException 재전파. suspend는 자동으로 background thread에서 실행되지 않는다.
## 타입과 값
Java platform type은 수신 경계에서 nullable/nonnull 계약을 명시하고 검증. val은 참조 재할당 방지이지 객체 깊은 불변 아님; read-only List는 실제 mutable backing을 공유할 수 있다. data class copy도 얕은 복사. !!는 외부 입력 대신 불변식이 검증된 드문 경우에 한정.
## 구조적 동시성
coroutineScope는 자식 실패 전파, supervisorScope는 자식 실패 격리(각 실패 처리 필요). Dispatchers 선택은 blocking I/O/CPU/UI 및 실제 라이브러리 지원 기준. withTimeout 취소는 cooperative; CPU 루프의 취소 확인 및 finally cleanup. runCatching/넓은 catch에서 cancellation 삼키지 않는다. Mutex/Channel/Flow의 buffer, conflation, replay는 데이터 유실/순서 계약에 맞춤.
## 검증
runTest 및 테스트 dispatcher의 가상 시간은 실제 스레드 경합을 대체하지 않는다. Java 상호운용·cancel·lifecycle·병렬 작업 통합 검사. Android 플랫폼 후보는 검증 대기이며 일반 자동 호출 금지. Kotlin compiler/coroutine 실제 실행 미수행.
