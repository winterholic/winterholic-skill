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
