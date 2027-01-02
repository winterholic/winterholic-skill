# CSS 레이아웃은 제약의 계산이다
2026-12-31 · 전문 판단
Tailwind 공식 [class detection](https://tailwindcss.com/docs/detecting-classes-in-source-files) 검색 발췌 확인. 소스는 토큰 탐지 대상이며 실행 결과로 조립한 클래스는 자동 생성이 보장되지 않는다.
## 레이아웃
block/inline/flex/grid는 서로 다른 formatting context. flex/grid item의 자동 최소 크기 때문에 긴 단어/큰 자식이 영역을 밀 수 있음. min-width:0 또는 grid minmax(0,1fr), wrap/overflow는 실제 콘텐츠 계약에 따라 선택. 단순 overflow:hidden으로 오류를 숨기지 않는다. 고정 px 높이, 100vh, absolute position은 내용/키보드/safe area/zoom에서 재평가. scroll container와 sticky ancestor, nested scroll 및 focus 접근 확인.
## cascade와 반응
상속·specificity·layer·source order·important의 우선순위. container query는 component의 실제 폭, media query는 viewport/사용자 환경. 모바일퍼스트 unprefixed는 기본값이지 모바일 전용 아님. CSS logical properties/RTL·긴 번역·text scaling·prefers-reduced-motion. 토큰은 의미/사용 맥락; 값 예외는 근거와 재사용성.
## Tailwind
완전한 클래스 문자열 매핑, v4의 CSS source 설정/inline 등록은 설치 버전 확인. 임의 사용자 값은 제한된 style/CSS variable로 검증; 클래스 폭발 방지. 실제 production output에서 클래스 존재 여부 검사.
## 검증
390/768/1440 및 긴 문자열/200% 확대/키보드·스크롤·focus. 실제 layout/overflow 측정, screenshot만으로 접근성 완전 증명 금지. wave10의 순수 CSS 브라우저 fixture는 Tailwind build 자체가 아님.

## v3 판단 — 가용 폭, intrinsic minimum, 컴포넌트 경계
[Tailwind source detection](https://tailwindcss.com/docs/detecting-classes-in-source-files). 동적 값은 유한한 variant이면 완성된 클래스명 매핑, 사용자 데이터 기반 연속 값이면 검증된 CSS custom property와 정적 utility 조합을 선택한다. monorepo의 외부 UI 패키지나 ignore된 경로는 source 등록과 실제 production CSS를 확인한다.
flex row 안에서 너비 제한이 있는 본문과 고정 sidebar를 조립할 때 자식의 기본 자동 최소 너비가 긴 단어/표의 min-content를 보존해 부모를 넘길 수 있다. 자식 min-width:0(min-w-0)으로 shrink를 허용하고 실제 줄바꿈/ellipsis/국소 scroll 중 콘텐츠에 맞는 정책을 적용. grid의 1fr도 자동 최소 크기로 넘칠 수 있어 minmax(0,1fr) 등 의도된 track을 선택한다. overflow-hidden으로 전역 증상을 덮으면 focus ring, menu, 필요한 내용까지 잘릴 수 있다.
페이지 viewport breakpoint와 좁은 sidebar/카드 내부 가용 폭은 다르다. reusable UI는 container query 또는 intrinsic layout을 검토하고 실제 모바일 폭, 확대, 긴 문자열, 키보드 탐색에서 사용성을 확인한다. 픽셀 동일성보다 내용 보존과 상호작용이 우선. 공용 browser probe는 실제 CSS flex/grid 폭 반례이며 Tailwind 빌드나 앱의 시각적 수락은 별도.
