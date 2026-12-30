# Next.js: 데이터 권위와 렌더 경계
2026-12-31 · 전문 판단 · App Router, 설치된 버전과 설정 확인
공식 [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components), [v16 upgrade](https://nextjs.org/docs/app/guides/upgrading/version-16), [updateTag](https://nextjs.org/docs/app/api-reference/functions/updateTag), [revalidateTag](https://nextjs.org/docs/app/api-reference/functions/revalidateTag) 검색 발췌 확인.
## 실행 위치
'use client'는 import graph의 client 경계이며 최초 HTML을 서버에서 만들 수 있는 것과 모순되지 않는다. RSC payload를 통한 server children 조합 가능. 초기 데이터/비밀 접근은 서버 후보, 상호작용/브라우저 기능은 client, 실시간/낙관 갱신 등 클라이언트 fetch도 정당. 서버 함수 입력과 공개 반환을 검증하고 요청별 권한과 데이터 범위를 실제 서버에서 검사. server action이라는 이름만으로 신뢰하지 않는다.
## 캐시
요청 내 중복 제거, 서버 데이터/렌더 캐시, 브라우저 router/client 상태는 별개. Next 16 Cache Components는 opt-in 설정; use cache/cacheLife/cacheTag와 기존 fetch/route segment 모델을 혼동하지 않는다. 실제 버전의 기본값 확인. updateTag는 Server Action의 read-your-writes, revalidateTag(tag,'max')는 stale 허용 background refresh. revalidatePath는 경로 범위. 개인별 데이터는 캐시 key/권한 경계 검토, 공유 캐시의 개인 정보 섞임 금지.
## 렌더와 관측
정적 shell/streaming/요청 시점 렌더는 UX·freshness·비용으로 선택. Suspense는 실제 비동기 경계를 다룬다. hydration은 서버/최초 client 출력의 locale/time/random 및 DOM 구조 일치 확인. prod build+start, 로그인/로그아웃·mutation·navigation/back·캐시 갱신, 두 사용자 격리·bundle/TTFB/INP 관측. 실제 Next 빌드 및 배포 미실행.
