# 네트워크: 전송의 관측과 응용 계약
2026-12-31 · 전문 판단
IETF [RFC 9293](https://datatracker.ietf.org/doc/rfc9293/) 검색 발췌 확인: TCP는 신뢰성 있는 순서 보존 byte stream이며 응용 메시지의 경계를 보존하지 않는다.
## 계층
DNS 결과, route/접속 가능성, TCP 연결, TLS 검증, HTTP 상태, 업무 결과. connect/read/전체 deadline 및 DNS cache·proxy·NAT 환경. 성공 handshake가 실제 업무 성공을 증명하지 않는다. TLS 인증서의 host/time/trust chain 확인; 검증을 무력화하는 방식은 정상 해결책 아님.
## 전송
send/recv 크기와 메시지 경계는 일치 보장 없음; 길이/구분자 기반 framing과 크기 상한. partial read/write, half-close 및 EOF 처리, bounded buffer/backpressure. 연결 재사용은 handshake 비용 감소와 stale connection/idle timeout 비용. HTTP/2 multiplexing과 HTTP/3의 실제 network/endpoint 지원 확인.
## 검증
승인된 자체 로컬 연결로 부분 read·timeout·정상 종료와 오류 관측. 외부 대상 탐색이나 무단 부하는 하지 않는다. wave11 socketpair는 로컬 stream 동작만 검증하며 인터넷·DNS·TLS 성능 아님.
