# CI/CD: 검증된 동일 산출물을 승격한다
2026-12-31 · 전문 판단
GitHub 공식 [Deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments), [Concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency) 검색 발췌 확인. 환경 gate/secret 접근과 실행 동시성의 구분, pending run 취소 정책은 설치 환경 문서 확인.
## 빌드 계약
commit, lockfile, toolchain, target architecture, artifact digest, test receipt. build once/promote same artifact가 가능한 경우 환경별 재빌드보다 재현성에 유리. cache key에 입력 범위 명시; cache miss와 cold build도 검증. 로컬과 CI의 OS/의존/시간/권한 차이를 진단; 로컬 실패가 반드시 CI 실패를 뜻하지 않는다.
## 배포
환경별 승인/권한·대상 버전·동시 배포 경합. 오래된 run이 새 버전을 덮지 않도록 목표 revision과 실제 상태 확인. 테스트 성공, artifact 생성, 배포 요청, rollout 완료, 실제 사용자 과업 통과는 별도 게이트. DB migration은 구/신 버전 동시 운영과 rollback 가능 범위 고려. destructive 변경은 명시 승인 및 복구 계획.
## 검증
실패 artifact/캐시 미스/배포 취소·실패/rollback을 격리 환경에서 실행. wave11 artifact hash·원자적 local activation/rollback은 실제 CI runner·registry·운영 배포의 대체가 아니다.

## v3 판단 — 검증한 artifact만 승격하고, 오래된 배포를 거절한다
[GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use). PR code와 privileged deployment의 실행 경계를 분리한다. 특히 pull_request_target의 신뢰된 workflow 안에서 미검증 PR 코드를 checkout/실행하면 권한이 높은 실행 경계가 깨진다. 최소 GITHUB_TOKEN 권한, 필요한 job에 한정된 OIDC/secret, 검증된 SHA pin과 의도적 업데이트를 사용. PR cache/artifact를 trusted build로 가져올 경우 provenance/입력 및 쓰기 권한을 확인.
build commit·lockfile·platform·artifact digest와 test receipt를 연결하고 동일 artifact를 staging→production으로 승격. 여러 배포가 경합할 때 concurrency cancel은 이미 시작된 외부 부수효과의 rollback이 아니며, 목표 revision과 활성 revision을 확인한 단일 promotion 소유자가 필요. 상태 변경/DB migration과 바이너리 rollback은 따로 검증. 변경 범위 기반 검증은 유효하나 skipped required check가 merge를 막거나 잘못 통과시키는 경로를 실제 branch policy에서 확인.
로컬 probe에서 변조 artifact digest 거절, 파일 활성화/복귀를 실행. 실제 Actions runner/registry/원격 배포 검증 NOT_RUN.

## W7 정합성 교정
[Kubernetes image 문서](https://kubernetes.io/docs/concepts/containers/images/)의 digest와 mutable tag 구분. commit SHA를 태그 문자열로 사용하는 것만으로 artifact 불변성이 보장되지 않는다. 승인된 digest, provenance, platform, config 및 schema 호환성을 연결. 이전 이미지 승격 전 데이터 migration·외부 계약·rollback/roll-forward 정책을 확인하고 /health 200과 별도로 실제 사용자 업무 smoke를 실행. 실제 registry/cluster 배포 미수행.
