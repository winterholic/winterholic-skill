# Git: 객체와 참조, 작업 공간의 구분
공식 [bisect](https://git-scm.com/docs/git-bisect), [worktree](https://git-scm.com/docs/git-worktree) 검색 발췌 확인. bisect는 판정 가능한 역사 구간에서 회귀 시작점을 좁히고, worktree는 별도 checkout을 공유 저장소 객체에 연결한다.
## 모델
commit은 tree/parent/metadata를 가진 불변 객체, branch는 이동하는 ref. index/working tree/HEAD의 차이. detached HEAD에서 만든 commit은 ref를 확보해야 장기 보존 가능; reflog는 로컬 기록이며 만료/GC/clone에서의 보존을 보장하지 않는다. merge는 관계를 기록, rebase는 commit 재작성. 공개 이력 변경보다 revert를 우선하고 예외는 협업 계약과 명시 승인. remote head와 예상 부모를 비교해 동시 갱신 보호.
## 작업 격리와 회귀
worktree는 working directory/index를 분리하지만 객체/일부 설정/ref를 공유. 동일 branch의 동시 checkout 제한, untracked 파일·환경·캐시 격리를 확인. bisect에는 known good/bad, 동일 환경·결정적 test oracle 필요. 빌드 불가 revision은 skip, 여러 결함/비단조 동작이면 결과 모호. 원인 commit과 실제 원인 코드를 구분.
## 검증
임시 repo에서 commit·bisect·bisect reset 실행. worktree/revert는 미실행. 실제 사용자 repo의 이력 변경이나 자격 정보 작업은 하지 않음. 비밀 유출 대응은 권한 회수·회전 및 운영 정책 우선.
