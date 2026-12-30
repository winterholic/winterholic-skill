# nginx: 프록시 동작과 upstream 계약
2026-12-31 · 전문 판단
공식 [proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) 검색 발췌 확인. proxy_read_timeout은 연속 read 사이의 제한이며 전체 요청 deadline이 아니다. 응답 buffering은 메모리/임시 파일과 streaming 지연에 영향.
## 책임
TLS 종료, request routing, header/host 전달, upstream 연결, 응답 streaming/buffering. 실제 애플리케이션이 수신하는 path·host·scheme을 자체 환경에서 검증. 신뢰 가능한 proxy에서만 forwarding 정보를 수용하도록 경계 설정. access/error log의 request/upstream status와 timing, client disconnect·connect/read timeout·backend failure 구별.
## 부하
upstream keepalive·connection pool·worker/FD·대기열, payload/임시 저장 공간, SSE/stream과 일반 응답의 buffering 차이. retries는 업무 멱등/미확정 결과를 고려하며 상태코드만으로 성공 여부를 결정하지 않는다. if 지시어와 location 우선순위는 context별 공식 의미에 따라 판단.
## 변경
설정 syntax 검증 뒤 reload 및 실제 route/stream/response code·기존 연결 검증. 실행 바이너리/패키지 보안 지원 여부는 사용 시점 공식 자료 확인. 본 wave nginx 실행/부하/배포 미검증.
