# 측정 계약과 품질 동등성
## 비교 가능성
동일 workload/입력 분포/환경·버전/기기·자원 경쟁/동시성/측정 구간·단위/출력 계약. cold/warm, compile/load/cache, startup/steady state, 반복 실행/열·배터리/GC를 분리. 측정 도구의 overhead 기록. 실제 사용자 목표에 따라 throughput, p50/p95/p99, 오류율, memory/energy, 품질·비용을 선정. 작은 표본의 p99는 극단값에 가깝고 안정적 추정이 아닐 수 있다. percentile의 계산 방식과 표본 수 공개. 실패/timeout은 성공 latency에서 별도 집계하여 빨리 실패하는 구현을 빠르다고 오판하지 않는다.
## 병목의 구분
CPU utilization vs saturation·I/O wait·queue·lock·GPU latency·메모리/thermal. 앱의 전체 latency와 개별 단계(예: 모델 load/prefill/decode, 영상 decode/filter/encode)를 연결. [Core ML performance](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode), [Flutter performance view](https://docs.flutter.dev/tools/devtools/performance)처럼 프레임/compute stage를 분리한 실제 도구를 선택한다.
## 품질 parity
같은 기능/데이터 정합/모델 task quality/시각 표현·접근성을 유지. 품질을 낮추는 선택이 필요하면 tradeoff와 승인 범위를 명시. FPS를 위해 장면의 핵심 그림자·동작/시각 feedback을 임의로 삭제하지 않는다. 평균 개선이 critical slice 회귀를 숨기지 않도록 worst case와 분포 보고.
## 재현
manifest, raw trace/log, summary script, before/after version 및 오류/미실행. 동일 group을 검증하고 실패를 별도 집계하는 합성 benchmark 예제는 p50과 nearest-rank p95 검산용일 뿐 실제 장치 benchmark가 아니다. 사후 지표 선택/성공한 실행만 골라 보고 금지.
