# 벤치마크·모델 전달의 증거 계약
llama.cpp llama-bench https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md (2026-12-31 검색 발췌 확인): prompt processing, text generation, 조합 측정 및 반복 결과. 이 도구는 런타임 성능 표면이며 실제 제품 task quality, 앱 startup/TTFT, retrieval을 대체하지 않는다.
## 실험 manifest
기기/OS, runtime build/commit, model/hash/quant, tokenizer/template, backend/offload, threads/batch/context, sampling/seed, cold/warm, thermal/전력 상태, 반복 수와 원시 samples, 실패/timeout, task corpus 버전. p50/p95는 정의한 분위수 방법을 고정; 작은 표본의 p95 불안정성 공개. warmup은 따로 기록, 실패 표본을 속도 계산에서 조용히 빼지 않는다.
| 항목 | 해석 | 금지 |
|---|---|---|
| TTFT | 요청~첫 유효 token, queue/load/prefill 포함 범위 명시 | decode tok/s로 대체 |
| decode tok/s | 생성 token/해당 구간 시간 | prompt와 합쳐 오해 유도 |
| peak memory | OS/도구/측정 구간과 RSS/VRAM 구분 | 파일 크기를 peak로 선언 |
| task quality | 동등한 입력·정답/독립 루브릭, 검색/생성 분리 | 수치 오차만으로 합격 |
## 품질·비용 Pareto
비교 전 최소 task pass, 최대 허용 실패, 메모리/열 한계 및 latency 요구를 선언. 제약을 만족한 후보끼리 tradeoff 비교한다. 서로 다른 모델·출력 token 길이·하드웨어의 단순 순위 금지. OD-01 동일 모델 quant/런타임 비교, OD-02 생성/임베딩 동시·직렬·분리, OD-03 손상/호환 불가/저메모리의 안전한 복구.
## 번들 전달
허가된 모델/라이선스·hash 및 인증된 manifest, 임시 저장→검증→원자적 활성화, 호환/공간 확인, 실패 시 이전 유효 버전 유지. 해시만으로 출처 인증은 보장하지 않는다. 다운로드·서명 정책 및 rollback 가능 범위를 별도 정의. 비공개 데이터·키·실제 서비스 모델 반입 금지. 성능·품질·열·기기 실제 실행 없으면 NOT_RUN.
