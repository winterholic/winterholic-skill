# self-review — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `039bc6a849bb9808c67cb03d1d64eb990270b79d`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 구현자와 검증자의 시선을 나눈다
작성 의도에 맞는 정상 입력만으로 테스트를 끝내면 확증 편향이 생긴다. 기준 브랜치·diff·불변식·테스트 환경을 고정하고 사용자 관점의 공개 결과, 빈/경계/실패/재시도, 기존 사용자 변경 보존을 따로 확인한다. 예: 가상 저장 함수에서 성공 값만 확인하면 실제 저장 누락 결함이 통과한다. 이후 read()를 비교하는 공개 행위 테스트에서 실패. 유효 입력 수정 뒤 잘못된 입력이 기존 값을 훼손하지 않는지도 확인.
### 판단의 범위
실제 테스트 로그가 current SHA와 일치하는지 확인하고 실행 불가를 PASS로 표시하지 않는다. 자기 검토와 별도 사람/모델의 독립 검토는 같은 증거가 아니다. 고위험 변경의 독립 검토 필요성은 프로젝트와 사용자 계약에 맞추며 모든 수정에 무조건 추가 승인 요구를 만들지 않는다.
### 검증
동일 fixture에 happy-path 테스트와 계약 전체 테스트를 비교. 실제 PR에서 시행한 리뷰/승인이 아니며 원본과 기존 read-only 경계를 보존.

## 근거와 한계
- https://google.github.io/eng-practices/review/ — Review by someone other than author; code health. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://google.github.io/eng-practices/review/reviewer/looking-for — Tests and edge cases. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
