# senior-loop-developer — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

finding ID·기준 SHA·관련 원인·수정 파일 및 계약의 의존관계로 작업 묶음을 만든다. 예: 저장 직후 토스트는 정상이나 재조회가 실패하는 두 지적은 같은 영속 저장 누락에서 파생될 수 있음. 한 변경으로 두 finding을 처리하되 각각의 회귀 조건을 별도로 검증. 공유 데이터 계약/스키마 수정은 독립 파일이라도 순서를 조정.
큐는 판단→수정 후보→구현→검증→처리 결과로 구분. 중단 후 재개는 마지막 확인된 상태와 현재 SHA/WIP를 대조하고 검증 실패를 완료로 변경하지 않는다. 실제 변경·권한 범위는 기존 계약 유지. 재검증/2차 리뷰 실패와 수정 자체 실패를 분리하며 후속 실행이 불가하면 남은 항목을 명시.
공통 합성 fixture는 같은 root cause의 finding 묶음과 필수 검증의 실패/미실행 상태를 점검한다. 실제 다중 에이전트, 리포트 append, 코드 변경의 전체 워크플로 실행 또는 배포는 미검증.

## 근거 범위
https://github.com/google/eng-practices/blob/master/review/reviewer/standard.md — SEARCH_EXCERPT_ONLY: 코드 품질을 유지하면서 작업 진행을 허용하는 리뷰 원칙. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
