# shadcn — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `25cad97b3668ea846253e514bd6baf2cfe5c3797`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 기반 컴포넌트와 제품 디자인
2026-07 공식 changelog는 신규 프로젝트 기본 기반이 Base UI로 바뀌었다고 안내. 기존 프로젝트가 모두 자동 전환되는 것은 아니다. components.json, 설치 dependency, 기존 primitive와 custom 변경, Tailwind/Next 버전을 먼저 확인. 현재 프로젝트에 Radix 기반 컴포넌트가 있다면 기반 전환은 별도 마이그레이션으로 취급하고 덮어쓰지 않는다.
### 토큰·조립의 선택
시각적 목적(브랜드의 주색, 보조색, 상태색, 배경, 텍스트, 테두리, focus)을 먼저 정하고 main palette와 여러 semantic token mapping을 구별한다. 서로 다른 배경/foreground 쌍의 대비와 disabled/focus/error 상태를 검증. 컴포넌트의 기본 카드 레이아웃이 제품의 최종 정보 구조가 아니다. 운영 화면은 비교 표와 행 상태, 발견형 화면은 콘텐츠와 명확한 선택 행동을 사용할 수 있다.
### 레지스트리와 검증
설치 전 provenance, 라이선스, 추가 파일/의존성 및 기존 변경 diff 확인. 실제 렌더/키보드/반응형/테마/기능을 비교하고 필요하지 않은 UI 변경은 피한다. 모의 semantic token 예제는 실제 shadcn 컴포넌트 빌드나 접근성 인증이 아니다.

## 근거와 한계
- https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default — 2026-07 new-project default Base UI. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://ui.shadcn.com/docs/theming — Semantic surface and foreground tokens. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://ui.shadcn.com/docs/registry — Registry distribution model. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
