# 재연결과 상태 수렴
polling/SSE/WebSocket은 메시지 방향, latency 목표, 연결/서버 비용, 중간 proxy, 모바일 수명에 따라 선택. 데이터 빈도가 낮거나 실시간 연결이 필수 기능이 아니면 polling도 유효. 양방향 상호작용은 WS 후보. 하나의 기술이 전달 보장을 자동 제공하지 않는다.
## 상태
snapshot version, event sequence/id, resume cursor, retention, duplicate/late event, gap detection 및 재조회. sequence 범위가 전체인지 entity별인지 명시. cursor가 만료되면 최신 snapshot을 받아 일관된 상태를 재구성. 재연결 backoff/jitter와 bounded queue, slow client·탭 background, 서버 restart. 최신 상태 표시와 실제 연결 상태·stale 표시를 구분한다.
## 검증
합성 snapshot과 event stream의 순서/중복/누락/복원·cursor 만료, offline→online·장면 전환 및 자원 정리. 실제 WebSocket/SSE transport, proxy·부하 및 사용자 지연은 별도 실측. 권한 변경 시 연결/구독 범위의 재검증, 타인의 메시지 접근 금지.
