# seo-analytics — 전문 판단 심화 (2026-12-30)

핵심 질문: 기술적 색인 상태와 실제 성과를 어떻게 분리해서 평가할까?

기존 역할/trigger는 유지한다. 기존 도메인 reference와 함께 읽되 해당 의사결정에 필요할 때만 로드한다.

## URL 정체성과 퍼널 관측
Google 문서상 redirect와 canonical link는 강한 선호 신호, sitemap 포함은 약한 신호다. 검색 엔진이 선호 URL을 선택하도록 돕는 것이지 색인이나 노출의 확정 명령은 아니다.
- 실제 폐기한 URL이면 사용자가 새 URL로 갈 수 있는 redirect가 적합한 경우가 많고, 독립적인 목적의 두 페이지라면 억지 canonical 통합이 사용자/검색 발견성을 훼손할 수 있다. 유사 중복이지만 모두 사용자에게 필요한 경우 canonical 대상·내부 링크·sitemap의 일관성을 점검.
- 분석 grain: 유입 페이지 × 날짜 × 검색 유형, 제품 이벤트 grain은 user/session/event를 별도로 선언. 노출→클릭→방문→과업 완료를 같은 모집단이라고 가정하지 않는다. consent·광고차단·측정 지연·time zone·검색 도구 집계 제한을 기록.
- 예시: 검색 클릭 100→150, 관측된 가입 10→12. 가입 수는 늘었지만 단순 비율 10%→8%다. 데이터 출처와 집계 단위가 맞는 경우에만 계산하고 페이지 mix, 사용자 구성, 동의 변화에 의해 인과 결론이 달라질 수 있다.
- 검증: 자체 페이지의 HTML·render·HTTP·canonical·sitemap 교차 비교, URL migration 매핑, 이벤트 1회와 실제 성공 상태 대조. Search Console의 실제 선택 canonical과 기간별 성과는 권한 있는 운영 자료로 검토. 순위 보장 금지.

## 근거와 검증 범위
- 원전: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls (canonicalization methods and signal strength). 2026-12-30 열람한 관련 부분만 근거로 사용; 전체 원전·모든 버전·기존 역사 사례 재검증 아님.
- 위 예시와 의사결정은 자체 합성 및 설계 제안이며 외부 실측 결과가 아니다. target runtime, 실물 과업, 독립 A/B/C 평가는 미실행.
