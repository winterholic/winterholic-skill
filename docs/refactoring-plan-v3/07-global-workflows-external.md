# 07 — 글로벌·워크플로우·서브·외부: 효과 중심 개편
기존 [02 글로벌](../refactoring-plan-v2/02-global-skills.md), [07 workflow](../refactoring-plan-v2/07-workflows.md), [08 sub](../refactoring-plan-v2/08-sub-skills.md), [09 imported](../refactoring-plan-v2/09-imported-skills.md), [26 개별 workpack](../refactoring-plan-v2/26-global-workpacks.md)을 입력으로 삼는다. 절차형 스킬은 장문화가 아니라 실제 반복 작업 효율, 실패율, 복구, 사용자 제어권이 목적이다.

## 1. 글로벌 20
| 스킬 | 보존·개선 및 실제 판정 |
|---|---|
| agentic-architecture | 제품형 agent vs deterministic workflow의 결정·state/tool·실패/비용; 실제 과업·권한 경계·회복 |
| biz-experts, dev-experts, life-experts, stock-experts | 전문가/직행/복합 라우팅, 모호·부정·후보 격리·긴급도/as_of; 실제 모델 precision/recall·불필요 로드 |
| diagram-design | 시각 표현과 의미·대상별 다이어그램 문법·실제 렌더/독립 독해 |
| find-skills | 출처/권리·pin·실제 호환·신뢰할 수 있는 적용 판단 |
| handoff | 상태·불변식·증거·다음 작업; fresh context 실제 이어가기, 정보 손실 |
| html-report | 독자·정보 설계·evidence·실제 다양한 출력/프린트·미감 |
| mcp-builder | 도구 계약·권한/실패·입력/결과 의미·안전한 자체 통합 |
| new-writer | 장르·의미 보존·사용자 말투·AI 슬롭/번역체; 실제 원문 대비 독립 편집 |
| skill-creator | 타입·지식/절차 선택·description·번들·평가; 실제 생성/검증의 비용 |
| skills-estimate | 정적 점수/실제 효과 분리, 객관적 근거·오탐; blind 비교 |
| systematic-debugging | 재현·관찰·가설/반증·원인 수정; 실제 결함과 반복 실패 |
| test-driven-development | 무조건 코드 삭제 금지 유지·characterization/visual 대안·실제 regression |
| ui-refine-loop | 실제 반려/실패 로그·T0/TS/T1/T2·실행 영수증 유지; geometry와 미감 분리, BIZ 연결, 실제 screenshot/원인/개선 |
| verification-before-completion | 변경/실행/증거 분리, 최신 출력과 범위·실제 검증 누락 탐지 |
| web-browse | 최신성·접근/실제 readiness·관찰 범위·공식 정보; 허가된 실제 페이지 |
| web-design-guidelines | 접근성/의도/실제 시각 품질 분리, 실제 화면/상태 검증 |
| webapp-testing | 사용자 과업/환경·playwright·oracle·failure/recovery·실제 앱 |
20개 카탈로그 기준. 네 디스패처는 각각 독립 경로. 과거 발동 개선/실패 기록과 사용자의 고유 작업 철학 보존. 특정 최신 모델에서 과잉 강제가 확인되면 전후 비교로 축소한다.

## 2. 기존 workflow 5
lite-research: 원전 접근 범위·독립성·상충 결과, 빠른 질문에 과도한 조사 금지. 실제 조사 요청으로 사실 정확성/비용.
senior-review: risk-based deep review, diff/RC/audit의 책임 구분, false positives와 실제 severity, 독립 근거.
senior-detail-reviewer: finding 재현/오탐·불확실성, 단순 동의 금지. 정답표와 결함/정상 near-miss 비교.
senior-loop-developer: 수정·검증·작업 재개, blocker/중단, 명확한 책임·중복 방지, 실제 resume regression.
spar: 대안·반증·사용자 목표·가설·쟁점 구조, 의미 없는 에이전트 대화/비용 증가 금지.
각 실제 workflow.js 및 사용되는 실행경로·의존성·모델 옵션이 있는 경우 확인한다. 문서 개정으로 workflow 실행 성능이 증명된 것은 아니다. 동일 과업으로 기존과 개정의 결과/지연·토큰/중단·불필요 review를 비교한다.

## 3. 자작 sub 2
caveman: 의미/조건/예외/안전/사용자 톤을 보존하면서 압축. 글자 수 감소와 정보 손실을 분리. 전문 지식/법적·의료 안전 문구를 무지성 삭제하지 않는다. 실제 요약 비교.
code-walkthrough: 코드의 mental model·call graph·실행 증거·독자 수준; 실제 코드/trace, 설명의 사실 정확성 및 이해/전이. 단순 줄별 번역/추측 금지.

## 4. 원본 보존 23, 권리·호환성
v2 [wave19](../refactoring-plan-v2/47-sub-imported-wave19.md), [adapter 정본](../skill-adapters-v2/README.md), source-review.json의 실제 path/hash/license 상태 확인. 23 경로는 기존 sub 9 + imported 14로 추적하며 동명 원본/adapter는 path로 구분. 해당 파일과 원본은 접근 가능한 범위에서 출처·commit/tag·license/NOTICE·개별 자산 권리·변경 정합·설치 필터·실제 호환성을 확인한다. 애매한 provenance를 이름으로 추정 확정하지 않는다.
docx/pdf/pptx/xlsx의 proprietary 제한, frontend-design 권리 미확인 등은 해소 전 신규 복제/설치/개작/배포 금지. 기존 공개 이력의 삭제/재배포 또는 라이선스 변경은 별도 사용자 판단 및 적절한 검토, 기록 보존. 사용 권리 확실한 자료만 독립 작성 가이드와 실제 사용 환경 검증에 사용. Next/React/cache, shadcn, Gemini, Supabase, workflow 원본 등도 upstream pin·현재 지원 버전·정본 충돌·실행 검증을 개별 수행. 공개 repo 전체 라이선스가 외부 원본에 자동 적용되지 않는다. 보존 대상도 RETAINED_ACCEPTED는 provenance·권리·호환 조건을 충족한 경우에만; 미확정은 BLOCKED_RIGHTS 등으로 남긴다.

## 5. 하네스 1 제외
harness-engineering과 evidence/harness-engineering-20261227은 수정하지 않는다. 내부 지식 구조/탐색/시효성/근거 분류를 참고만. 기존 글로벌 규칙·설치/권한 보호·개인 하네스의 철학은 임의 변경 금지. 후보 격리 개선을 위해 설치기를 바꿔야 한다면 범위와 회귀를 명시하고 안전한 변경만 진행한다.

## 6. 보존 대상 개별 실행 지시
[13 보존 경로별 검토](13-preserved-path-review.md)에 기존 23개 경로를 ID 단위로 명시했다. 그룹 지침만 적용하고 개별 권리/호환 상태를 추정하지 않는다.
