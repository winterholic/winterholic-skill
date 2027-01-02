# nginx: 프록시 동작과 upstream 계약
2026-12-31 · 전문 판단
공식 [proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) 검색 발췌 확인. proxy_read_timeout은 연속 read 사이의 제한이며 전체 요청 deadline이 아니다. 응답 buffering은 메모리/임시 파일과 streaming 지연에 영향.
## 책임
TLS 종료, request routing, header/host 전달, upstream 연결, 응답 streaming/buffering. 실제 애플리케이션이 수신하는 path·host·scheme을 자체 환경에서 검증. 신뢰 가능한 proxy에서만 forwarding 정보를 수용하도록 경계 설정. access/error log의 request/upstream status와 timing, client disconnect·connect/read timeout·backend failure 구별.
## 부하
upstream keepalive·connection pool·worker/FD·대기열, payload/임시 저장 공간, SSE/stream과 일반 응답의 buffering 차이. retries는 업무 멱등/미확정 결과를 고려하며 상태코드만으로 성공 여부를 결정하지 않는다. if 지시어와 location 우선순위는 context별 공식 의미에 따라 판단.
## 변경
설정 syntax 검증 뒤 reload 및 실제 route/stream/response code·기존 연결 검증. 실행 바이너리/패키지 보안 지원 여부는 사용 시점 공식 자료 확인. 본 wave nginx 실행/부하/배포 미검증.

## v3 판단 — 프록시 성공과 애플리케이션 경계의 실제 관찰
[nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html). 정적 prefix의 URI 포함/미포함 proxy_pass는 upstream 경로를 다르게 만든다. query와 encoded path, rewrite, regex/named location, 변수 사용은 별도 규칙을 적용하고 실제 upstream에서 관찰한다. path normalization과 앱 권한 판단이 어긋나지 않도록 경계별 canonicalization/허용 route를 확인한다.
proxy_read_timeout은 전체 응답 소요 시간이 아니라 read 사이의 inactivity 제한. streaming heartbeat가 지속되면 총 요청 시간은 길어질 수 있다. connect/send/read와 앱 deadline·client disconnect를 분리. 재시도는 upstream 연결 실패와 처리 결과 불명 상태, non-idempotent 요청의 중복 위험을 고려. forwarding header는 신뢰 proxy 경계에서 재설정/검증한다.
실제 nginx 1.26.3, loopback upstream에서 /keep/x?q=1은 유지, /strip/x?q=1은 /x?q=1로 전달을 확인. syntax check 통과. TLS·부하·SSE·reload 및 최신 add_header inheritance 기능은 NOT_RUN.
