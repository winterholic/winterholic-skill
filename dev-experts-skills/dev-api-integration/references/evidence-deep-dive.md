# 외부 API 연동: 전체 deadline과 실패 후 reconciliation

AWS Builder Center의 도구 제공 요약 S10(90–99행)은 retry 부하, circuit breaker의 모드 전환 비용과 local retry budget, 부수효과의 멱등 조건, jitter를 설명한다. 원문 전체 열람이 아니므로 세부 수치/정책을 일반화하지 않는다.

## 실패 분류
- 호출 전 준비 실패, transport timeout, HTTP error, 성공 응답 내 오류, 부분 page, 원격 commit 후 응답 유실을 분리한다.
- 요청별 timeout은 전체 작업 deadline과 다르다. 예: 시도 2초+backoff 3초+다음 시도 2초=7초면 6초 budget을 넘는다. DNS/connection/pool/read와 queue 지연까지 실제 환경에서 측정. retry는 남은 budget, provider 계약, rate limit, transient 조건, idempotency 여부에 따라 결정한다.
- 429/Retry-After는 해당 API 문서와 HTTP semantics에 맞춰 해석. 비멱등 요청은 불명확한 원격 상태를 재실행으로 덮지 않고 조회/receipt/정합을 확인.
- circuit breaker는 무조건적 필수 부품이 아니다. 빠른 실패의 사용자 의미, recovery 모드, fallback의 freshness, token budget/concurrency limiter·queue와 비교한다. SDK 내장 재시도 위의 추가 재시도로 증폭시키지 않는다.
- 수집 API의 성공과 목적지 저장 성공을 분리. source cadence, expected calendar/keys, full vs partial response, page cursor, late revision, rate-limit와 재수집 범위, durable receipt를 확인. 소유권 계약에 맞춰 불필요한 원본 중복 보관을 피한다.

## 검증
로컬 deadline 산술과 receipt model만 실행했다. 실제 외부 호출, fault injection, 공급원 quota/약관, transport retry/timeout, 수신 DB는 NOT_RUN. 원격 결과를 임의 성공으로 표시하지 않는다.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
