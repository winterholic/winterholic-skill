# 실시간 통신: 연결이 아니라 상태 수렴을 설계한다

WHATWG HTML §9.2.4 S06(378–392행)은 EventSource가 재연결에서 last event ID를 서버에 전달하는 것을 정의한다. 이 헤더 자체가 서버의 replay 저장, 처리 완료 또는 exactly-once 적용을 보장하는 것은 아니다.

## 상태 계약
서버의 authoritative snapshot, stream의 scope와 generation, event cursor, retention, 순서/중복·만료 정책을 정한다. 예: snapshot v1의 합계 10에서 v3이 먼저 도착하면 연속 delta stream의 경우 적용하지 않고 v2부터 다시 받거나 최신 snapshot으로 수렴한다. 모든 event sequence가 연속 정수인 것은 아니므로 filter/partition/opaque cursor의 경우 실제 계약을 먼저 확인한다. cursor가 만료되면 임의 gap replay를 가정하지 않는다.
연결 재시도에는 backoff, bounded queue, 화면 재진입·background, 느린 수신자와 메시지 유효기간, 처리량 및 상태 표시를 함께 설계한다. polling, SSE, WebSocket 선택은 방향과 latency, 실제 사용자 가치 및 운영 비용을 비교한다. 단방향 갱신이라도 작업 요청과 상태 stream의 권한·수명 책임을 분리한다.
## 실물
operational_contracts.py의 순수 Python model은 연속 delta stream에서 gap 감지, cursor 미전진, replay, 중복 미적용을 검사했다. 실제 브라우저 EventSource, WS, reconnect/proxy, 멀티서버, 네트워크 부하는 NOT_RUN. 실서비스의 gap 기준과 권한 변경·수신 순서·재연결을 별도 검증한다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
