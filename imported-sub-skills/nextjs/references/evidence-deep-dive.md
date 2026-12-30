# nextjs — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `07fae3076ccbd64f443f80ff8c85887abc7523b6`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 렌더 경계와 데이터 경계
현재 설치 버전/라우터, 서버와 클라이언트 진입점, 데이터 소유권과 권한, 응답의 공개 범위를 먼저 고정. App Router의 Server Component에서 읽은 비공개 서버 설정을 Client Component props에 넘기면 클라이언트 전달 데이터가 되므로 서버 파일에 있다는 이유만으로 안전하다고 하지 않는다. 직렬화 가능성과 공개 가능성은 서로 다른 계약. 가상 서버 반환 {name, internalNote} 중 공개 UI에는 name만 제공하는 명시적 projection을 비교한다.
### 역할과 변경
일반 Next 앱 설계·라우팅·RSC는 nextjs 계열 중 실제 설치되어 있는 하나를 주로 로드하고 cache 전문은 캐시 문제에만 선택한다. dev-nextjs, next-best-practices와 중복 정보를 독립 근거로 합치지 않는다. 최신 가이드의 Next16 Node/번들러 조건을 기존 Next15 앱에 강제하지 않는다. mixed Pages/App 환경의 기존 API를 실제 라우터에 맞춰 판단.
### 검증
버전 고정 빌드, 초기 렌더/탐색/오류 및 공개 응답 데이터, 사용자별 권한, 번들 크기와 hydration을 확인. 모의 projection은 RSC 직렬화 시험이 아니다. 실제 Next 빌드·배포 및 설치 경로 검증 없음.

## 근거와 한계
- https://nextjs.org/docs/app/getting-started/server-and-client-components — RSC payload, Client props serialization and composition. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://nextjs.org/docs/app/guides/upgrading/version-16 — version 16 upgrade constraints and build configuration. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
