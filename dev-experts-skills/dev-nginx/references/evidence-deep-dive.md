# Nginx: read idle과 전체 응답 시간
ngx_http_proxy_module 공식 S08(819–826행)는 proxy_read_timeout을 연속 읽기 사이의 timeout으로 정의한다. 전체 응답 시간 제한이 아니다. 따라서 전체 p99에 일정 배수를 적용하는 고정 규칙은 불충분하다.

## 목적별 계약
짧은 조회는 사용자 전체 deadline, connection·upstream read/queue와 retry 예산을 함께 결정. 오래 스트리밍되는 응답은 chunk 간 idle과 전체 종료/cancel을 각각 검토. buffering은 느린 client와 upstream을 분리할 수 있지만 즉시 chunk 표시가 필요하면 사용자 경험과 자원 비용으로 선택. 전 응답에 일괄 적용하지 않는다.
라우팅은 공개 path와 실제 upstream path/method/query/headers, 정상 status/redirect/body의 계약을 검증. 신뢰된 proxy chain과 application 설정의 일치, 세션 및 cache 격리를 확인한다. 502/504도 backend 상태와 요청의 시간 경계를 관측해 원인을 분리. 고정 임계값이나 로그 한 줄로 전체 원인을 확정하지 않는다.
nginx -t는 문법/설정 확인이며 적용된 config·실제 backend·사용자 요청을 증명하지 않는다. reload 시 기존 요청의 종료 및 새 요청을 확인. 버전 보안 상태는 공식 advisory와 배포판 backport를 대조.

## 실물
로컬 Nginx 1.26.3을 임시 config로 실행: syntax, /api/ready→/ready의 정상 route, upstream 503 전달을 직접 테스트. read-idle timing/streaming/reload/TLS/실제 서비스 또는 최신 릴리스는 NOT_RUN. 운영 config 변경 없음.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
