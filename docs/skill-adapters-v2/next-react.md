# Next.js / React: 겹치는 지식의 책임과 호환성
2026-12-31 · Next.js 및 React 공식 문서의 공개 검색 발췌 확인. 실제 버전은 프로젝트 lockfile, 설치된 모듈, router/config/runtime으로 확인하며 원본 스킬의 규칙을 최신 버전 보증으로 간주하지 않는다.

## next-best-practices / nextjs
dev-nextjs는 애플리케이션 설계·상태·데이터 경계의 주도 전문가. 세부 문법/버전 규칙이 필요한 경우 확인된 출처 하나를 선택해 읽고 동일 본문을 중복 로드하지 않는다. 현재 repo의 sub-skills/next-best-practices/SKILL.md와 imported-sub-skills/nextjs/upstream/SKILL.md는 같은 blob이다. 이는 SKILL 본문 동일성만 의미하고 디렉터리 전체/현재 upstream과의 동일성은 의미하지 않는다.
App/Pages Router, server/client 경계, async request API와 버전, metadata·runtime/배포 환경. 공식 지원 계약에 어긋나는 정규식 경고는 실제 코드의 router/버전을 확인 후 판단; 단순 pattern 매칭으로 마이그레이션하지 않는다. [Next 16 upgrade](https://nextjs.org/docs/app/guides/upgrading/version-16).

## next-cache-components
캐시 대상의 범위(공용 vs 사용자별), freshness, 키/인자 및 invalidation, 권한과 데이터 일관성. Next 16의 Cache Components 활성 및 runtime 요구를 설치 버전에서 확인. 일반 use cache의 request-bound API 제한과 공식 private/remote 기능의 지원 여부를 구별. 예: 공용 상품 설명은 캐시 후보, 주문 권한/사용자별 최신 정보는 별도의 안전한 상태 경계가 필요하다. 인증/인가 검증을 캐시 최적화 때문에 생략하지 않는다.
정상/두 사용자 간 상태 격리/업데이트 이후 freshness/빌드 및 재시작을 격리 앱에서 확인. sub-skill과 wrapper/upstream은 다른 책임(실행 보조 vs 보존 스냅샷); upstream 파일을 수정하거나 별도 설치하지 않는다.
[cacheComponents](https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents), [use cache](https://nextjs.org/docs/app/api-reference/directives/use-cache).

## turbopack
Next 16부터 기본 번들러로 안내되지만 기존 Next 14/15 및 custom webpack/loader와는 버전·지원 범위가 다르다. dev HMR, production build, 실제 artifact runtime 및 native module/loader/linked package는 서로 다른 검증 표면. 기존 webpack config를 무작정 지우지 않는다. webpack 유지와 migration을 비용·기능·배포 방식에 따라 비교.
[Migration](https://nextjs.org/docs/app/guides/migrating/turbopack), [Configuration](https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopack).

## vercel-react-best-practices
dev-react/dev-performance가 실제 병목을 진단하고, 외부 70규칙은 선택적 후보로 사용. React memo는 최적화이며 렌더 방지의 절대 보장 아님. context/state·props, 동기화 부작용 및 데이터 fetching waterfall, 코드 분할이 실제 과업과 어떻게 관련되는지 관측. 독립 요청의 병렬화는 유용하지만 선행 결과가 필요한 요청은 순서 보존. memo/custom comparator/코드 분할은 추가 비용·정확성 검토.
같은 입력·버전·환경에서 렌더/interaction latency, bundle 및 요청을 비교하고 결과/상태 동등성 검사. [React memo](https://react.dev/reference/react/memo). 실제 Next/React build 및 profile은 미실행.
