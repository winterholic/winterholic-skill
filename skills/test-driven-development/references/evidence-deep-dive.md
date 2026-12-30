# test-driven-development — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

테스트의 red는 의도한 계약 위반 때문에 실패해야 한다. import 실패, fixture 오염, 네트워크 환경 오류와 요구 동작 실패를 구별한다. 같은 공개 저장/조회 계약에 정상·빈 값·새 세션 복구를 검사. 이미 있는 사용자 코드를 삭제하지 말고 characterization test와 최소 수정으로 진행할 수 있다. mock 호출 횟수는 비용/부작용 계약 자체가 아닌 경우 과도한 결합을 피한다.
공통 fixture는 결함 구현의 재조회 실패와 수정 구현의 통과를 동일 계약으로 관측하며, 결함 구현이 실패해야 한다는 assertion을 실행한다. 단순 정상 케이스가 결함도 통과하는 반례를 포함. 실제 프로젝트의 회귀 범위와 독립 mutation testing은 별도.
명시적 사용자/프로젝트 규칙 및 탐색·시각 작업에 맞는 검증 방식을 보존. TDD를 선택하지 않은 작업을 TDD라 부르지 않고, 구현 또는 테스트 중간 단계마다 불필요한 승인으로 진행을 막지 않는다. 실험이 실제 TDD 개발 과정 전체를 재현한 것은 아님.

## 근거 범위
https://playwright.dev/docs/best-practices — SEARCH_EXCERPT_ONLY: 내부 구현 세부 대신 외부 행위에 대한 테스트. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
