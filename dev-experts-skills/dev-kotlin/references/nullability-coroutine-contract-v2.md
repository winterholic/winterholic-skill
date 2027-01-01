# Kotlin의 경계와 coroutine 수명
2026-12-31 · 전문 판단
[Kotlin Cancellation and timeouts](https://kotlinlang.org/docs/reference/coroutines/cancellation-and-timeouts.html) 공식 발췌: 협력적 취소, 자식 종료 대기, CancellationException 재전파. suspend는 자동으로 background thread에서 실행되지 않는다.
## 타입과 값
Java platform type은 수신 경계에서 nullable/nonnull 계약을 명시하고 검증. val은 참조 재할당 방지이지 객체 깊은 불변 아님; read-only List는 실제 mutable backing을 공유할 수 있다. data class copy도 얕은 복사. !!는 외부 입력 대신 불변식이 검증된 드문 경우에 한정.
## 구조적 동시성
coroutineScope는 자식 실패 전파, supervisorScope는 자식 실패 격리(각 실패 처리 필요). Dispatchers 선택은 blocking I/O/CPU/UI 및 실제 라이브러리 지원 기준. withTimeout 취소는 cooperative; CPU 루프의 취소 확인 및 finally cleanup. runCatching/넓은 catch에서 cancellation 삼키지 않는다. Mutex/Channel/Flow의 buffer, conflation, replay는 데이터 유실/순서 계약에 맞춤.
## 검증
runTest 및 테스트 dispatcher의 가상 시간은 실제 스레드 경합을 대체하지 않는다. Java 상호운용·cancel·lifecycle·병렬 작업 통합 검사. Android 플랫폼 후보는 검증 대기이며 일반 자동 호출 금지. Kotlin compiler/coroutine 실제 실행 미수행.

## v3 판단 보강 — 취소 후에도 남는 일
[Kotlin cancellation and timeouts](https://kotlinlang.org/docs/reference/coroutines/cancellation-and-timeouts.html), [withTimeout API](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-timeout.html). Job의 cancel은 요청, cancelAndJoin은 해당 자식의 종료를 관측하는 경계다. CPU 루프와 blocking 호출은 협력적 중단 가능 여부를 따로 확인한다. CancellationException을 일반 오류 복구로 변환하면 의도한 종료가 깨질 수 있다. finally의 비중단 정리는 일반적으로 실행되지만 취소 상태에서 suspend하는 필수 정리는 짧고 제한된 별도 정리 계약을 요구한다. timeout과 외부 작업 완료가 경합하면 caller가 결과를 받기 전에 timeout이 발생할 수 있다. 외부 주문/저장은 결과 미확정 상태로 취급하고 조회·멱등성 계약으로 확인한다.
val, List, data class copy의 읽기 전용 표면과 실제 객체 그래프의 불변성을 혼동하지 않는다. 전달받은 리스트의 다른 alias가 변경할 수 있으면 snapshot이 필요한지 결정하고, 원소 자체가 mutable이라면 얕은 복사로는 부족하다.
실행 근거: v3 pilots/w5-language-contracts/CoroutineContracts.kt, Kotlin JVM 1.9.0/JRE 21/로컬 번들 coroutines에서 취소·finally 완료와 리스트 alias/snapshot 확인. Android lifecycle 및 현재 최신 kotlinx.coroutines 검증은 미실행.
