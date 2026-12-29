# 코루틴 소유권과 Kotlin 계약
## 선택
suspend는 호출 중단 가능성을 표현하지 별도 스레드를 보장하지 않는다. CPU-bound 작업은 적절한 dispatcher, blocking I/O는 실제 라이브러리 지원과 제한된 동시성에 맞춰 처리. coroutineScope는 자식 작업의 완료/실패를 하나의 구조로 묶고, supervisorScope는 독립 작업 실패를 분리할 후보; 실패 결과의 소비 책임은 남는다. async의 Deferred를 await하지 않고 결과를 잃지 않는다. 취소는 협력적이고 외부 요청의 부수효과를 되돌리지 않는다. CancellationException을 일반 오류로 삼켜 retry하지 않는다. finally의 자원 정리와 시간 제한, UI stale result guard.
## 타입/상태
Java platform type·직렬화·DB/네트워크 경계에서 null과 실제 계약을 검증. val은 참조 재할당 금지이지 객체 깊은 불변성 보장 아님. read-only List도 다른 소유자가 변경할 수 있다. sealed result는 오류/성공/취소의 의미를 표현할 후보. !!는 증명된 불변식이 있을 때도 진단/경계 체크와 비교한다. Android의 ViewModel/process lifecycle는 별도 native 전문 책임.
## 검증
[Kotlin structured concurrency tutorial](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html), [async](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 공식 설명 일부 확인. 정상/자식 실패/부모 취소/오래된 응답/timeout/cleanup fixture와 실제 virtual-time 테스트. race stress만으로 증명 금지. 실제 Kotlin runtime/의존성 미실행이면 언어 테스트 NOT_RUN.
