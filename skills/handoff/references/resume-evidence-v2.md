# 인계의 핵심은 재개 가능한 상태
기존 일반/task 파일 경로·보존 방식 유지. 다음 작업자가 실제로 해야 할 일, 결정/이유·변경 불가 조건, 현재 repo/branch/revision·dirty state(관측한 경우), 적용/미적용, 실패/미실행, 재현 명령 및 위치, 막힌 조건. 사실/가설/사용자 요청/작성자 제안 분리. 관측 못 한 상태는 UNKNOWN. 비밀·토큰·개인정보·원문 전체 대신 필요한 참조와 최소 정보.
예: '테스트 끝' 대신 'commit X의 A 8/8, 실제 배포 미실행; 다음은 B 확인'. 다음 세션은 실제 최신 head를 다시 읽고 충돌 시 조정한다. 인계가 실행 권한을 새로 부여하지 않는다. 독립 재개 실험 미실행.

## v3 판단 — 실제 계약과 반례
resume record 최소 계약: repository+branch+observed HEAD, dirty/remote state(미관측 UNKNOWN), 목표·제약·결정 이유, 완료 증거의 command/scope/result/revision, pending work, blocker, 권한 범위. 예: A 테스트가 commit X에서 통과하고 Y에서 코드 수정되면 X 결과를 Y 검증으로 재사용하지 않는다. 인계 이후 remote 변경을 다시 확인하고 동일 파일 변경은 조정. 병렬 작업에서는 각 작업자의 범위·commit·충돌 여부를 기록하고 다른 작업자의 uncommitted work를 삭제하지 않는다. 민감값은 경로/키 이름만 기록. 인계 포맷/기존 보존 정책 유지; 실제 독립 세션 재개 NOT_RUN.
