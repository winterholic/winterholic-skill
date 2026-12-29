# 사용자 SLI와 누락 신호
사용자 성공의 분모를 명시: 요청, 사용자 세션, 작업/관측 예상 구간, 품질 기준을 충족한 응답. HTTP 200/health가 실제 데이터 저장·답변 정확성·재생 품질을 뜻하지 않는다. batch 수집은 scheduler 성공/최신 데이터/expected coverage/수신 정합, 로컬 AI는 TTFT·응답 품질·실패, SDK는 consumer 성공과 오류를 구분. 관측 누락/zero traffic/수집기 장애를 서비스 정상으로 표시하지 않는다.
availability SLO와 error budget: 목표 99.9%면 단순 비율 기준 허용 실패 0.1%; 실제 기간/분모와 SLI 조건 필요. burn rate = observed bad ratio / allowed bad ratio. 예: 1% 실패면 10x burn(가상, 충분한 분모가 필요). [SRE workbook alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)의 multi-window/burn-rate 접근 일부 확인. 짧은 급격 장애와 느린 소모·저트래픽·누락 telemetry에 같은 경보를 강제하지 않는다.
각 경보에 사용자 영향/owner/runbook/조치 가능성·suppression/회복·테스트. 긴급 경보와 조사 티켓, 예측 예방 신호를 구분. cardinality/비용·개인정보를 보호. 합성 이벤트/실제 장애 drill에서 탐지 지연·오탐/누락·데이터 freshness를 검사.
