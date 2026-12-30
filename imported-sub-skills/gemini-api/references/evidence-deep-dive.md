# gemini-api — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `6862f816f630f1b24d0731ac89e90b4c84ed0845`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 기능 요구를 SDK 선택과 분리
사용 목적, 데이터 종류·크기, 모델 지원, 응답 지연, 결과 품질, 과금·권한·데이터 정책, 실패 시 행동을 먼저 결정한다. Google Gen AI SDK의 공통 인터페이스가 실제 두 환경의 모델/인증/기능/제한이 모두 같다는 뜻은 아니다. 기존 코드의 패키지 버전과 API 대상·지역·현재 공식 기능표를 맞춘다. 모델 ID나 단가를 추측하지 않는다.
### 구조화 응답의 두 번째 검증
가상 주문 분류 결과는 category enum, evidence IDs, confidence의 범위와 unknown 상태를 갖는다. JSON 파싱과 schema 적합성, 실제 근거와 의미의 정합성은 다르다. 올바른 JSON으로 존재하지 않는 evidence ID를 반환해도 실패. 빈 응답/종료 사유/차단/부분 스트림/사용량 미확인과 정상 성공을 구분한다. 실제 요구 없는 Live/멀티턴/캐시를 추가하지 않는다.
### 비용과 실험
입력/출력/캐시/모달리티의 관측 사용량을 구분하고 현재 가격표·통화·리전으로 환산. 누락 사용량을 0으로 간주하지 않는다. fixture는 모델 호출 대신 만들어 낸 응답을 검사하며 실제 모델 정확도, schema 지원의 전 범위, 가격 또는 SDK 호환성 증거가 아니다.

## 근거와 한계
- https://docs.cloud.google.com/gemini/platform/models/sdks?hl=en — Google Gen AI SDK / Developer API vs Gemini platform. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://docs.cloud.google.com/gemini/platform/models/capabilities/control-generated-output — Structured output / supported schema and propertyOrdering. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
