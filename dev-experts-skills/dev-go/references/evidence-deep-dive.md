# Go: 조기 종료, backpressure, 참조 공유

Go 공식 pipelines 글(S02, 220–264행)은 소비자가 모든 값을 받지 않으면 upstream send가 멈출 수 있으며 고정 buffer가 일반적인 해결책이 아님을 보여준다.

## 실행 흐름의 불변식
합성 예: 상품 검색 결과 100건을 producer가 보낼 때 caller는 첫 결과만 필요하다. caller가 수신을 중지하면 producer가 막힐 수 있다. 각 stage는 cancel을 관측하고 자신의 output을 닫으며 join 가능한 종료를 제공한다. 여러 producer의 공유 output은 모든 sender가 종료된 뒤 지정 owner가 닫는다. consumer가 임의로 producer channel을 닫지 않는다. context.Done은 신호이지 강제 종료가 아니다. select에서 여러 case가 준비되면 cancellation이 항상 우선하지 않으므로 durable effect의 추가 금지 조건은 별도 검사.

## 비용과 자료 구조
- 병렬 worker 수는 CPU·원격 I/O·DB pool·요청의 deadline으로 선택. channel buffer는 대기 정책이며 지속적인 과부하를 해결하지 않는다.
- slice는 backing array 공유 가능. append의 재할당 여부에 기대지 않고 독립 snapshot이 필요한 경계에서 copy. map/aggregate의 동시 변경은 단일 owner 또는 mutex 등으로 보호.
- typed nil interface와 실제 nil, error wrapping, defer가 function scope에 묶이는 의미를 확인. loop 내부 대용량 resource에 defer를 누적하면 release가 늦을 수 있다.
- race detector는 특정 실행에서 관측한 data race를 검사; 논리적 경쟁, deadlock, 누수 전체를 증명하지 않는다.

pipeline_test.go 실제 go test -race로 조기 취소→producer 종료 및 output close, slice alias/copy를 검사했다. Go1.23.2 결과이며 현재 최신 toolchain이나 서비스 성능·모든 스케줄 보장은 아님.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.

## 2차 실행 검증 (2026-12-30)
Go 1.23 실제 컴파일·실행에서 context 취소를 관측하고 WaitGroup으로 종료를 기다렸다. 취소 신호는 실행 중인 고루틴의 즉각적인 강제 종료가 아니며 취소를 처리하지 않는 작업 및 리소스 반환은 별도 검증한다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
