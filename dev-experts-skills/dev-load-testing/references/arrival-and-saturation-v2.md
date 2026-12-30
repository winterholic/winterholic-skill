# 부하 시험은 도착과 처리의 계약을 재현한다
2026-12-31 · 전문 판단
Grafana k6 [Open and closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/) 검색 발췌 확인: closed는 iteration 완료에 따라 다음 시작, open은 도착률을 독립적으로 유지하는 모델.
## 모델
동시 사용자 수와 RPS 구분. 실제 사용자 think time·journey·mix·session·hot key·payload·cold/warm·burst. closed는 고정 동시성 목적에 맞고, open은 외생 도착률의 포화 검증에 적합. 응답이 느려져 시작률이 감소하면 원하는 arrival load를 못 재현할 수 있다. dropped iteration과 generator CPU/network/connection 한계 관측.
## 합격
예: 목표 1000 req/s, 실제 시작 800/s, 성공 760/s, 40/s 오류이면 5% 오류(시작 기준)와 200/s 미생성 부하를 별도 표시. 성공 p95만 좋다고 통과 금지. test 기간·ramp·steady·spike·soak, timeout/오류·latency 분포·queue/pool/GC·복구 시간. abort/stop 조건 및 비용 한도.
## 실행
소유하거나 승인된 격리 환경에서만 부하 실행. 테스트 데이터와 실제 고객 분리, 외부 결제/메일 등 효과 대체, 운영 리스크/권한 및 cleanup. generator와 대상 관측, 같은 조건 전후 비교. 수치 fixture는 산술 대조이며 k6/Locust나 실제 부하 시험은 NOT_RUN.
