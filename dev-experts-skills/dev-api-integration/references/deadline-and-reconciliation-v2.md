# 외부 API 통합의 실패 계약
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/)와 AWS [timeouts/retries/backoff](https://builder.aws.com/content/3NBjkneiEt3JRTVmJ6k9pgeotJa/exponential-backoff-and-jitter-timeouts-and-retries-on-aws) 검색 발췌 확인: 재시도는 일시 장애와 멱등성, 전체 시간 예산에 의존한다.
## 계약
connect/read/전체 deadline과 pool wait 구분, 호출자 deadline 전달. 3계층에서 각 3회 시도는 최악 27회 downstream 호출; 하나의 책임 층과 총 예산 설정. 429/503 등은 실제 API의 Retry-After/정책에 맞추고 인증/validation 오류는 무조건 재시도하지 않는다. jitter·retry quota·bounded concurrency. 외부 API의 버전·페이지·rate limit·허용 사용 범위 확인.
## 미확정 결과
상대가 처리한 뒤 응답이 유실될 수 있다. 쓰기 요청에 상대 API가 지원하는 idempotency key와 payload identity를 사용하거나 승인된 상태 조회로 재조정. 로컬 성공 기록과 실제 상대 효과는 동일 transaction이 아니다. webhook은 제공자가 정의한 인증·timestamp/재전송 검증과 업무 ID 중복 처리, 상태 버전/순서·재처리 계약. 민감한 응답과 자격 정보는 로그 제외.
## 검증
모의 transport에서 timeout/일시 오류/영구 오류/응답 형식 변경·중복 및 미확정 결과 대조. 실제 외부 서비스의 권한/limit/내구성 검증은 별도. 자체 fixture의 로컬 transaction 예는 외부 효과의 exactly-once를 입증하지 않는다.
