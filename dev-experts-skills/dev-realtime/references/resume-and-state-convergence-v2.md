# 실시간 통신: 연결이 아닌 상태 수렴이 목표
2026-12-31 · 전문 판단
WHATWG [Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html) 공개 검색 발췌: 재연결 시 EventSource의 마지막 event ID 전달. 애플리케이션의 저장·replay·누락 처리 보장은 별도.
## 선택
polling은 단순성과 간격의 tradeoff, SSE는 주로 서버→클라이언트 스트림, WebSocket은 양방향 장기 연결. 메시지 크기·빈도·지연·proxy/모바일 제약, 연결/서버 리소스·인증 수명. 가장 단순하면서 목표를 만족하는 방식 선택.
## 수렴
snapshot의 version/cursor 이후 delta, stream 또는 업무 key별 sequence/중복, gap 발견 시 재조회 또는 보존된 replay. 예: last=4, 6 수신 시 5 누락이므로 적용 전 복구; duplicate 4는 효과 없음. 오래된 snapshot이 최신 상태를 덮지 않도록 version 비교. retention 밖이면 snapshot 재동기화. 연결 복원과 업무 완료/ACK의 의미 구별.
## 운영
heartbeat/idle 정책·재연결 backoff/jitter·bounded queue/느린 소비자와 메시지 유실 허용량. 권한 변경·로그아웃·background/resume·여러 탭. 실제 클라이언트/서버에서 disconnect·duplicate/gap·load/latency 검증. 이번 순차 상태 모델만 검사, 실제 SSE/WS 네트워크는 미실행.

## v3 판단 — 적용 조건과 실패 반례
재연결 시 Last-Event-ID는 서버가 재생 가능한 보존 로그와 cursor 계약을 제공해야 의미가 있다. snapshot revision 5 이후 delta 6,8을 받으면 7 누락을 감지하고 replay 또는 최신 snapshot을 요청. 8만 적용 후 7을 버리면 증분 효과가 유실될 수 있다. snapshot과 구독 전환 사이 race도 cursor로 보호한다. reconnect backoff와 connection 한도, heartbeat는 가용성; 사용자 권한 변경·토큰 만료·구독 scope는 별도. Redis Pub/Sub은 재생 가능한 log가 아니므로 offline 보장과 구별. 실제 SSE/WS/broker 부하 및 복구 시험 미수행.

## W7 정합성 교정
delta와 절대값 snapshot을 구분. 전송 범위 내 sequence 6 이후 8을 받으면 cursor=6 유지 후 7 replay 또는 authoritative snapshot, 이후 8 적용. 과거 버전 무시만으로는 증분 효과가 유실된다. Node 합성 순서 테스트는 gap/duplicate/replay의 최소 반례; 실제 연결, epoch·권한·subscription scope 및 crash 사이 cursor 저장은 별도.
