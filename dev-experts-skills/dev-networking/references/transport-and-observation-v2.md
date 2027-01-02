# 네트워크: 전송의 관측과 응용 계약
2026-12-31 · 전문 판단
IETF [RFC 9293](https://datatracker.ietf.org/doc/rfc9293/) 검색 발췌 확인: TCP는 신뢰성 있는 순서 보존 byte stream이며 응용 메시지의 경계를 보존하지 않는다.
## 계층
DNS 결과, route/접속 가능성, TCP 연결, TLS 검증, HTTP 상태, 업무 결과. connect/read/전체 deadline 및 DNS cache·proxy·NAT 환경. 성공 handshake가 실제 업무 성공을 증명하지 않는다. TLS 인증서의 host/time/trust chain 확인; 검증을 무력화하는 방식은 정상 해결책 아님.
## 전송
send/recv 크기와 메시지 경계는 일치 보장 없음; 길이/구분자 기반 framing과 크기 상한. partial read/write, half-close 및 EOF 처리, bounded buffer/backpressure. 연결 재사용은 handshake 비용 감소와 stale connection/idle timeout 비용. HTTP/2 multiplexing과 HTTP/3의 실제 network/endpoint 지원 확인.
## 검증
승인된 자체 로컬 연결로 부분 read·timeout·정상 종료와 오류 관측. 외부 대상 탐색이나 무단 부하는 하지 않는다. wave11 socketpair는 로컬 stream 동작만 검증하며 인터넷·DNS·TLS 성능 아님.

## v3 판단 — 계층별 성공과 부분 실패
[RFC 9293](https://datatracker.ietf.org/doc/rfc9293/) 기존 원전 앵커. ping 실패는 ICMP 정책일 수 있으므로 TCP 포트·TLS·HTTP 결과까지 확인한다. DNS resolve 성공과 올바른 IP, TLS 인증서 host·time·trust chain, proxy가 실제 받은 route, 업무 성공은 독립 증거. connect/read inactivity/전체 deadline, pool wait와 retry 예산을 분리한다.
TCP는 byte stream이다. 한 번 send한 바이트가 한 번 recv와 일치하지 않는다. framing에서 최대 길이, 정확히 필요한 바이트 수의 반복 수신, EOF 중간 종료, half-close와 timeout, bounded memory를 정의. 연결 재사용은 비용을 줄이지만 stale connection 또는 NAT idle timeout 이후 결과가 미확정인 쓰기의 재시도는 업무 멱등성과 연결한다.
공용 socketpair에서 3바이트 송신 뒤 write half-close, 두 바이트 frame 정상, 나머지 불완전 frame EOF 실패를 실제 확인. 인터넷 라우팅·DNS/TLS·외부 네트워크 진단은 NOT_RUN.
