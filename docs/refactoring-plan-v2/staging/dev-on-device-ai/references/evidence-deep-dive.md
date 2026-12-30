# 모델 추론의 병목 분리와 실측 설계

## 어떤 숫자가 무엇을 뜻하는가
llama-bench 공식 README(S01, 257–270행)는 prompt processing, generation, 결합 테스트를 구별하고 반복별 통계 및 context depth를 제공한다. 도구는 tokenization과 sampling 시간을 포함하지 않는다. 따라서 모델 벤치마크의 t/s는 앱의 사용자 응답 시간과 동일하지 않다. 벤치마크 옵션은 실제 빌드 커밋에서 확인한다.

| 구간 | 측정 단위 | 병목 후보 |
|---|---|---|
| 모델 준비 | 로딩/검증/초기화 ms, peak footprint | mmap/page faults, 파일 검증, buffer 준비 |
| 요청 준비 | queue wait, tokenizer/template, 검색·도구 처리 | 직렬화, 생성과 임베딩의 경쟁, 복수 로드 |
| prefill | input tokens/s, context depth | batch, compute, memory, offload |
| decode | output tokens/s, inter-token latency | KV cache, memory bandwidth, sampling |
| 사용자 경험 | TTFT, 완료 시간, 취소·실패율 | 전체 경로 및 UI 갱신 |

TTFT는 실제 UI에 첫 토큰이 표시되는 시점으로 정의할 수 있다. prefill 지표를 TTFT로 대신 기록하지 않는다. embedding 검색에서 동일 차원이라도 normalization/pooling/tokenizer가 다르면 동일 품질을 가정할 수 없다. 모델 교체 시 index 재구축 범위와 버전 호환을 기록.

## 선택과 반례
- Quantization: 용량 절감과 품질/지원 커널/실효 속도를 분리. 동일 테스트에서 Q4와 Q8의 정확성·형식·한국어·긴 입력 및 검색 recall을 비교. 모델의 품질 손실이 크면 작은 latency 개선만으로 채택하지 않는다.
- KV 예산: 일반적인 비압축 K/V 근사에 layers, heads, head dim, context, dtype, batch를 적용. sliding window, 양자화된 cache, hybrid architecture는 다른 계산 필요. weight 파일 크기와 런타임 memory를 합쳐 실제 peak와 비교.
- GPU/CPU: GPU에 일부 layer가 배치된 것과 모든 op가 동일 backend를 쓰는 것은 다르다. 실제 placement/trace를 기록. 동시에 생성과 embedding을 실행했을 때 p95·대기·열·메모리를 비교하고 queue/cancel을 설계.
- 모델 교체: 선택 ID와 모델 hash, tokenizer, template, 지원 장치, 로딩 상태의 단일 manifest. 실패 시 이전 검증된 구성으로 되돌리되 무단 원격 전송/동의 없는 fallback 금지.

## 측정 과제
같은 device/OS/runtime/build/model hash/workload/quant/backend에서 cold·warm·경쟁 부하를 분리. 고정 task와 대표 실사용 task 둘 다 검증; 실패 누락과 서로 다른 입력 길이 섞기를 막는다. 공유 native-contracts.cjs의 합성 workload 검사 및 KV arithmetic은 측정 경계만 검증하며 실제 llama.cpp나 모델을 실행하지 않는다.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-E 실제 실행 파일럿 (2026-12-30)
실제 CPU PyTorch 합성 attention에서 전체 causal 계산과 순차 KV cache 결과의 최대 오차 2.98e-7을 확인했다. float32 4096B 대비 int8 payload+scale 1032B, dequantized 결과 최대 오차 .01893. 전체 시퀀스 scale을 사용하는 비훈련 모형이며 streaming 양자화/실제 LLM/최적화 커널/peak RSS/품질/기기 성능 증거가 아니다. 실제 모델·runtime·device·workload와 TTFT 및 품질을 별도 측정한다. [실행 근거 및 한계](../../../evidence/phase3-pilot-e-native-sdk-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
