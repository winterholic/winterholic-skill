# systematic-debugging — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

실패를 입력·환경·버전·기대/관측 결과로 고정하고 정상 비교군과 최초로 갈라지는 경계를 찾는다. 예: 저장 성공 표시 후 재조회에서 값이 없어짐. UI 상태 표시, API 응답, 영속 저장/재조회, 배포 버전은 각각 다른 가설. 사용자에게 보이는 성공 표시를 숨기는 것과 저장 원인 수정은 다르다.
격리 fixture: cache에만 저장하는 결함과 영속 저장 후 조회하는 수정본을 같은 테스트로 대조. cache 직후 읽기 성공은 결함을 발견하지 못하지만 새 세션에서 조회하면 실패. 원인은 가상 코드에서 실제 함수의 누락으로 정해져 있으며 모든 실서비스의 같은 증상 원인이라고 일반화하지 않는다. 콜스택/business/환경/로그의 기존 4축은 유지하고 증거가 충분하면 불필요한 조사 확대를 피한다.
가설별 예상/기각 관찰과 재현 입력, 좁은 변경 및 동일 조건 회귀를 기록한다. 실제 운영 데이터나 민감한 로그를 수집하지 않는다. 합성 테스트의 red/green은 실제 앱 검증이 아니다.

## 근거 범위
https://playwright.dev/docs/best-practices — SEARCH_EXCERPT_ONLY: 사용자 관측 행동과 trace의 네트워크/DOM 근거. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
