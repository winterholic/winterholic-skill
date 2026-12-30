# gemini-interactions-api — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `e985c8c49c8af0014f6bf3d1110e173fa57f6f16`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 상태 보존과 실행 상태를 분리
서버 관리 대화의 이전 interaction ID, 현재 실행 ID, 원래 요청과 실제 응답 단계, 실행 상태, 사용량, 저장 정책을 각각 기록한다. 공식 설명은 이전 interaction ID로 이어지는 상태와 별도 background 실행을 소개하지만 실제 저장 기간/모델/옵션은 선택한 환경의 최신 조건을 확인. 클라이언트 연결 끊김은 서버 작업 완료도 실패도 아니다.
가상 stream이 중간에 종료되면 마지막으로 확인한 실행 ID와 공식 상태 조회 결과로 판단. 상태 미확인은 자동 성공/자동 재실행이 아니다. 부작용 도구 결과는 별도 ledger의 operation ID와 실제 확인 결과를 연결하고, 이력 복원에서 동일 이벤트를 두 번 합산하지 않는다. API가 제공하지 않는 idempotency 보장을 주장하지 않는다.
### 검증
모의 상태 진행·완료·오류·취소·연결 유실을 비교한다. 실제 서버 상태 명칭과 이벤트 schema는 공식 API의 해당 버전에 맞춰 adapter에서 매핑할 것. 이 예제의 상태값은 내부 교육 모형이며 Gemini 실제 enum이 아니다. 원본 버전과 모델 목록, 자격증명, 실제 요청은 검증하지 않았다.

## 근거와 한계
- https://docs.cloud.google.com/gemini/platform/models/capabilities/interactions — Interactions overview / previous_interaction_id, steps, background. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api — REST reference / get and response metadata. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
