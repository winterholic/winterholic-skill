# 부하 시험은 도착과 처리의 계약을 재현한다
2026-12-31 · 전문 판단
Grafana k6 [Open and closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/) 검색 발췌 확인: closed는 iteration 완료에 따라 다음 시작, open은 도착률을 독립적으로 유지하는 모델.
## 모델
동시 사용자 수와 RPS 구분. 실제 사용자 think time·journey·mix·session·hot key·payload·cold/warm·burst. closed는 고정 동시성 목적에 맞고, open은 외생 도착률의 포화 검증에 적합. 응답이 느려져 시작률이 감소하면 원하는 arrival load를 못 재현할 수 있다. dropped iteration과 generator CPU/network/connection 한계 관측.
## 합격
예: 목표 1000 req/s, 실제 시작 800/s, 성공 760/s, 40/s 오류이면 5% 오류(시작 기준)와 200/s 미생성 부하를 별도 표시. 성공 p95만 좋다고 통과 금지. test 기간·ramp·steady·spike·soak, timeout/오류·latency 분포·queue/pool/GC·복구 시간. abort/stop 조건 및 비용 한도.
## 실행
소유하거나 승인된 격리 환경에서만 부하 실행. 테스트 데이터와 실제 고객 분리, 외부 결제/메일 등 효과 대체, 운영 리스크/권한 및 cleanup. generator와 대상 관측, 같은 조건 전후 비교. 수치 fixture는 산술 대조이며 k6/Locust나 실제 부하 시험은 NOT_RUN.

## v3 판단 — 부하가 시작되지 못한 경우도 실패 예산이다
[k6 open/closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/), [dropped iterations](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/dropped-iterations/). closed model은 사용자 응답 대기 후 다음 행동을 하는 상황에는 정당하다. 독립 요청 도착률의 목표를 검증할 때는 open model이 더 적합하나 VU 부족·생성기 포화·SUT 지연으로 예정 iteration이 시작하지 못할 수 있다. dropped_iterations를 누락하면 실행된 요청의 latency만으로 거짓 합격을 낼 수 있다.
예정 100, 시작 80, 완료 78, 성공 76이면 완료 중 성공은 97.4%지만 예정 대비 성공은 76%. iteration과 HTTP request가 항상 1:1이 아니므로 지표의 grain도 정한다. scheduled-started, started-completed, completed-success를 구분. 부하 모델·warm-up·steady-state·error budget·중단 조건, generator와 SUT의 자원 지표를 함께 기록.
공용 Python 산술 probe는 분모 오류만 확인했다. k6·실제 부하·용량 측정 NOT_RUN.
