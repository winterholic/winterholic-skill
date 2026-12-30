# next-cache-components — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `26e5ae3c8884387bc5e4c9410edf332cf84a39c2`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 캐시는 지연 최적화보다 데이터 계약이다
설치 Next.js 버전, router, cacheComponents 설정, 지원 runtime/배포 환경을 확인. 변경 빈도와 일관성 요구에 따라 정적 shell, 공유 데이터, 요청별 동적 데이터로 분류. 공개 상품과 로그인 사용자 주문을 같은 공유 키에 넣지 않는다. 현재 문서에서 일반 use cache 내부 runtime API 접근 제약과 Cache Components의 Node.js runtime 조건을 확인했으나 설치 버전과 모든 변형(예: private/remote)은 별도.
### 갱신 목적의 차이
가격 갱신 뒤 편집자가 즉시 새 가격을 읽는 요구와 익명 조회자가 제한된 stale 데이터를 허용하는 요구는 다르다. updateTag는 현재 문서상 Server Action 문맥에서 즉시 갱신 요구에 사용하는 API이며 Route Handler의 일반 대체물로 쓰지 않는다. 태그 키, scope, 갱신 범위, 분산 환경의 전달, 동시성은 실제 배포 환경에서 검증. 모의 버전 1→2의 갱신을 검산하되 실제 Next 캐시의 실행 증거로 보지 않는다.
### 대조
동일 두 사용자·공개 조회에서 데이터 격리, 수정 직후 조회, 새로고침, stale 상태, 실패 및 production build의 동작을 검증. 원본 wrapper와 upstream 모두 그대로; runtime 연결 미실시.

## 근거와 한계
- https://nextjs.org/docs/app/api-reference/directives/use-cache — Runtime API restrictions, cache scope. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://nextjs.org/docs/app/api-reference/functions/updateTag — Server Actions and read-your-own-writes. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents — Cache Components runtime conditions. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).

## 2차 원전 재검토
2026-12-30 재확인: Next.js updateTag API 본문 237–253, App Router v16.5.3 표시. Server Action 전용이며 Route Handler에서는 revalidateTag를 검토한다. 문서상 updateTag는 현재 route 재렌더와 클라이언트 prefetched/back-forward route cache 정리를 유발하며 서버의 해당 태그 없는 캐시까지 모두 무효화하는 뜻은 아니다. 설치 버전에서 실제 갱신·부하·캐시 범위를 검증해야 한다. 실제 빌드 미실행.
