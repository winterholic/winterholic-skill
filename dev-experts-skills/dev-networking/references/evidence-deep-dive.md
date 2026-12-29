# 네트워크 운영: 시간 측정값의 의미와 사용자의 실패
libcurl 공식 CURLINFO_CONNECT_TIME S07a(53–55행), APPCONNECT_TIME S07b(54–56행)는 시작 시점부터 각각 연결 및 SSL/SSH handshake 완료까지의 누적 시간이며 redirect 시 합산될 수 있음을 설명한다. 단일 값만으로 TCP/TLS 자체의 시간을 단정하지 않는다.

## 진단 판단
DNS 결과·캐시, 실제 연결 경로, TLS 신뢰/호스트/시간, HTTP 상태, 애플리케이션 업무 상태를 분리. 정상 ping은 HTTP 정상 증거가 아니다. 반대로 ICMP가 차단된 정상 서비스도 있다. proxy/connection reuse/multiplexing/redirect의 관측 의미가 달라진다. 동일 client 환경과 정상 기준선에서 단계별 timing/오류 및 사용자 흐름을 비교하고 비밀·개인 데이터는 기록하지 않는다.
예: 연결은 성공했으나 앱이 초기화되지 않아 readiness=503이라면 방화벽을 열거나 TLS 검증을 끄는 처방은 문제를 해결하지 않는다. 요청 deadline과 read idle, retry budget 및 dependency의 실패를 분리. 인증서 갱신 상태와 남은 수명은 실제 CA 정책 및 배포 경로에 따라 판단한다.
## 실물
infra_contracts.py는 자신의 loopback 서버와 Nginx를 이용한 HTTP status/route 관측. DNS resolver, TLS, 실제 remote/VPN/라우팅, curl timing 실행은 NOT_RUN. 허가된 표면 이외의 탐색·변경 없이 실제 client telemetry와 owner 확인으로 진단한다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
