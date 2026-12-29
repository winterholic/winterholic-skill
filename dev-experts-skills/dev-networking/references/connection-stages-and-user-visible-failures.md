# 연결 단계와 사용자 체감
## 진단 모델
이름 해석 결과/캐시 TTL, 주소 패밀리·실제 경로, TCP 연결, TLS 인증서/호스트 이름/시간, HTTP 요청·응답/redirect, application 처리. 각 단계의 성공은 다음 단계 성공을 보장하지 않는다. 같은 서비스라도 client 위치·VPN/프록시·IPv4/IPv6·DNS resolver에 따라 다를 수 있다. DNS 변경 시 authoritative TTL과 기존 캐시·negative cache, 앱 자체 캐시를 구분.
## 시간과 관찰
connect/handshake/read-idle/전체 deadline, keepalive와 connection pool, 재시도 및 사용자 작업 시간. ping 성공은 HTTP 정상의 근거가 아니며 ICMP 실패도 반드시 서비스 장애는 아니다. 승인된 client/server 측 로그·상태, 실제 정상 요청의 timing과 request ID를 비교. 민감 헤더/주소/인증정보를 공개 로그에 남기지 않는다.
## 복구
기존 접근 권한과 TLS 검증을 유지하고 오류를 없애기 위해 검증을 끄거나 운영 방화벽을 광범위하게 열지 않는다. 내부/외부 서비스의 필요한 접근 범위와 담당을 기록. 원격 환경은 허가된 표면의 진단만; 공격/스캔 자동화는 이 전문 지식의 목적이 아니다.
검증: 로컬 합성 정상/이름 오류/연결 실패/timeout 및 사용자-visible 상태 분류. 실제 경로/장치 없는 합성 결과로 원격 서비스 진단을 확정하지 않는다.
