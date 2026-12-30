# agentic-architecture — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 과업의 불확실성과 책임
고정된 입력 정제/조회/변환은 결정적 코드나 순차 워크플로가 후보. 파일 수·조사 경로가 사전 확정되지 않는 업무는 제한된 자율 탐색 후보. 독립성이 높은 비교 조사만 분업하고 공유 상태를 갱신하는 작업은 소유권·버전·충돌 계약을 둔다.
가상 20개 요청: 단일 호출 15 성공/40초, 고정 워크플로 17/65초, 분업 17/140초(합계 임의). 품질이 같아 보이는 두 구성의 비용과 실패 원인, 실제 task mix를 비교. 에이전트 수나 토큰 수를 성능 지표로 삼지 않는다. 자동 재시도는 조회·로컬 순수 작업과 외부 부작용이 이미 발생했을 수 있는 쓰기를 구분한다. 후자는 성공 여부 확인 및 명시된 멱등 계약이 없으면 무작정 재시도하지 않는다.
관측은 trace ID, 단계별 입력/결과 상태, 중단·재개 기준, 사용 권한, 비용/시간, 실제 목표 성공을 포함. 사용자 의도와 승인 경계를 초과하지 않는다. 모델 평가와 실제 end-to-end 결과를 분리. 실제 모델 비교 실험은 미수행.

## 근거 범위
https://www.anthropic.com/research/building-effective-agents — SEARCH_EXCERPT_ONLY: workflows vs agents; 단순한 구성부터 복잡도 증가. 검색에 실제 반환된 관련 발췌만 참조. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.
