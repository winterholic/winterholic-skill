# next-best-practices — 전문 작업 판단 심화

2026-12-30. 기존 발동·범위·라이선스와 사용자 작업 보존 계약 유지. 로컬 companion이며 원본 SKILL.md를 변경하지 않음. 런타임 연결/출처 provenance 확인 대기.

### 버전/라우터/실행 환경
실제 lockfile과 설치 버전, App/Pages Router, runtime, 배포·캐시 설정을 확인한다. 최신 공식 문서의 설명이 설치된 버전에 맞는지 먼저 확인. 페이지의 정적 정보와 서버 데이터 조회, 브라우저 상태·이벤트가 필요한 작은 상호작용을 분리해 클라이언트 경계를 정한다. 단순히 파일 모두를 서버 또는 클라이언트로 만드는 것은 목적이 아니다.
### 기능 대조
가상 상품 목록: 서버에서 공개 상품 정보, 작은 클라이언트 필터에서 상태 관리. 사용자별 비공개 주문은 공개 캐시와 섞지 않고 권한·요청 시점·갱신을 확인한다. Pages Router의 API를 App Router 규칙으로 오탐하지 않는다. 적용 전후 공개 정보·개별 세션 격리·새로고침·오류·hydration을 비교. client JS 감소 수치에는 실제 빌드 결과와 측정 조건 필요.
### 검증
별도 버전 고정 샘플과 실제 build/run, 공개/개인 데이터 테스트, 배포 환경의 동작이 필요. 이번에는 해당 문서 발췌 및 설계 과제만 추가. 공식 원본 및 로컬 실행 연결 미변경.

## 근거 및 검증 범위
https://nextjs.org/docs/app/getting-started/server-and-client-components — EXCERPT: App Router의 서버 기본 구성과 상호작용 컴포넌트의 클라이언트 경계. 이번 회차 공개 검색 발췌만 확인. 전문 검토 아님.
[실습 안내](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/README.md), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/contracts.cjs). 실물 렌더·대상 앱/버전 실행 및 독립 A/B/C는 미검증.
