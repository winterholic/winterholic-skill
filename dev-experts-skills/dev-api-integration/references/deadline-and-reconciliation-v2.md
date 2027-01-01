# 외부 API 통합의 실패 계약
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/)와 AWS [timeouts/retries/backoff](https://builder.aws.com/content/3NBjkneiEt3JRTVmJ6k9pgeotJa/exponential-backoff-and-jitter-timeouts-and-retries-on-aws) 검색 발췌 확인: 재시도는 일시 장애와 멱등성, 전체 시간 예산에 의존한다.
## 계약
connect/read/전체 deadline과 pool wait 구분, 호출자 deadline 전달. 3계층에서 각 3회 시도는 최악 27회 downstream 호출; 하나의 책임 층과 총 예산 설정. 429/503 등은 실제 API의 Retry-After/정책에 맞추고 인증/validation 오류는 무조건 재시도하지 않는다. jitter·retry quota·bounded concurrency. 외부 API의 버전·페이지·rate limit·허용 사용 범위 확인.
## 미확정 결과
상대가 처리한 뒤 응답이 유실될 수 있다. 쓰기 요청에 상대 API가 지원하는 idempotency key와 payload identity를 사용하거나 승인된 상태 조회로 재조정. 로컬 성공 기록과 실제 상대 효과는 동일 transaction이 아니다. webhook은 제공자가 정의한 인증·timestamp/재전송 검증과 업무 ID 중복 처리, 상태 버전/순서·재처리 계약. 민감한 응답과 자격 정보는 로그 제외.
## 검증
모의 transport에서 timeout/일시 오류/영구 오류/응답 형식 변경·중복 및 미확정 결과 대조. 실제 외부 서비스의 권한/limit/내구성 검증은 별도. 자체 fixture의 로컬 transaction 예는 외부 효과의 exactly-once를 입증하지 않는다.

## v3 판단 — 불확정 외부 효과의 상태 머신
외부 호출 timeout은 업무 실패의 증거가 아니다. 상대가 commit한 후 응답이 유실될 수 있다. local operation을 pending→confirmed/failed/unknown으로 나누고 unknown에서 동일 업무 키로 제공자 상태를 확인하거나 제공자 멱등 계약의 유효기간 안에서 재시도한다. 새 키로 재시도하면 별도 업무 효과가 될 수 있다. 제공자가 조회/멱등성을 제공하지 않으면 자동으로 exactly-once를 보장할 수 없으므로 사람 확인 또는 업무 보상 경로를 설계.
deadline은 connect/read 각각의 timeout 총합과 다르다. pool wait, 재시도 간격, 응답 처리까지 남은 전체 예산에 포함. webhook은 검증 완료→durable 수락→ACK→비동기 효과/재처리 순으로 분리하며, ACK 전 durable 기록 실패와 ACK 유실을 테스트한다. 내부 업무 DB와 외부 효과의 트랜잭션은 구별.
검증: 공용 inbox rollback·redelivery·same ID different payload를 로컬 SQLite에서 재현. 실제 제공자 연결, 서명 테스트, timeout transport, provider의 멱등 범위는 미검증.
