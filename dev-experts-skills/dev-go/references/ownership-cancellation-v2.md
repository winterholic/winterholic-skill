# Go의 동시 작업은 종료 경로부터 설계
2026-12-31 · 전문 판단
[Canceling in-progress operations](https://go.dev/doc/database/cancel-operations) 공식 발췌: 요청 Context를 DB 작업에 전달, 파생 deadline의 cancel 호출. 실제 driver가 취소를 지원하는지 검증.
## 경계
Context는 첫 인자로 전달하고 request cancellation/deadline을 덮어쓰지 않는다. 업무 인자를 context value로 숨기지 않는다. producer가 더 이상 send하지 않는 시점에 channel을 닫을 소유자 결정; 다중 producer는 coordinator. nil channel의 동작과 closed channel receive를 구별. receiver 중단 시 producer도 종료할 경로 필요. select에서 ctx.Done을 확인해 막힌 send/receive 해제.
## 값·공유
slice는 backing array를 공유할 수 있고 append는 용량에 따라 새 배열을 할당. API가 소유권을 가져가는지 읽기 전용인지 명시. typed nil을 interface에 넣으면 interface 자체는 nil이 아닐 수 있음. 오류 wrapping은 errors.Is/As와 의미 보존. Mutex/atomic/channel은 하나의 불변식을 기준으로 선택, 단순 카운터와 복합 상태 구분.
## 검증
동시성 테스트는 barrier/완료 신호, context 취소와 bounded wait; sleep 기반 통과 금지. go test -race ./...는 실행한 경로의 data race 검출이지 모든 deadlock/leak 검증 아님. pprof goroutine/heap/block profile·측정 조건 확인. Go 실제 toolchain/부하 NOT_RUN.
