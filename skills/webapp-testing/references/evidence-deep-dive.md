# webapp-testing — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

사용자 여정의 상태를 입력 가능→동작→결과→재조회/새 세션→오류 복구로 정의. 클릭 가능함·토스트·저장 완료는 다른 증거. 합성 app의 정상 저장과 transient UI-only 저장을 동일 입력으로 비교하고 새로고침 후 보존 여부를 확인. 로딩은 고정 sleep 대신 기대 상태를 기다리며 timeout은 실패 원인을 기록.
키보드로 도달/실행, 모바일 폭과 라벨·잘림, 오류 상태에서 입력 유지 및 다시 시도, 변경의 실제 부작용을 검증. Playwright Chromium/WebKit과 실제 Safari/iOS를 동일 결과로 기록하지 않는다. fixture 및 계정은 허가된 격리 테스트 범위로 한정하고 실제 사용자 데이터를 변경하지 않는다.
공통 HTML은 실제 브라우저 테스트를 위한 시작 자료. 이번에는 JS isolate로 저장 행위의 결함/수정 대조를 실행했으나 브라우저에서 파일을 열거나 자동 테스트를 실행한 것은 아니다. 실제 스크린샷/모바일/보조기기 및 flaky 여부 미확인.

## 근거 범위
https://playwright.dev/docs/test-assertions — SEARCH_EXCERPT_ONLY: 조건 기반 재시도 assertion과 timeout. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
