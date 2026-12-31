# 01 — v2 실체 감사 및 v3 기준선
2026-12-31 · 감사 기준 77c12885f3c33ab067bff09384a2d5cf867c75f6. 이 문서는 확인 사실과 가설을 구별한다.

## 1. 전체 변경량
Git compare를 6 구간으로 나눠 집계했다. [기준 커밋](https://github.com/winterholic/winterholic-skill/commit/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9)과 [감사 HEAD](https://github.com/winterholic/winterholic-skill/commit/77c12885f3c33ab067bff09384a2d5cf867c75f6) 사이의 변경이며, 줄 수는 품질 척도가 아니라 실제 개편 방식의 증거다.
| 기존 그룹 | 경로 | reference 추가 줄 합계 | reference 추가 줄 중앙값 | 비고 |
|---|---:|---:|---:|---|
| BIZ | 52 | 727 | 13 | 신규 후보 제외; UI 33, design-system 30, service-planner 28 |
| DEV | 92 | 855 | 9 | reference 경로 93; 기존 SKILL 추가 줄은 모두 10 이하 |
| LIFE | 38 | 315 | 8 | 기존 SKILL 추가 줄은 모두 10 이하 |
| STOCK | 22 | 102 | 5 | 모든 신규 reference 5줄 이하 |
| 글로벌 | 20 | 68 | 3 | TDD는 실질적 삭제/교정 포함 |
| workflow | 5 | 25 | 5 | 실행 코드 전면 개편 아님 |
| 자작 sub | 2 | 24 | 13 | caveman, code-walkthrough |
| 원본 보존 | 23 | 해당 없음 | 해당 없음 | provenance/adapter 검토 |
v2 신규 후보 12개는 대체로 SKILL + reference 2 + 합성 pilot brief. 기존 231개 직접 개정 + 23개 보존 검토 = 254개 초도 처리. 기존 하네스 제외 1. v2 큐의 NOT_AUDITED 254/EXCLUDED 1/PLANNED 12와 신규 inventory의 IMPLEMENTED_UNVALIDATED 12가 공존한다. 이는 전수 감사 수락과 초도 수정이 별개라는 증거다. 기존 inventory 기준 BIZ 124, DEV 155, LIFE 112, STOCK 87 reference가 이미 존재했다. 기존 전체 스킬이 얕다고 단정하거나 새 파일만 보고 전체 지식을 평가하지 않는다.

비교 구간: 67e2bf36→363741fe (BIZ/신규), 363741fe→178d3ae1 (DEV 1), 178d3ae1→58db4a66 (DEV 2), 58db4a66→2bd6ff10 (LIFE), 2bd6ff10→5a50b1a9 (STOCK), 5a50b1a9→77c12885 (글로벌/sub). 합계는 각 그룹의 reference 경로 변경을 기준으로 계산. 비교 범위 내 파일 목록 및 변경량은 확인했으나 모든 원문 정독을 주장하지 않는다.

## 2. 확인한 성과
- BIZ UI: [시각 문법](../../biz-experts-skills/biz-ui-designer/references/visual-grammar-v2.md)에서 업무/금융, 에디토리얼, 상점, 창작 도구의 표현 언어 및 카드·구분선·광학 정렬의 조건을 다룸. 디자인시스템 [조립 문법](../../biz-experts-skills/biz-design-system/references/composition-grammar-v2.md)은 역할 토큰과 다대다 팔레트, semantic component/slot/recipe를 분리. 서비스 기획 [경험-정책](../../biz-experts-skills/biz-service-planner/references/experience-policy-model-v2.md)은 핵심 경험과 정책·비동기 상태를 함께 다룸.
- 창작: [3D 장면](../../biz-experts-skills/biz-3d-designer/references/scene-art-direction-v2.md)은 카메라·명도군·조명·재질·공간 경험을 연결. 제작자 설명 발췌와 직접 관찰은 다르며 원본 모델/영상 직접 분석은 미수행.
- 제품/마케팅: [발견](../../biz-experts-skills/biz-product-discovery/references/evidence-to-opportunity-v2.md)의 관찰-해석-반증, [광고 경제성](../../biz-experts-skills/biz-performance-marketing/references/marginal-budget-v2.md)의 증분 ROAS·공헌이익 예시가 유용. 고급 원전/실제 시장 사례 연구는 제한.
- DEV: [Python](../../dev-experts-skills/dev-python/references/runtime-contracts-v2.md)의 thread 취소 경계, [FastAPI](../../dev-experts-skills/dev-fastapi/references/request-lifetime-and-commit-v2.md)의 commit/응답, [Spring](../../dev-experts-skills/dev-spring/references/proxy-resource-contract-v2.md)의 프록시/전파, [DDD](../../dev-experts-skills/dev-ddd/references/invariants-and-context-v2.md)의 적용 조건, [React](../../dev-experts-skills/dev-react/references/identity-and-rendering-v2.md) identity, [Next](../../dev-experts-skills/dev-nextjs/references/render-cache-contract-v2.md) cache 경계, [Postgres](../../dev-experts-skills/dev-postgres/references/isolation-and-operational-cost-v2.md) MVCC/운영 비용. 실제 판단을 개선할 만하지만 대부분 짧은 주제 묶음.
- STOCK: 증분 ROIC, 역DCF, 빈티지, 비용, z-score/금액 단위, 반감기, 학파 규칙의 조건부 해석. LIFE: 긴급 분기, 진료과/진단 구분, 법적 효력, 세무 계산, 학습 전이. 안전성은 유지·개선할 것.
- TDD는 371→277줄(감사 조회 기준)로 줄면서 테스트 이전 작성 코드의 무조건 삭제 규칙을 교정. 길이 감소가 품질 개선인 반례. UI Refine Loop는 과거 실패와 오너 반려를 직접 반영한 운영 지식의 좋은 예.
- 하네스 [INDEX](../../skills/harness-engineering/INDEX.md)는 증상/결정 시점, 이론·구성요소·사례·안티패턴·모델/런타임·근거·유지보수 분류의 내부 기준점. 동일 폴더 구조를 모든 스킬에 강제하지 않는다.

## 3. 잔존 결함 및 재현 작업
F-001 CONFIRMED_IN_BASELINE: [Deep Value 본문](../../stock-experts-skills/stock-deepvalue/SKILL.md)의 가상 NCAV 1,200억/시총 800억에서 안전마진 약 0%라고 적음. 본문 공식 MOS=(내재가치-가격)/내재가치에서 NCAV를 내재가치 proxy로 사용하면 1/3. 2/3 NCAV 선별 cutoff에서 할인 여유가 0이라는 별도 표현은 가능하나 MOS와 다르다. 실제 회수가능액이 없으면 실제 경제적 MOS는 미확정. 본문·reference·calculator·예시·판정 경계의 동일 의미로 정리, cutoff 동일값/양수/음수/미확정 회수액 테스트. 과거 수치 임의 변경 금지.
F-002 REVIEW_REQUIRED: UI 기존 [evidence](../../biz-experts-skills/biz-ui-designer/references/evidence.md)의 주요 액션 하나, 제한된 굵기 등의 일반론과 v2의 균등 위계/상황별 문법의 적용 관계가 명시적으로 통합됐는지 감사. 단순히 모순이라고 단정하지 않고 범위/우선순위/구체 반례를 정본화.
F-003 CONFIRMED_SCOPE_GAP: 기존 번들·scripts·원전 전체의 전수 감사 미완료. 새 reference를 기존 것 옆에 붙여둔 경우 진입 경로, 오래된 수치·예시·불일치·중복까지 통합.
F-004 CONFIRMED_EVIDENCE_GAP: 19개 웨이브에서 합성 검사 또는 일부 실제 런타임 fixture 실행. A/B/C·holdout·실제 설치/발동의 수락 근거 없음. SQLite를 PostgreSQL MVCC, 순수 DOM을 React 앱, 수식 검증을 투자 성과, 시간표를 영상 미감 검증으로 간주하지 않는다.
F-005 CONFIRMED_CANDIDATE_GAP: 신규 12의 문서상 비활성 상태와 설치기/라우터 실동작 격리의 확인은 다르다. 권한 없는 실제 환경 작업은 금지. 신규 후보는 격리 수락 전 미등록 유지.
F-006 CONFIRMED_PROVENANCE_GAP: 23개 원본 보존; [adapter 기록](../skill-adapters-v2/README.md)에서 원본 pin·권리 미확정, 문서 계열 proprietary 제한 및 frontend-design 권리 불명확. 신규 복제/개작/배포/설치 금지 상태 유지; 공개 이력의 법적 정리 판단은 별도 승인.
F-007 REVIEW_REQUIRED: 기존 UI Refine Loop, Senior Review 등 스킬의 구체적 실패 경험은 보존하고 최근 모델/도구에서 재검증; 단순 절차를 더 강하게 만드는 방향은 금지.

## 4. 증거와 한계
[19개 웨이브 인덱스](../refactoring-plan-v2/README.md) 및 wave1 디자인 fixture, wave8~13 로컬 런타임 검사, wave14~17 합성 산술, wave18~19 Chromium/상태 검사 기록을 참고했다. 기록은 직접 재실행한 결과가 아니다. 감사 당시 GitHub 연결로 실제 파일 일부 및 전체 diff를 조회했고 모든 기존 reference/script 전문과 외부 원전, 실제 모델 성능, 로컬 설치본은 확인하지 못했다. 다른 스킬의 전문성 부족은 개별 검증해야 할 가설이다. v3에서는 이 한계를 해결하고, 불가하면 명시적으로 BLOCKED를 남긴다.
