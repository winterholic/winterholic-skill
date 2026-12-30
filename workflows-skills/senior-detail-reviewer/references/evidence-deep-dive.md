# senior-detail-reviewer — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

finding 단위로 기준 SHA, 실제 실행 경로, 전제, 위반 계약, 사용자 영향, 반증을 고정한다. 가상 null 검사 누락 지적에 모든 호출 경로의 non-null 불변식이 확인되면 오탐 근거 후보. 한 호출자가 외부 값인지 확인되지 않으면 UNKNOWN/사람 확인. 두 평가자가 같은 추정을 말한다고 실제 코드 증거가 생기는 것은 아니다.
같은 저장 결함의 두 지적은 root cause ID로 연결하되 서로 다른 실패 행위는 검증에서 보존. 정밀 판정은 read-only이며 수정·git 반영하지 않는다. 기존 만장일치 gate는 유지하고 유효/오탐/미확인과 독립성 여부를 명시한다.
합성 3개 finding의 정상/결함/근거 부족 판정을 기준으로 잘못 기각된 실제 결함과 부정확하게 확정된 오탐을 따로 평가. 코드 건강과 사소한 취향을 구분하되 실제 independent reviewer 실행 및 검출률은 미검증.

## 근거 범위
https://github.com/google/eng-practices/blob/master/review/reviewer/standard.md — SEARCH_EXCERPT_ONLY: 코드 건강과 선택적 nit의 구분. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_b.cjs), [상태 비교 HTML](../../../docs/refactoring-plan-v2/staging/examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
