# git-advanced — 전문 판단 심화 (2026-12-30)

핵심 질문: 공유 이력에서 변경을 되돌릴 때 무엇을 보존해야 할까?

기존 역할/trigger는 유지한다. 기존 도메인 reference와 함께 읽되 해당 의사결정에 필요할 때만 로드한다.

## 이력·트리·의도의 세 층
merge revert는 지정된 parent를 기준으로 반대 변경을 기록하며 원래 merge를 이력에서 삭제하지 않는다. 따라서 이후 동일 브랜치를 다시 merge해도 이미 조상인 기존 변경이 자동으로 다시 들어오지 않을 수 있다. 변경의 부재와 조상 관계의 부재를 구분한다.
- 아직 공유하지 않은 작업은 저장된 참조와 작업 상태를 확보하고 정리 방식을 비교. 공유된 변경은 협업자를 고려해 일반적인 revert를 먼저 검토. merge revert에는 parent 순서와 실제 tree 차이, 이후 재통합 계획을 사전에 검토하고 격리 복사본에서 재현한다.
- 사고 예시: 기능 merge M을 취소해 기능은 사라졌지만 M은 ancestor에 남았다. 같은 feature tip을 재통합한다고 기존 기능이 돌아온다고 가정하면 오류. 복구 시 revert-of-revert와 새로운 수정 커밋의 선택을 실제 DAG/의도된 tree로 비교하고 회귀 테스트.
- push 성공, branch head 일치, CI 통과, 배포 artifact는 서로 다른 증거다. 동시 변경이 있을 때 예상 head 확인을 생략하거나 다른 사람 작업을 덮지 않는다. 비밀 노출 대응은 키 회전이 먼저이며 history 정리만으로 충분하지 않다.
- 검증: disposable repo에 2-parent merge, revert, 후속 merge, tree/ancestor 비교. 이력 rewrite 없이 복구 시나리오를 설계. 실제 팀 브랜치 정책과 업무 코드 동등성은 별도.

## 근거와 검증 범위
- 원전: https://git-scm.com/docs/git-revert (OPTIONS: --mainline parent-number). 2026-12-30 열람한 관련 부분만 근거로 사용; 전체 원전·모든 버전·기존 역사 사례 재검증 아님.
- 위 예시와 의사결정은 자체 합성 및 설계 제안이며 외부 실측 결과가 아니다. target runtime, 실물 과업, 독립 A/B/C 평가는 미실행.

## 2차 실행 검증 (2026-12-30)
Git 2.47.3 임시 저장소에서 merge revert가 트리 변경을 제거하되 ancestry를 유지하고 재merge로는 복원되지 않음을 실제 확인. revert of revert 검증 포함. 운영 브랜치 변경 없음. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
