# mcp-builder — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 소비자 과업에서 계약 설계
조회와 변경을 분리하며 입력의 필수값, 단위, pagination, 결과의 정본/누락/부분 실패, 권한 요구를 정의. 목록의 정상 0건과 권한 부족은 서로 다른 응답. 재시도 가능한 오류와 사용자가 입력/권한을 수정해야 하는 오류의 상태를 명확히 구분. 실제 사용 중인 SDK·협상된 프로토콜 버전의 계약을 확인하고 새 기능을 추측하지 않는다.
격리 모의 서비스에서 조회 결과 {status:OK,items:[]}와 {status:PERMISSION_REQUIRED}를 각각 평가. 변경 요청은 사용자가 승인한 목적/대상/값과 일치해야 하며 동일 요청의 멱등성을 서버의 계약과 결과 조회로 확인. 새 요청이거나 상태 미확인일 경우 재시도를 함부로 수행하지 않는다.
공통 fixture는 in-memory 읽기 함수만 실행하며 MCP wire protocol/SDK 서버의 실제 호환성 테스트가 아님. 실제 sandbox 서버에서 schema/오류/부분 결과/권한/페이지네이션을 검증할 별도 과제. 비밀이나 타 시스템 접근 없음.

## 근거 범위
https://modelcontextprotocol.io/specification/2025-11-25/server/tools — SEARCH_EXCERPT_ONLY: tool execution errors와 protocol errors의 구분(2025-11-25 문서). 검색에 실제 반환된 관련 발췌만 참조. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.
