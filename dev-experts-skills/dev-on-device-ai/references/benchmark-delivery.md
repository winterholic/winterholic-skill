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

## v3: 사용자 지연과 측정 설계
TTFT를 request accept부터 첫 실제 유효 token 표시까지 측정하면 queue wait+load/specialization+tokenization+prefill+첫 decode/sampling+UI dispatch가 포함될 수 있다. runtime만 측정할 때는 시작/끝 event를 명시. streaming에서 빈 chunk나 metadata는 실제 first token으로 세지 않는다. inter-token latency/TPOT의 분포와 전체 completion time, 출력 길이, stop reason, timeout/cancel/error 및 task pass를 함께 측정. 짧은 출력에서 높은 tok/s만으로 긴 prompt의 느린 TTFT를 숨길 수 있다. llama-bench의 pp/tg/pg 및 context depth·반복 결과는 공식 README에서 확인했으며 tokenization/sampling 시간은 그 측정에 포함되지 않는다. 따라서 앱 end-to-end의 TTFT/검색·UI·quality를 별도로 측정. 서로 다른 tokenizer의 token count/s를 단독 비교하지 않는다.
같은 입력 corpus와 context length, output budget/template, sampling seed/조건, runtime build와 backend/threads/batch/quant 설정. cold vs warm, 실행 순서 randomization 또는 교대, warmup 수/반복 raw samples, 실패/취소/timeout, device OS·전력/발열 및 동시 요청, memory pressure를 기록. percentile 정의(예: nearest rank)와 충분한 표본, run 간 분산/실패율. 짧은 microbenchmark에서 타이머/dispatch·cache/CPU frequency 효과가 큰 경우 실제 workload의 결론으로 확대하지 않는다. 수치 일치율은 모델 task 품질의 일부 진단; 실제 사용자 요청의 정확성·근거/안전성, generation/embedding retrieval hit rate, 실패 종류와 오류 비용, 독립 평가. 품질 기준·메모리/latency 상한을 만족하는 후보에서 Pareto를 비교하며 평균 점수만으로 심각한 실패를 숨기지 않는다.
## v3: artifact 인증과 활성화는 다른 계약
다운로드 integrity(hash)와 authenticity(신뢰된 key/서명·인증된 manifest), 호환성(runtime/model schema/version/license), loadability, quality/smoke 및 실제 활성 상태는 별도. manifest에는 모델/파일별 hash·size, architecture/tokenizer/template/converter, 최소 runtime/OS/backend, version/channel, 신뢰 정책에 필요한 key id/expiry 등을 포함하고 서명·검증할 정확한 bytes를 정의. 인증된 manifest를 확보하지 못하면 공격자가 바꾼 파일과 hash가 함께 일치할 수 있음. key rotation/revocation, 유효 기간과 clock 정책, offline grace/rollback 및 사용자의 명시적 동의에 대한 제품 계약을 둔다. hash 일치가 안전한 parser, 허가된 model license나 runtime 호환을 보장하지 않는다.
download→staging→size/hash/manifest authenticity 및 disk space/format·compatibility 검증→실제 load/smoke→원자적 active revision 변경→이전 lease 종료 뒤 cleanup. 사용자 작업 중인 모델을 바로 삭제하지 않음. 앱/OS에서 동일 파일시스템 atomic rename/transaction의 범위와 fsync/dir sync 또는 해당 저장 API의 내구성 계약, crash 중간 단계별 복구 및 concurrent activation의 revision/CAS/lock 검증. 기존 valid artifact가 이미 있는 경우 reactivation과 integrity 재검증, partial file/실패 staging의 cleanup, 공간 고갈·권한 거절/중단·재다운로드/중복 event, 오래된 update가 최신 version을 덮는 문제. 실패하면 이전 유효 버전을 유지하고 호환 모델이 없다면 명확한 실패/작은 모델 선택. 원격 fallback은 사용자 오프라인 요구와 consent/개인정보 계약에 따른다.
## 실제 증거의 경계
[W3-E 실행 사례](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md)에서 실제 local filesystem의 synthetic byte payload와 알려진 SHA256으로 corrupt payload 거부 후 기존 active pointer/파일 보존, valid second pointer replace를 관측했다. signature/authenticity, 실제 model load, 기존 hash 재활성화, concurrent writer, pointer/directory fsync, process crash/power loss, rollback policy 및 모바일 저장 API 미검증. 이 코드는 모의 파일 전환의 좁은 사례이지 안전한 production model updater가 아니다. 실제 CPU 추론 결과 역시 위 memory reference의 범위 참조.
원전: https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md (2027-01-01 본문 직접 확인; pp/tg/pg, context depth 및 tokenization/sampling 제외). 실제 llama.cpp 실행과 원전 릴리스별 전체 benchmark 옵션 감사 미완료.
