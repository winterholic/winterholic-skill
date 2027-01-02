# 모니터링: 사용자 결과와 실행 가능한 경보
2026-12-31 · 전문 판단
Google SRE [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) 검색 발췌 확인: 여러 기간의 burn rate를 이용해 급격한 예산 소진과 장기 문제를 구분.
## 지표 계약
SLI의 good/eligible event·시간창·제외 범위. 요청 기반과 시간 기반 가용성 차이. 99.9% 요청 SLO와 1,000,000 eligible requests이면 허용 실패 1000; 관측 실패 2000이면 budget -1000. 0.5% 현재 오류율이면 0.1% 허용률 대비 burn 5. 짧은 window의 low traffic/no data는 정상으로 치환하지 않는다.
## 진단
RED와 USE, 서비스 의존 관계, queue age·saturation, synthetic probe와 실제 사용자 신호. 평균/p95/p99·오류·분모 및 histogram aggregation의 의미. 높은 cardinality/개인 정보 label 방지. 경보는 owner·영향·행동·runbook·억제/해제 조건, 원인 추정과 관측 분리. SLO alert가 모든 보안/백업/데이터 품질 신호를 대신하지 않는다.
## 검증
정상/오류/누락 data 및 short/long window의 경보 판정, 중복 page 억제, 실제 notification routing. wave11은 burn 계산과 no-data 판정의 축소 모델이며 Prometheus rule/Alertmanager 운영 검증은 미실행.

## v3 판단 — SLI 분모와 burn rate, 무관측 상태
[Google SRE Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/). SLO 99.9%에서 0.5% bad event는 5배 burn이다. 긴 window는 예산 소진의 중요성, 짧은 window는 문제가 현재도 지속되는지 판정하는 데 사용한다. 30일 예산의 2%를 1시간에 소비하는 속도는 시간 기반 균일 소비 가정에서 14.4배이며 실제 요청 기반 예산 소진량은 traffic 분포에 의존. 고정 임계를 모든 서비스에 복사하지 않는다.
분모가 0이면 0% 실패와 동일하지 않다. low traffic/누락 수집은 별도 상태로 표현하고 synthetic probe 또는 heartbeat와 실제 업무 결과를 대조한다. 성공 응답만 집계하면 timeout·실패가 제외될 수 있으므로 eligible event 정의를 고정. 지연 SLI는 요청 기반 good/total이나 합의한 window 기반으로 설계하며 p95의 평균을 전체 p95로 계산하지 않는다.
원인 지표도 조치 가능한 임박한 위험(디스크 고갈·백업 누락·인증서 만료)이면 page 후보. 공용 Python probe에서 burn=5 및 no-data 구분을 실행. Prometheus/Alertmanager rule·실제 전송·SLO 운영 NOT_RUN.
