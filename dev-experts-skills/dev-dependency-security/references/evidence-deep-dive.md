# 의존성 관리: 설치된 버전과 실제 배포된 공급망

SLSA v1.2 specification overview(S04, 41–52행)는 공급망 보안 수준과 track, provenance 등의 attestation 형식을 구분한다. v1.0 levels 페이지는 retired로 명시되어 있다(S04b, 35–38행). v1.2 상세 levels 직접 접근 실패; 세부 level 요건을 확인했다고 주장하지 않는다.

## 판단 흐름
의존성 manifest, resolver 결과, 빌드에 실제 들어간 dependency, 배포 artifact inventory가 다를 수 있다. 앱의 lockfile은 reproducible resolution에 유리하지만 공개 라이브러리의 consumer resolution은 다른 제약을 가진다. lockfile 사용 여부만으로 공급망 안전 여부를 정하지 않는다.
예: advisory가 library X의 특정 범위를 지목하면, 승인된 자신의 artifact의 실제 version·플랫폼·설정·사용 환경을 확인하고 공식 수정 버전/완화 방안을 비교한다. 업데이트 PR이 merge되어도 이전 artifact가 실행 중이면 운영 적용은 완료되지 않았다. 변경 후 consumer contract·정상 기능·배포 identity를 확인한다.
SBOM은 구성 요소 inventory, provenance는 빌드 출처와 과정에 관한 증거, 서명은 서명자의 identity 및 검증 정책에 관한 증거다. 세 가지 중 하나만 있다고 무취약·정상 동작을 선언하지 않는다. 사용하지 않는 의존성, 유지보수·라이선스·권한과 운영 비용도 함께 평가한다.
## 검증
실제 의존성 검사 도구나 registry, attestation 검증, 취약 버전 대조, 배포는 NOT_RUN. 승인된 자체 프로젝트의 inventory와 공식 advisory, 업데이트 회귀 및 실제 배포 artifact를 비교한다. 악성 패키지·취약점 공격 재현은 범위 밖.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
