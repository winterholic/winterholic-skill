# gemini-agents-api — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `42a280b48f3d6d3202da5298b1ae2ed690e97643`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 관리형 에이전트의 수명주기와 책임
자원 식별자·프로젝트·리전·환경 설정 버전, 실행 식별자와 결과를 구분한다. 현재 공개 문서는 Pre-GA 및 접근 조건이 있음을 명시하므로 기존 예제에 나온 엔드포인트·리전·SDK 버전을 실제 계정에서 지원한다고 가정하지 않는다. 자원 생성이 성공해도 개별 실행과 도구 결과는 실패할 수 있다. 이미 존재하는 리소스를 이름만으로 삭제/갱신 대상으로 결정하지 않는다.
가상 상태 A: 리소스 생성 응답 중 연결이 끊겼고 실제 ID 불명. 무조건 다시 생성하지 않고 공식 조회/사용자 권한 범위의 상태 확인. B: 생성 완료, 실행 실패. 실행 오류를 자원 생성 실패와 분리하고 오류 범위를 기록. C: 동시 수정으로 기준 revision이 바뀜. 지원되는 조건부 변경 기능을 확인하고 기존 사용자의 변경을 덮어쓰지 않는다.
### 환경과 검증
필요 도구와 데이터만 연결하고 네트워크/권한은 목적에 맞게 제한. 자격증명은 출력 또는 저장하지 않는다. 실제 서비스의 CRUD, 생성 리소스 비용, 상태 조회·취소 지원을 문서 및 격리된 승인 환경에서 확인해야 한다. 로컬 fixture는 자원/실행의 구분과 불명 상태만 재현; 실제 Gemini 호출이나 계정 변경 없음.

## 근거와 한계
- https://docs.cloud.google.com/gemini/platform/build/managed-agents — Managed Agents overview / Pre-GA terms, execution environment, network allowlists. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
