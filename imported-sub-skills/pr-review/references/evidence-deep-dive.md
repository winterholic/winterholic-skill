# pr-review — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `3b9fe07686eec9ab9575186368136441db33a48c`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 피어 리뷰의 위험 깊이
base/head SHA와 실제 요청 목적, 공개 계약과 호출자, diff 외 의존 관계를 고정한다. 빠른 리뷰의 핵심은 고위험 경로와 재현 가능한 결함이지 대규모 보고서의 분량이 아니다. 가상 diff에서 비동기 저장 반환을 기다리지 않고 성공을 표시하는 경우, 이후 실패와 재조회 결과를 입증. 이름이나 스타일 차이만 있다면 nit과 구분. 변경되지 않은 결함은 현재 PR의 변경 위험과 분리.
### 증거 카드
finding에는 정확한 위치/기준 SHA, 발생 조건, 기대 계약과 실제 결과, 영향, 반례 및 제안 범위를 남긴다. 단순 추정은 미확정. 동일 원인의 여러 증상은 묶고 영향과 재현은 유지한다. 사용자 요구에 부합하는 작은 변경인지 비교하며 코드 줄수로 ROI를 단정하지 않는다.
### 경계
read-only 원본 규칙 보존. 외부 PR 승인/코멘트 작성/코드 수정은 권한을 별도 확인. 심층 리뷰가 필요한 경우에도 기존 선택적 검증 철학을 유지. 합성 코드/판정 과제만 제공하며 실제 리뷰 성능, 독립 평가 및 원본 연결은 미실시.

## 근거와 한계
- https://google.github.io/eng-practices/review/reviewer/looking-for — Review correctness, context, tests and nonblocking style nits. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
