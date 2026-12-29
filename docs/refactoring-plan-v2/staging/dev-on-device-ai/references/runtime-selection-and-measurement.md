# 런타임 선택과 실제 측정
## 1. 모델·포맷·런타임·장치
모델 아키텍처와 tokenizer/chat template, 가중치/activation/KV dtype, 포맷(GGUF 등), runtime(예: llama.cpp, Core ML, MLX, LiteRT, ONNX Runtime), 실제 backend(CPU/GPU/Neural Engine/NPU), 지원 연산/장치/OS를 독립 필드로 고정한다. 파일 포맷 지원이 모든 op/quant/장치 지원을 뜻하지 않는다. 모델/변환본 라이선스·SHA256·tokenizer·설정·runtime commit과 build flags 확인. 특정 runtime이 항상 빠르거나 모든 연산이 GPU로 실행된다고 가정하지 않는다.
- LLM 생성: prefill(입력 처리)과 autoregressive decode(생성), TTFT와 tokens/s를 분리.
- embedding: 입력 batch/길이, pooling/normalization, 벡터 dimension/검색 품질, p95; 생성 throughput과 다른 목표.
- vision/audio: 입력 변환·크기/길이·작업 품질·latency; 숫자 변환 오차만으로 품질 합격 금지.

## 2. 용량과 스케줄링
가중치의 단순 추정 bytes ≈ parameter count × effective bits/8 + metadata/quantization overhead. 실제 파일과 RSS/peak memory는 다르다. 일반적인 KV cache 근사 bytes = 2 × layers × kv_heads × head_dim × cached_tokens × bytes_per_element × batch; GQA/공유·window·cache quantization/구현 overhead에 따라 달라진다. GPU/CPU offload·통합 메모리·temporary buffer·중복 로드·context length가 peak를 바꾼다. 예: 24 layers, 8 kv heads, dim 128, 4096 tokens, FP16, batch1 → 384 MiB 근사(기타 메모리 제외). 모델 weight와 합산하여 장치에서 측정하되 압축 메모리/공유 메모리를 이중 계산하지 않는다.
생성/embedding의 runtime 재사용·직렬/동시/분리 backend·queue/backpressure/cancellation을 실제 앱 workload에서 비교. cold/uncached load, warm, model switching, memory pressure, 장시간 thermal/배터리를 구분. background fallback은 동의와 정책을 지킨다.

## 3. 측정 계약
manifest: workload_id, device/OS, runtime+version, model hash, tokenizer hash, quant, backend, context/input/output tokens, concurrency, temperature/seed, warmup/run_id, cold/warm, timing definition, quality task, memory method, energy/thermal method, error. 같은 workload·측정 정의에서 비교.
- TTFT: 요청 접수~첫 사용자 표시 토큰(정의 명시), prefill time, decode tok/s, end-to-end p50/p95와 실패 수.
- RSS/peak·device memory, 열/전력·배터리, quality(검색 recall/생성 task accuracy/형식/거절 등) 별도.
- 실패를 성공 latency에 넣지 않되 실패율과 원인을 별도 보고, 평균/p95와 표본 수·분포를 함께 표시. 품질 차이가 크면 속도 우위 주장 대신 Pareto 설명.
../../examples/benchmark_fixture.py는 동일 workload의 합성 레코드만 집계. 실제 모델 실행·품질 평가·메모리 측정은 하지 않는다.

## 4. 원전 및 실측
[Apple Core ML performance report](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode), [Core AI Instruments](https://developer.apple.com/documentation/CoreAI/analyzing-model-runtime-performance-with-instruments): 실제 기기 및 compute placement/load/inference 분리, 반복 load와 경쟁 자원 확인. 공식 설명 일부 확인. Core AI와 Core ML의 버전/지원 구분은 원문 재확인. [llama.cpp](https://github.com/ggml-org/llama.cpp) 공식 repo의 benchmark/지원 backend는 선택한 commit에서 확인; 이번에는 공식 benchmark 파일 전문 미열람.
OD-01 같은 모델/과제의 runtime/quant 비교, OD-02 생성+embedding 경쟁과 복구, OD-03 손상/저메모리 모의 fixture. 실제 기기/모델이 없으면 해당 품질은 미검증. 번들 hash/서명 검증·실패 안전 처리·roll back을 허가된 환경에서 확인.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
