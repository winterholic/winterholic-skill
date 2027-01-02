# 기술 SEO와 분석은 발견 가능성과 실제 관측을 구별
2026-12-31 · 전문 판단
Google Search Central [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization), [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) 공개 검색 발췌: canonical은 검색엔진의 선택에 영향을 주는 신호이며 강제 보장이 아니다.
## 검색
발견→크롤링→렌더링→색인→노출→클릭은 서로 다른 단계. sitemap/내부 링크·HTTP 상태·canonical·중복·noindex 등 실제 응답과 렌더 결과 대조. robots는 접근 권한이나 색인 제외의 보장이 아님. 이전은 old→new URL 매핑·영구/일시 redirect 의미, canonical/sitemap/internal link 정합성, 실제 Search Console의 색인/클릭 변화. 순위/색인 보장 금지.
## 측정
사용자 행동·목표·event schema, ID/시각·중복·분모·동의. client 발생과 서버 확정 결과 구별(결제/가입 등). 이벤트 누락/이중 발생, cross-device·광고 차단·attribution 한계. 불필요한 개인 식별 수집 금지. 트래픽 변화와 인과 효과 구별.
## 검증
자체 합성 URL mapping의 일관성 및 event dedup/분모. 실제 사이트 색인·검색 성과·분석 공급자 통합 미실행.

## v3 판단 — 적용 조건과 실패 반례
[Google redirect documentation](https://developers.google.com/search/docs/crawling-indexing/301-redirects). 301/308은 지속적인 이동 신호, 임시 이동은 302/307 등을 검토. 관련 없는 폐기 URL을 홈으로 일괄 redirect하지 않는다. canonical은 신호이지 강제 색인 명령이 아니고 sitemap/내부 링크/status/rendered content를 일치시킨다. crawler 초기 HTML만으로 렌더링/실제 색인 여부를 확정하지 않는다. analytics는 event ID·timestamp·user/session 정의·consent·bot/internal traffic·중복을 명시하고 funnel 분모와 이벤트 수를 구분. 전환율 변화와 인과 추론은 별도. 실제 검색 순위/GA/Search Console 미검증.
