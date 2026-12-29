# CI/CD: 작업 생략과 아티팩트 승격의 실제 의미
GitHub Actions workflow syntax S05(977–982행)는 기본 concurrency 그룹에서 실행 중 하나와 대기 하나를 두고 후속 요청이 대기를 교체할 수 있음을 설명한다. 반환 문서의 queue 옵션은 실제 계정/버전 지원을 확인한 뒤 사용. concurrency 설정은 모든 커밋의 작업을 반드시 실행하는 queue가 아니다.

## 배포 증거
PR의 빠른 검증, 통합/보안/실제 build, 환경별 E2E의 책임을 위험 기반으로 나눈다. 변경 경로 filter가 shared dependency·lockfile·generated artifact를 누락하지 않는지 확인. required check의 skip/pending 의미를 정책과 검증. 최신 변경만 필요한 CI와 순서 보존/반드시 실행이 필요한 migration·release를 구분. 취소된 실행이 부분 배포를 남겼는지 확인.
같은 commit을 다시 빌드하는 것보다 테스트한 immutable artifact를 승인된 환경으로 승격하는 후보를 검토. source SHA, artifact digest, build config, test scope, deployment identity, 사용자 검증을 연결. rollback은 이전 코드를 띄우는 것과 데이터/schema/외부 효과 복구를 구분. expand/contract로 old reader와 new writer 호환성, 이미 저장된 데이터의 의미 및 forward fix를 계획.
runner trust, credential 권한, 외부 기여 코드 격리·수명 및 배포 권한을 명확히 관리. tool major 고정 숫자보다 검증된 action identity와 지원 정책.

## 실물
infra_contracts.py의 byte hash·old reader field model만 실행. 실제 GitHub Actions run, artifact build, deploy, cancellation, DB migration/rollback은 NOT_RUN. repo checkout이나 실제 pipeline 설정 변경도 하지 않음.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
