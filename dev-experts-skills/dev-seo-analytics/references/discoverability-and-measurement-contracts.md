# 검색 발견성과 측정 계약
[Google JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics): crawl, render, index를 구분하며 canonical의 일관성 확인. 색인 가능성은 실제 노출/순위를 보장하지 않는다. URL의 독립 가치, 상태 코드, canonical, 내부 탐색·sitemap, 모바일/렌더된 내용, 다국어 및 이동된 페이지 계약. 사용자에게 실제 제공되는 콘텐츠를 우선.
## 분석
event의 trigger와 사용자 의미, anonymous/user/session identity, timestamp·timezone, denominator, duplicate와 동의/차단·관측 누락. 페이지 조회/클릭/가입/실제 완료를 구분. attribution window/model과 직접 유입·교차 장치의 불확실성. 검색 및 유입 성과는 기간/계절성·콘텐츠·경쟁 환경이 달라질 수 있으며 변경의 인과로 자동 해석하지 않는다.
## 검증
자체 테스트 사이트의 응답 HTML/렌더/메타/탐색, redirect와 실제 사용자 과업, 이벤트의 발생/중복/누락 및 동의 철회. 공식 검색 console에서 실제 색인/유입 확인은 권한 있는 경우만. 합성 fixture는 검색 순위나 광고 성과 보장 아님.
