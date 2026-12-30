# turbopack — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `0cad1fdf74f9969f08eaf1202377eb67337acb89`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 빌드 호환이 속도 비교에 선행
설치 Next 버전, 실제 webpack 사용자 설정 및 loader/plugin, root/monorepo, CSS 순서, 정적 asset, 서버·브라우저 runtime, production artifact의 실행 조건을 확인한다. 기존 webpack plugin API가 그대로 지원된다고 가정하지 않는다. 공식 문서에서 일부 loader 지원과 webpack plugin 제약을 구분한다. 대체 adapter가 없으면 무리하게 전환하는 대신 기존 번들러 유지도 후보.
### 비교 방법
같은 commit·lockfile·기기·Node·테스트 데이터, 동일 빌드 설정으로 dev 시작, warm/cold, HMR, production build, 실제 standalone 실행을 분리. 가상 A cold 20/22/24s, B warm 5/6/7s로 우위를 주장하면 비교 불가. 두 cold 표본을 비교하고 실패 실행도 분모에 남긴다. 실제 기능, CSS, asset, route, 런타임 의존과 산출물 크기 보존.
### 검증
단순 앱과 커스텀 loader/plugin 앱을 각각 빌드하고 실제 artifact를 원본 checkout과 분리된 테스트 환경에서 확인할 계획. 이 회차는 벤치마크 계산과 비교 조건만 점검하며 Next 설치/빌드/마이그레이션을 수행하지 않았다.

## 근거와 한계
- https://nextjs.org/docs/app/api-reference/turbopack — Supported features and webpack plugin limitations. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://nextjs.org/docs/app/guides/migrating/turbopack — Migration compatibility and isolated production artifact checks. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
