# Next.js module graph, 요청별 데이터와 rendering 계약

공식 Server and Client Components(S11, 253–254행)는 Client Component가 직접 import한 module graph와 server-rendered children/props로 전달된 Server Component를 구분한다. 따라서 'use client는 항상 가장 작은 leaf에서만 허용'이라는 고정 규칙 대신 interactivity의 책임과 실제 bundle cost를 확인한다. page/layout 자체가 client boundary일 이유가 있을 수 있으나 server-only dependency를 그 graph에 넣지 않는다.

## 판단
서버에서 렌더되는 내용, browser에서 hydrate할 코드, RSC payload, 사용자의 데이터/권한, 요청 시점 값을 구분. Client Component도 초기 HTML 렌더에 참여할 수 있다. server children을 client wrapper에 전달하는 조합은 import 경계와 다르다. cache key의 tenant/user/locale/permission 등 실제 결과 결정 변수와 invalidation, 요청별 접근 검사, private data의 전달을 분리한다. shared cache를 단순 성능 장치로만 판단하지 않는다. Cache Components 활성 여부·버전·deployment 방식에 따라 fetch/route/cache semantics가 달라지므로 설치 버전 문서와 build output을 확인.
mutation 이후 새 화면, back navigation, 독립 session, stale data, server restart의 실제 정합성을 비교. SSR/streaming/prefetch는 특정 시점의 개선일 수 있으므로 TTFB, payload, hydration, interaction, 오류 UI를 함께 관찰.

## 검증
runtime_contracts.cjs의 두 tenant를 구분한 cache key는 추상적 계약 예제이고 실제 Next cache/Server Action을 검증하지 않는다. 실제 build/start/browser navigation과 환경별 cache 상태 테스트는 NOT_RUN. 기존 Next16의 세부 upgrade/caching 문장을 모든 버전으로 일반화하지 않는다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
