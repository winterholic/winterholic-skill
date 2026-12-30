# senior-review — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

peer-pr은 변경 계약과 회귀, pre-submit은 실제 작업의 출고 위험, WIP는 방향/미완성 경계, audit는 현재 시스템의 실제 동작과 구조적 위험으로 기준을 바꾼다. 모든 시나리오에 동일 지적 수를 목표로 하지 않는다. diff 또는 기준 SHA, 실제 경로, 사용자의 목적, 영향과 반증 가능성을 먼저 고정한다.
예: 일부 저장 완료 후 실제 재조회에서 값이 사라지는 결함은 핵심 가치의 실패. 변수명 취향과 같은 severity가 아니다. 작은 정상 리팩터링에 완벽주의로 block하지 않고 증거 없는 주장을 finding으로 확정하지 않는다. 동일 근본원인의 여러 증상은 중복 집계하지 않되 영향은 보존.
독립 검증과 sweep는 현재 계약을 유지하고 완전성 보장으로 표현하지 않는다. 미검사 범위, 실제 실행 유무, 불확실성 및 재현을 보고. 독립 평가에서 정답 결함/정상 사례를 섞어 precision/recall/심각도/비용을 비교. 실제 에이전트 리뷰 결과 미실행.

## 근거 범위
https://github.com/google/eng-practices/blob/master/review/reviewer/standard.md — SEARCH_EXCERPT_ONLY: 코드 건강 저하 방지와 진행 가능성, nit 분리. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
