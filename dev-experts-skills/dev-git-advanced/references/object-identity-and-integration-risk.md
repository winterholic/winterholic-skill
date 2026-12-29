# 객체 정체성과 통합 위험
commit은 tree·parent·metadata를 참조하며 branch는 움직이는 참조다. 같은 파일 내용의 commit도 parent/metadata가 다르면 다른 객체다. index, worktree, commit, local ref, remote ref를 구분하고 충돌 해결 전 각 상태를 관측한다. merge는 이력 통합, rebase는 새 commit 생성, revert는 반대 변경의 새 commit이다. 공유 브랜치의 기존 이력을 임의 재작성하지 않는다.
## 복구와 검증
[Git reflog](https://git-scm.com/docs/git-reflog)와 [Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery.html): reflog는 로컬의 참조 변경 기록이며 영구 백업이 아니다. 복구 가능성이 있는 상태에서 추가 파괴적 변경을 피하고 기존 참조/작업 내용을 보존한다. 비밀 노출은 자격증명 폐기·회전·접근 영향 검토가 우선이며 이력 정리만으로 이미 복제된 비밀을 회수할 수 없다.
독립 임시 repo에서 분기·merge·conflict·revert의 tree와 parent를 확인. 브랜치 업데이트 전 예상 head 검증, 동시 변경은 재확인하고 기존 작업을 덮지 않는다. 단순 commit 생성 성공과 실제 branch 반영·CI·배포를 구분. 업무의 코드 동등성은 별도 테스트.
