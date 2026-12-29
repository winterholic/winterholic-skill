# 모니터링: SLO의 분모와 소모율
Google SRE Workbook S09(148–168,184–194,219–225,267–270행)는 error-budget burn rate와 다중 시간 창의 조합 및 저트래픽에서의 한계를 설명한다. burn rate는 관측 bad ratio를 허용 bad ratio로 나눈 값이다. 요청량이 고르지 않으면 시간으로 계산한 budget 소모 예시는 실제 request-based budget과 달라질 수 있다.

## 평가와 경보
99.9% SLO에서 1% 실패는 10배 burn. 30일 일정 트래픽 가정의 14.4배·1시간은 budget 2% 소모에 해당. 예시값을 그대로 복사하지 않고 실제 분모·사용자 영향·on-call 행동으로 설정. 긴 창은 누적 영향, 짧은 창은 현재 지속성을 검증. 요청 0이나 telemetry 소실은 100% 성공으로 채우지 않는다. 독립 synthetic probe/freshness 및 저트래픽의 실패 건수와 업무 severity를 고려.
지연 SLI는 deadline을 만족한 요청 비율 등 명확히 정의. p95의 비율을 다시 취하는 표현은 기간 집계 정의 없이 모호하다. p99는 같은 사용자가 매번 느리다는 의미가 아니다. histogram 집계와 per-instance percentile 평균의 차이, 표본 수, 실패/timeout 및 관측 누락을 보고. 평균도 capacity 판단에 쓰인다.
batch의 실행·원천 expected coverage·실제 수신 저장·최신성, 생성 모델의 latency·정확도 등 사용자 업무별 SLI를 구분.

## 실물
infra_contracts.py에서 10배 burn, 분모 0의 unknown, 일정 트래픽 모델 budget 2%를 분수 연산으로 검증. Prometheus/Grafana rule, 실사용 telemetry, 실제 alert false-positive/negative는 NOT_RUN.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
