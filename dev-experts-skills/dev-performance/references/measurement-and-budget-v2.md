# 성능은 관찰된 병목과 사용자 목표의 함수다
2026-12-31 · 전문 판단
기존 Gregg/Dean·Barroso 앵커 유지(전문 재열람 없음). Electron [Performance](https://www.electronjs.org/docs/latest/tutorial/performance) 및 Flutter [performance](https://docs.flutter.dev/perf/best-practices)의 공식 발췌를 UI/프로세스 관측에 응용.
## 측정 계약
사용자 과업, 환경/version/build, 입력 분포·warm/cold·cache, 동시성·기간, p50/p95/p99와 오류/timeout·throughput·메모리·비용. percentile 계산법과 표본 수를 명시. 평균도 용량/총비용 산정에는 유효하며 tail과 함께 봄. 서로 다른 percentile을 단순 합산/평균하지 않는다. 작은 표본의 p99는 불안정.
## 원인
CPU on/off-CPU, I/O, lock, GC/allocation, queue wait, network, layout/paint/composite를 구분. 높은 CPU만으로 원인을 확정하지 않는다. 브라우저 input delay/handler/presentation, 긴 task와 렌더 비용, DOM 규모·image decode. memo/virtualization/worker는 실제 병목 및 메모리/복사·focus 등의 비용을 비교.
## 대조
동일 부하와 입력으로 baseline/candidate의 반복 실행, warmup·분포·실패도 포함. 예: 성공 응답이 빠르지만 20% timeout이면 p95 성공시간만 보고 개선이라 하면 안 된다. 실제 profile로 가설 확인 후 최소 변경; 사용자 목표를 이미 만족하면 과최적화 지양.
## 검증
wave10의 결정적 수치와 browser layout 검사는 측정 계약 일부일 뿐 실제 속도 개선 벤치마크가 아님. production workload 실측 미실행.

## v3 판단 — 지연의 분포와 분모
성공 요청 p95만 보고 성능 개선을 선언하면 실패·timeout·드롭을 제거한 selection bias가 생긴다. scheduled/started/completed/successful, timeout과 취소를 따로 집계하고 SLO의 대상과 분모를 명시한다. p95의 평균은 전체 p95가 아니다. 동일 histogram bucket과 표본 범위를 합치거나 원본 분포에서 재계산한다. 작은 표본의 p99는 불안정하므로 표본 수와 workload를 기록.
CPU 전체 평균은 단일 코어 포화, cgroup throttling, run queue, lock contention을 숨긴다. 프로파일/trace와 queue wait, service time, allocation/GC, 실제 critical path를 연결한다. 프론트는 네트워크·JS 실행·layout·paint·image decode를 분리하고 실제 device/release 조건을 본다. 코드 경로별 미세 개선의 합을 end-to-end 개선으로 주장하지 않는다.
공용 수치 probe에서 성공/완료와 성공/예정의 차이 재현, 실제 Chromium layout overflow 확인. 시스템 성능 벤치마크나 운영 개선률은 NOT_RUN.
