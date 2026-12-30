# 라우팅은 직무 키워드가 아니라 결정 책임을 고르는 일
2026-12-31 · 내부 설계
## active 여부
README의 기존 활성 전문가 카탈로그 51종만 일반 BIZ 후보. 후반 검증 대기 후보 및 inventory의 IMPLEMENTED_UNVALIDATED는 일반 자동 호출/설치 대상이 아니다. 명시적 후보 평가에만 사용. 일반 요청은 기존 활성 전문가 조합 또는 한계가 명시된 fallback. 설치 도구 자체 필터는 별도 검증.
| 사용자 목적 | 주도 | 필요한 경우 |
|---|---|---|
| 결제 문구 상태/오해 | biz-ux-writer | service-planner (정책 불명) |
| 가격 자체 | biz-pricing-monetization | finance-fpa |
| 현금 부족 | biz-finance-fpa | ceo-founder |
| 기술 조직 투자 | biz-cto | dev 전문가 |
| 실제 렌더 화면 문제 | ui-refine-loop | UI/UX/design system |
| 게임/교육 신규 후보 미채택 | 기존 product/service/UX 또는 fallback | 명시적 후보 평가만 |
## 조율
동일 route capsule로 목표·관측·가설·범위·불변식·결정 전달. 명확한 직접 요청은 불필요한 라우터/전문가 소집 금지. 보강은 위험한 가정/의존성이 드러난 경우만. 사실/권한/법·윤리 제약은 일반 권고와 분리. 기만·차별·허위 표시 등 부적절한 실행은 사용자 반복 요청을 이유로 허용하지 않는다.
## 검증
기존 routing-cases.json 유지 및 추가 사례. expected primary와 카탈로그 정합은 실제 모델의 intent 분류·발동·비용을 증명하지 않는다. 명확/복합/경계/후보 미채택/안전 사례를 blind A/B/C·holdout에서 검사.
