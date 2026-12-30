# web-design-guidelines — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

공식 원본과 local companion을 분리. 코드 리뷰 finding은 실제 파일/줄, 원본 규칙 위치·버전·재현 상태 및 영향으로 적는다. 키보드 포커스가 표시되지 않는 버튼은 실제 검증 가능한 결함 후보. 높은 밀도의 업무 표나 의도된 강조 카드의 존재만으로 규칙 위반이라고 부르지 않는다. WCAG 등 개별 기준의 레벨·예외를 확인하고 다른 규칙 전체의 준수로 확대하지 않는다.
같은 기능의 포커스 표시 있는/없는 합성 컨트롤과 두 시각 문법을 비교하여 실제 키보드 경로와 시각 결과를 평가. 포커스 색상만으로 보조 기술 전체가 작동한다는 결론 금지. 현재 local companion은 기존 upstream entrypoint를 수정하지 않고 유지하며 runtime 연결은 아직 구현하지 않는다. 별도 도구가 companion을 읽는다고 추측하지 않는다.
정상·위반·의도적 예외의 오탐과 누락을 독립 평가하는 과제를 정의. 실제 upstream 최신 가이드 전문/버전, 렌더 및 런타임 통합 미검증.

## 근거 범위
https://www.w3.org/WAI/WCAG21/Understanding/focus-visible.html — SEARCH_EXCERPT_ONLY: 포커스 표시의 접근성 요건. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
