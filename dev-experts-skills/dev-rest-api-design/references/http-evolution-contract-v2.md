# HTTP API: 전송 의미와 업무 계약
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/) 및 [9457](https://www.rfc-editor.org/rfc/rfc9457.html) 공식 발췌: 멱등은 동일 요청의 의도된 효과가 동일한 것, 응답까지 항상 같은 의미는 아님. Problem Details는 machine-readable error 구조.
## 계약
GET은 safe 의미(관측 로그 등 부수효과와 구분), PUT/DELETE의 멱등 의미, POST/PATCH는 업무 계약에 따라 다름. 201 생성·Location, 202 수락/완료 미확인, 204 body 없음, 409 충돌, 412 조건 실패, validation 오류는 명시된 계약. If-Match/ETag의 조건부 변경으로 일부 lost update 방지; 실제 권한·DB transaction은 별도. 복잡한 작업은 명사형 리소스/command endpoint 중 소비자가 이해하고 상태 확인 가능한 쪽.
## 호환성
필드 추가도 strict consumer/enum exhaustive parser/생성 코드에 breaking 가능. optional vs required·null vs missing·default·정렬·에러·pagination 동작과 공개 계약을 테스트. opaque cursor라도 scope/order/version 계약 필요. 목록 크기 상한과 안정적인 tie-breaker, snapshot 여부.
## 재시도와 오류
업무 idempotency key는 범위·payload identity·결과·만료·동시 요청 정책. timeout 후 상태 확인. problem type/status/안정적 오류 코드와 사람이 읽는 detail 분리; 내부 스택/민감값 미노출. 실제 API/SDK compatibility 검증 별도. local fixture는 멱등 상태와 충돌의 축소 모델.

## v3 판단 — 멱등·동시성·진행 상태는 서로 다른 계약
[RFC 9110 §13.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match). 두 편집자가 version 4를 읽고 서로 다른 변경을 할 때 강한 ETag/If-Match로 조건을 전달하고 실제 DB의 단일 조건부 쓰기로 묶는다. 오래된 조건은 보통 412로 응답하고 최신 표현을 읽어 재편집하도록 한다. 사전 조회 후 무조건 UPDATE하면 race가 남는다. 멱등 키는 동일 업무 의도 중복 억제이고 version 조건은 다른 쓰기의 lost update 방지이므로 둘은 대체하지 않는다.
202는 완료가 아니라 수락. 오래 걸리는 명령은 operation ID와 상태 조회 계약을 두고 완료/실패/미확정의 표현 및 재시도 조건을 정의. 페이지 cursor는 단지 opaque 토큰이 아니라 정렬 키+tie-breaker, filter/scope, 데이터 변경 중 snapshot 여부의 계약이다. offset 또는 keyset 각각의 누락·중복 반례를 문서화.
실행: 공용 SQLite 조건부 update에서 이전 revision 요청이 0행 갱신을 확인. 실제 HTTP, SDK 호환성 및 부하 검증은 NOT_RUN.

## W7 정합성 교정
[RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)의 idempotent는 의도된 서버 효과에 대한 계약이다. 응답과 모든 부수 기록이 동일하다는 의미 아님. 비멱등 요청 자동 재시도는 동일 의도 효과의 보장 또는 원 요청 미적용의 신뢰 가능한 증거 필요. idempotency key는 인증 범위·payload hash·in-flight·retention 및 동시 충돌을 서버가 구현해야 한다. 단순 상태조회 miss는 지연 commit을 배제하지 못함.
