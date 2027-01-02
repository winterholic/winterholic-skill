# TDD 적용과 행동 검증
RED의 기대 실패(요구 assertion)와 환경 오류를 구분. GREEN은 최소 구현, REFACTOR는 외부 행동 유지. 이미 작성된 코드가 있다면 삭제하지 않고 보존한 채 독립 계약/회귀 테스트를 추가하거나 격리된 임시 이전 구현·mutation으로 검출력을 확인. 이를 엄밀한 test-first 이력이라 부르지 않는다.
예: 정렬 기능은 순서와 원소 multiset 두 불변식으로 정답을 확인. 기존 구현이 중복을 버리는 결함을 반례로 검출. 실패 시 테스트 기대값의 근거도 다시 확인한다. mock은 경계 격리에 유용하나 실제 DB transaction/브라우저 동작을 대체하지 못한다.
탐색 spike/설정/문서/시각 작업은 적용 가능한 검증을 선택, 기존 코드나 사용자 작업을 자동 삭제하지 않는다. 실제 TDD 성과 비교 미실행.

## v3 판단 — 실제 계약과 반례
RED가 import failure, fixture 권한 오류, 잘못된 selector 때문에 실패했다면 결함을 포착한 테스트가 아니다. 의도한 assertion이 기존 구현에서 깨지는 증거와 수정 후 동일 조건 통과를 남긴다. 예: 저장 실패 후 성공 UI를 표시하는 버그는 mock 호출 횟수보다 표시 상태와 실제 저장 여부를 검증. baseline에서 이미 통과하면 기존 contract의 보호 테스트로 유지할 수 있지만 새 red-green 증거는 아님. legacy/incident/탐색 작업은 안전한 characterization test 또는 사후 회귀를 선택하며 test-first였다고 주장하지 않는다. refactor에서 테스트 의미를 바꿔 실패를 숨기지 않는다.
