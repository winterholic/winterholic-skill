# CI/CD: 검증된 동일 산출물을 승격한다
2026-12-31 · 전문 판단
GitHub 공식 [Deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments), [Concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency) 검색 발췌 확인. 환경 gate/secret 접근과 실행 동시성의 구분, pending run 취소 정책은 설치 환경 문서 확인.
## 빌드 계약
commit, lockfile, toolchain, target architecture, artifact digest, test receipt. build once/promote same artifact가 가능한 경우 환경별 재빌드보다 재현성에 유리. cache key에 입력 범위 명시; cache miss와 cold build도 검증. 로컬과 CI의 OS/의존/시간/권한 차이를 진단; 로컬 실패가 반드시 CI 실패를 뜻하지 않는다.
## 배포
환경별 승인/권한·대상 버전·동시 배포 경합. 오래된 run이 새 버전을 덮지 않도록 목표 revision과 실제 상태 확인. 테스트 성공, artifact 생성, 배포 요청, rollout 완료, 실제 사용자 과업 통과는 별도 게이트. DB migration은 구/신 버전 동시 운영과 rollback 가능 범위 고려. destructive 변경은 명시 승인 및 복구 계획.
## 검증
실패 artifact/캐시 미스/배포 취소·실패/rollback을 격리 환경에서 실행. wave11 artifact hash·원자적 local activation/rollback은 실제 CI runner·registry·운영 배포의 대체가 아니다.
