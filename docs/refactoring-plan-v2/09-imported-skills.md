# imported-sub-skills — 개별 리팩토링 설계 (14개)

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. [공통 품질 계약](01-quality-contract.md) 적용. 본문이 앞선 조사에서 확인된 주요 글로벌/워크플로우 스킬 외에는 트리·역할 기반의 계획 가설이다. 실행 시 원문과 실제 설치본·참조·스크립트·라이선스를 감사하고, 이미 충분한 지식은 보존한다. 원본 보존 우선: 직접 개작보다 pinned upstream·라이선스·adapter/overlay·갱신 절차. 외부 스킬을 동일한 양식으로 강제 변환하지 않는다. 원본 최신성 확인은 후속 작업.

## brainstorming — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/brainstorming/SKILL.md) · references 0개.
- 개편 가설: 아이디어 발산/수렴의 원본 철학과 창작·판단 전문가 경계; 질문 강요·템플릿 획일화 검토.
- 합격 과제: 실제 기획 문제에서 창의적 대안/선택 근거와 질문 비용.

## gemini-agents-api — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/gemini-agents-api/SKILL.md) · references 0개.
- 개편 가설: 공식 버전·인증·도구·상태/스트리밍·에러 계약 및 deprecation; provider 원본과 차이 표시.
- 합격 과제: 공식 예제의 격리 테스트/버전 매트릭스.

## gemini-api — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/gemini-api/SKILL.md) · references 9개.
- 개편 가설: 모델·SDK·멀티모달·구조 출력·비용/권한·버전별 공식 계약.
- 합격 과제: 가상 데이터로 요청/응답·실패·버전 호환.

## gemini-interactions-api — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/gemini-interactions-api/SKILL.md) · references 0개.
- 개편 가설: 세션·상태·연속 호출·취소·오류·비용/버전 계약.
- 합격 과제: 공식 샘플의 중단/재개·상태 정합.

## next-cache-components — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/next-cache-components/SKILL.md) · references 0개.
- 개편 가설: Next cache component의 지원 버전·상태/캐시 무효화·동적 경계, dev-nextjs와 중복 구분.
- 합격 과제: 실제 렌더 및 revalidation·빌드 테스트.

## next-cache-components/upstream — P2

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/next-cache-components/upstream/SKILL.md) · references 0개.
- 개편 가설: 원본 스냅샷은 그대로; 버전/라이선스/차이·adapter 책임 기록.
- 합격 과제: hash/출처/버전 검사 및 원본 무수정.

## nextjs — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/nextjs/SKILL.md) · references 20개.
- 개편 가설: Next 버전별 기능·공식 기준, next-best-practices/dev-nextjs와 역할 경계.
- 합격 과제: 버전별 렌더/캐시/배포 실제 검증.

## nextjs/upstream — P2

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/nextjs/upstream/SKILL.md) · references 20개.
- 개편 가설: 원본 스냅샷 그대로; 버전/라이선스/차이·adapter 책임 기록.
- 합격 과제: hash/출처/버전 검사 및 원본 무수정.

## pr-review — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/pr-review/SKILL.md) · references 0개.
- 개편 가설: 가벼운 리뷰와 senior-review의 위험별 경계·근거·오탐; upstream provenance.
- 합격 과제: 심은 결함과 정상 diff의 탐지/오탐·비용.

## self-review — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/self-review/SKILL.md) · references 0개.
- 개편 가설: 자기 검토의 한계와 독립 평가 필요 조건, 완료 증거 계약.
- 합격 과제: 가짜 green/실제 실패 비교 및 검증 누락.

## session-distill — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/session-distill/SKILL.md) · references 0개.
- 개편 가설: 손실 없는 결정/제약/증거·개인정보·handoff 중복 구분.
- 합격 과제: 다음 세션 재개 성공·정보 손실·크기.

## shadcn — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/shadcn/SKILL.md) · references 0개.
- 개편 가설: 컴포넌트 조립/토큰/테마·접근성·다양성, 디자인 시스템/프론트 전문가와 역할 분리; 원본 준수.
- 합격 과제: 여러 스타일의 실제 조립·키보드·반응형.

## supabase-postgres-best-practices — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/supabase-postgres-best-practices/SKILL.md) · references 34개.
- 개편 가설: 버전·인덱스·RLS·쿼리/동시성·공식 근거·dev-postgres 경계.
- 합격 과제: 격리 DB의 쿼리계획·권한·정합 테스트.

## turbopack — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/imported-sub-skills/turbopack/SKILL.md) · references 0개.
- 개편 가설: 지원 버전·빌드/개발 차이·호환/캐시·빌드 오류·Next 중복.
- 합격 과제: 동일 앱 dev/build·캐시/변경 반영 검증.

