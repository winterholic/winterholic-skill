# 렌더링·요청·캐시의 계약
## 경계를 선택하는 기준
서버 컴포넌트는 서버의 데이터/렌더 작업, 클라이언트 컴포넌트는 브라우저 상태/이벤트·API를 맡는 후보. Client Component도 최초 HTML 생성에 참여할 수 있다. use client는 import graph의 경계이지 SSR 비활성화 명령이 아니다. 조합 가능한 server-rendered children과 client context를 고려. 데이터 접근 권한과 UI 표시 여부를 분리하고 서버 측에서 업무 권한 확인. 직렬화 가능한 전달 계약, 사용자별/공용 데이터 및 최소 전달 필드. RSC payload·초기 HTML·hydration·후속 navigation의 비용을 구분한다.
## 캐시의 목적과 수명
| 대상 | 핵심 질문 |
|---|---|
| 동일 render 내 fetch memoization | 동일 호출/수명인가, 실제 route handler도 해당하는가 |
| 서버 data/output cache | key에 locale·tenant·permission 등 필요한 변수가 포함되나, 무효화는 어떻게 하는가 |
| client router/prefetch | 뒤로가기/변경 직후 데이터와 상태 보존은 어떠한가 |
| CDN/browser | HTTP cache 정책과 사용자별 응답의 구분은 어떠한가 |
[공식 caching](https://nextjs.org/docs/app/getting-started/caching), [v15 guide](https://nextjs.org/docs/15/app/guides/caching), [cacheComponents](https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents). Cache Components 활성 여부 및 실제 버전에 따라 모델이 달라진다. 요청별로 신선해야 하는 값을 공유 캐시에 넣지 않는다. 개발 HMR, build/prerender, production 및 serverless instance 간 캐시 수명 구분. mutation 후 데이터·route·client view의 갱신 계약을 실제 확인.
## 실제 비교
목록/상세/수정/뒤로가기와 두 독립 사용자, locale 변경, cold/warm, server restart, stale/실패 상태에서 데이터 정합·중복 요청·payload/JS/TTFB/LCP/interaction을 관찰. streaming은 첫 화면 일부를 빠르게 제공할 수 있으나 전체 완료·오류 UX도 확인. 기존 정적 렌더를 무조건 동적으로 바꾸지 않는다. [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components). source version과 실제 package/build mode를 기록. 이번 참조는 공식 설명 발췌에 근거하며 실제 Next 앱 실행/성능은 미검증.
