# 프록시 시간 예산과 스트리밍
[nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html): proxy_read_timeout은 연속 read 사이의 제한이며 전체 응답 deadline과 다르다. buffering은 upstream/느린 client의 분리 및 memory/disk 비용과 관련되며 streaming은 사용자에게 chunk를 빨리 전달할 필요가 있다. 모든 응답의 buffering을 끄는 규칙은 적절하지 않다.
## 실제 계약
공개 경로와 upstream이 받는 경로·method·query, content/encoding·redirect·stream 종료/timeout. 요청/응답 크기·업로드·긴 연결·connection pool·upstream failure의 실제 요구. forward header는 신뢰된 proxy chain 및 app 설정에 맞춰 관리. 권한·세션·사용자별 응답 캐시의 격리와 정상 접근 범위 확인. 보안 경계 변경으로 문제를 우회하지 않는다.
## 운영과 테스트
설정 문법 검사, 실제 적용된 version/config, upstream readiness와 graceful reload/drain. 오류가 proxy/transport/upstream application 어디서 발생했는지 요청 ID·timing·정상 응답을 비교. 정상 요청·stream·느린 upstream·client disconnect·reload 중 상태를 허가된 로컬 환경에서 시험. nginx -t는 syntax 검사이지 사용자 흐름/라우팅 정확성의 증거가 아니다. 실제 nginx/서비스 실행 전 미검증.
