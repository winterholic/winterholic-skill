# 모델, 런타임, 메모리의 판단
## 적합성의 여러 축
모델 아키텍처·tokenizer·chat template·지원 context·dtype·op·출력 계약을 먼저 고정. GGUF는 포맷이며 llama.cpp는 런타임이다. Core ML, MLX, ONNX Runtime, LiteRT 등은 지원 op·기기·OS·변환 비용·정확도·메모리·라이선스가 다르다. 문서의 지원 표시와 실제 실행 위치는 다르다. Apple Core ML 성능 분석 https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode (검색 발췌 확인 2026-12-31)는 load/prediction과 compute-unit 배치를 조사하는 방법을 설명한다. CPU/GPU/Neural Engine 사이의 데이터 이동 비용까지 검토.
## 양자화와 변환
weight/activation/KV quant의 대상·형식·group/scale·calibration을 구분. 4bit 가중치라도 실제 파일에는 metadata, 비양자화 텐서, alignment가 포함된다. 대략 P×bits/8은 하한에 가까운 계산이지 앱 RSS가 아니다. golden logits/embedding 오차, tokenizer special token, chat template, stop 조건, 출력 task 성공을 독립 평가. embedding은 cosine/검색 순위·recall, generation은 실제 요구 충족과 오류 유형을 검증. 모델 파일 해시, converter commit/옵션, 원본 라이선스 기록.
## KV cache 추정
단일 요청, 통상적인 attention의 단순 상한/근사: bytes = 2 × layers × KV heads × head dimension × context tokens × bytes per element × batch. K/V 형식이 다르면 분리해 합산한다. 예시 24층, 8 KV heads, head dimension 128, 4096 token, FP16, batch 1이면 402653184 bytes = 384 MiB. GQA는 query heads 대신 KV heads를 사용. sliding window, 압축/양자화, preallocation/paged cache, 모델별 구조에 따라 달라짐. weights+KV+activation/scratch+runtime/OS/동시 작업 여유를 따로 잡고 실제 peak memory로 확인한다.
## 스케줄과 수명
cold load, warm load, prefill, decode, embedding을 분리. 스트리밍 취소 후 리소스 해제·중복 초기화·request queue·backpressure·앱 전환·메모리 압박을 관찰한다. 임베딩 CPU/생성 GPU 등 분리는 경쟁 완화 가설이지 성능 보증이 아니다. 공유 memory bandwidth·열·동시성 때문에 직렬이 더 나을 수 있다. 저메모리에서는 사용자가 이해할 수 있는 실패/재시도/작은 모델 선택, 오프라인 요구와 동의 없는 원격 전송 금지.
