# Goroutine 수명과 비용
channel은 소유권/메시지 흐름의 후보, mutex는 공유 불변식 보호의 후보. 적절한 buffer는 burst 흡수, 무제한 queue는 memory/latency 위험. sender/receiver 종료와 channel close의 단일 책임, fan-out/fan-in·consumer early exit에서 sender leak. context deadline/cancel은 협력적 신호이며 모든 I/O가 지원하는지 확인. context를 업무 값 저장소로 과용하지 않는다.
## 언어 계약
slice alias와 append의 backing array, map 동시 쓰기, nil interface와 typed nil, defer의 argument evaluation/종료 범위, error wrapping/errors.Is/As. consumer-defined interface는 필요 최소 계약에 유용하나 공유 공개 API의 역할도 고려. generics의 유용성은 반복 관계와 가독성 기준.
## 검증
실제 race detector는 관측한 실행에서 race를 찾는 도구이지 부재 증명 아님. bounded fan-out/early cancel·channel close/worker termination을 deterministic synchronization으로 확인; throughput/alloc/GC와 pprof trace, 실제 GOMAXPROCS/버전. [Go pipelines](https://go.dev/blog/pipelines), [context](https://pkg.go.dev/context) 후속 전문 조사 대상. 순수 Go fixture는 cancellation/종료의 특정 계약만 증명.
