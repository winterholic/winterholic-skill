# Docker: immutable artifact와 실행 계약
Docker Building best practices의 Pin base image versions(S01,236–252행)는 tag가 바뀔 수 있고 digest로 동일 base를 선택할 수 있음을 설명한다. digest pinning은 보안 업데이트를 자동으로 받지 않으므로 업데이트·검증 경로와 짝을 이루어야 한다.

## 설계의 세 계약
- 빌드 입력: source commit, lockfile, base digest, target architecture, builder/config. base pin만으로 전체 빌드 재현성을 증명하지 않는다. dependency repository, timestamps, toolchain, network 입력에 따라 다르다.
- 배포: 테스트한 image digest와 실행 중 artifact의 identity를 비교. multi-platform index digest와 platform image digest의 관계 기록. 환경 설정 및 DB schema는 별도 호환 계약. tag는 탐색/표시용으로 쓸 수 있다.
- 실행: PID 1과 signal/child reaping, 실제 graceful stop과 완료하지 못한 작업의 재처리. restart policy는 외부 저장/큐의 업무 정합을 복구하지 않는다. healthcheck가 실제 사용자 readiness와 같은지 확인. cgroup memory/CPU limit, worker 수, native memory, shared cache와 DB pool의 합계를 측정.
예: 새 image가 같은 tag에 배포됐는데 일부 host의 cache에 이전 artifact가 남는다면 tag 비교로 성공을 판정할 수 없다. volume과 DB schema를 되돌리는 문제는 image rollback과 별개다. 운영 volume을 삭제하지 않는다.

## 실물과 검증
공유 infra_contracts.py는 두 byte sequence가 다른 digest를 갖는다는 모델만 실행. 실제 Docker/Compose build, OCI digest/manifest, container stop·volume restore·limit 검증은 NOT_RUN(daemon 없음). 동일 artifact의 테스트/승격/실행, SIGTERM 처리 및 별도 테스트 볼륨 재오픈을 대상 환경에서 검증.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
