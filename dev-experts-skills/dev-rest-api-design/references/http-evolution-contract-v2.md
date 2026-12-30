# HTTP API: 전송 의미와 업무 계약
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/) 및 [9457](https://www.rfc-editor.org/rfc/rfc9457.html) 공식 발췌: 멱등은 동일 요청의 의도된 효과가 동일한 것, 응답까지 항상 같은 의미는 아님. Problem Details는 machine-readable error 구조.
## 계약
GET은 safe 의미(관측 로그 등 부수효과와 구분), PUT/DELETE의 멱등 의미, POST/PATCH는 업무 계약에 따라 다름. 201 생성·Location, 202 수락/완료 미확인, 204 body 없음, 409 충돌, 412 조건 실패, validation 오류는 명시된 계약. If-Match/ETag의 조건부 변경으로 일부 lost update 방지; 실제 권한·DB transaction은 별도. 복잡한 작업은 명사형 리소스/command endpoint 중 소비자가 이해하고 상태 확인 가능한 쪽.
## 호환성
필드 추가도 strict consumer/enum exhaustive parser/생성 코드에 breaking 가능. optional vs required·null vs missing·default·정렬·에러·pagination 동작과 공개 계약을 테스트. opaque cursor라도 scope/order/version 계약 필요. 목록 크기 상한과 안정적인 tie-breaker, snapshot 여부.
## 재시도와 오류
업무 idempotency key는 범위·payload identity·결과·만료·동시 요청 정책. timeout 후 상태 확인. problem type/status/안정적 오류 코드와 사람이 읽는 detail 분리; 내부 스택/민감값 미노출. 실제 API/SDK compatibility 검증 별도. local fixture는 멱등 상태와 충돌의 축소 모델.
