# Go의 동시 작업은 종료 경로부터 설계
2026-12-31 · 전문 판단
[Canceling in-progress operations](https://go.dev/doc/database/cancel-operations) 공식 발췌: 요청 Context를 DB 작업에 전달, 파생 deadline의 cancel 호출. 실제 driver가 취소를 지원하는지 검증.
## 경계
Context는 첫 인자로 전달하고 request cancellation/deadline을 덮어쓰지 않는다. 업무 인자를 context value로 숨기지 않는다. producer가 더 이상 send하지 않는 시점에 channel을 닫을 소유자 결정; 다중 producer는 coordinator. nil channel의 동작과 closed channel receive를 구별. receiver 중단 시 producer도 종료할 경로 필요. select에서 ctx.Done을 확인해 막힌 send/receive 해제.
## 값·공유
slice는 backing array를 공유할 수 있고 append는 용량에 따라 새 배열을 할당. API가 소유권을 가져가는지 읽기 전용인지 명시. typed nil을 interface에 넣으면 interface 자체는 nil이 아닐 수 있음. 오류 wrapping은 errors.Is/As와 의미 보존. Mutex/atomic/channel은 하나의 불변식을 기준으로 선택, 단순 카운터와 복합 상태 구분.
## 검증
동시성 테스트는 barrier/완료 신호, context 취소와 bounded wait; sleep 기반 통과 금지. go test -race ./...는 실행한 경로의 data race 검출이지 모든 deadlock/leak 검증 아님. pprof goroutine/heap/block profile·측정 조건 확인. Go 실제 toolchain/부하 NOT_RUN.

## v3 판단 보강 — 종료와 데이터 소유권의 관찰 가능한 계약
[Go 공식 pipeline 해설](https://go.dev/blog/pipelines), [Context](https://go.dev/blog/context)를 바탕으로, downstream이 첫 결과만 읽거나 오류로 조기 종료하는 경우를 정상적인 수명 경로로 다룬다. 각 stage는 입력 종료(수신의 ok 확인), 출력 막힘(취소와 send를 함께 select), 처리 함수 내부의 취소 지원, 자신의 output close 및 join 완료를 별개로 설계한다. 여러 sender가 있는 채널의 close는 전체 sender 종료를 관측한 coordinator만 수행한다. buffer는 일시적인 속도 차이 완충이며 소비자가 영구 중단하는 경우를 해결하지 않는다. 취소 신호 발행은 worker 종료 증명이 아니다. 종료 신호를 실제로 기다리고, 취소 후 side effect의 상태도 따로 확인한다.
닫힌 채널에서 단일 값 수신은 zero value를 반복 반환한다. zero가 유효한 값이라면 v, ok를 반드시 분리한다. slice append는 capacity 여유가 있으면 기존 backing array를 공유할 수 있으므로 API 경계에서 독립 snapshot이 필요한지 결정하고 명시 복사한다. 작은 데이터를 복사하는 비용과 큰 배열의 일부만 보유해서 발생하는 메모리 보유 비용을 비교한다.
실행 근거: v3 pilots/w5-language-contracts/ownership_test.go, Go 1.23.2 race 모드에서 취소·채널 종료·slice alias 2 tests 통과. 전체 production pipeline이나 미래 Go 버전 보증은 아니다.
