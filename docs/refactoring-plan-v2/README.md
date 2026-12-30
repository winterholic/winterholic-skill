# Winterholic Skill 2.0 — 전체 스킬 리팩토링 계획

작성일: 2026-12-29 (KST) · 기준 커밋: [67e2bf36](https://github.com/winterholic/winterholic-skill/commit/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9) · 상태: PLAN_DRAFT (코드/스킬 미수정, 리서치·실측 미실행).

## 1. 왜 개편하는가

사용자의 문제 제기는 스킬이 발동하지 않거나 절차를 안 지키는 것만이 아니다. 디자인 전문가와 기획 전문가의 산출물 자체가 기대 수준에 못 미쳤고, 많은 스킬은 실사용으로 검증되지 않았다. 지금의 전문가 스킬은 기본 원칙, 안티패턴, 워크플로우, 출력 템플릿을 상당히 잘 정리하지만 일부 영역에서는 모델 기본 지식에 대한 추가 가치와 전문적 품질 판단의 해상도가 부족하다는 가설이 있다. 기존 스킬을 전부 나쁘다고 단정하거나 성능 차이를 수치화할 근거는 없다.

핵심 철학: 모델이 똑똑해질수록 모든 지침을 줄여야 한다는 주장을 일반화하지 않는다. 사고 순서를 불필요하게 고정하는 지침은 줄일 수 있지만, 인간도 말로 정확히 설명하기 힘든 품질·의도·취향·분야별 판단을 전달하는 상세 지침과 완성물 레퍼런스는 더 중요할 수 있다. 사용자 목표를 이해하는 데 도움이 되는 케이스를 풍부하게 설명하고, 실제 우수한 완성물과 가까운 반례를 함께 제공해 전문적 판단을 가능하게 한다. 외형을 복제하는 데 그치지 않고 원리를 다른 맥락으로 옮길 수 있게 한다.

## 2. 범위와 현행 근거

기준 Git tree에는 SKILL.md 255개가 존재한다. 아래의 수는 경로별 실물 개수이며 스킬 이름의 유일성이나 실행 가능한 설치 개수를 의미하지 않는다.

| 스킬군 | 수 | 문서 |
|---|---:|---|
| 글로벌 | 21 (하네스 1 제외) | [02-global-skills](02-global-skills.md) |
| BIZ | 52 | [03-biz-experts](03-biz-experts.md) |
| DEV | 92 | [04-dev-experts](04-dev-experts.md) |
| STOCK | 22 | [05-stock-experts](05-stock-experts.md) |
| LIFE | 38 | [06-life-experts](06-life-experts.md) |
| 워크플로우 | 5 | [07-workflows](07-workflows.md) |
| 서브 스킬 | 11 | [08-sub-skills](08-sub-skills.md) |
| 외부 원본/adapter | 14 | [09-imported-skills](09-imported-skills.md) |
| 합계 | 255 (254개 개편 검토, 1개 제외) | [inventory.tsv](inventory.tsv) |

제외: skills/harness-engineering/** 및 기존 evidence/harness-engineering-20261227/**는 수정하지 않는다. 최근 지식 체계·유지보수·검증 방식을 참고할 수는 있다. 외부 스냅샷은 원본 보존이 목표이며 직접 개작이 아닌 갱신/adapter/라이선스 검토도 개편 과제로 간주한다. 로컬 전용 과학 스킬 166개, 개인 전략 오버레이 등 공개 트리에 없는 파일은 이번 개수에 넣지 않는다. agents-archive 등 SKILL.md가 아닌 자산은 의존성으로만 검토한다. 공개 저장소에 개인 정보·비밀·비공개 실사용 결과를 추가하지 않는다.

확인한 대표 현행 근거:
- [biz-ui-designer](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ui-designer/SKILL.md): 위계, 색 대비, 여백, 테두리 등 기본 안티패턴과 판정표·레퍼런스 게이트가 존재. 맥락별 미학·상충 철학·고급 시각 판단·실제 완성물 비교의 깊이를 감사한다. “테두리 제거”를 자동 성공으로 판정하지 않는다.
- [biz-service-planner](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-service-planner/SKILL.md): IA·정책·권한·상태·데이터·예외 중심의 상세 실무 명세를 보존하되 사용자 경험, 동기, 재미, 핵심 루프와 창의적 대안 탐색을 확장.
- [biz-prd-writing](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-prd-writing/SKILL.md): 문제·지표·범위·수용기준·미결정 관리가 이미 존재. 문서 작성의 질과 기획의 질을 별개로 평가.
- [dev-experts README](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/README.md)와 [biz-experts README](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/README.md): 공통 계약, 풀스펙/코어스펙, 시효성 관리 존재. 이를 버리지 말되 고정 항목 수/정적 점수만으로 고급 전문성 달성 판정 금지.
- [stock-experts README](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/README.md): as_of/출처 계약·사후 채점이 이미 존재. README 자체가 reference 87개 중 URL+검증일을 갖춘 문서가 0개라고 기록; 현재 실측은 재확인해야 한다.
- [life-science 원본/라이선스](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/life-experts-skills/life-science/references/upstream-and-licenses.md): 원본 166개를 공개 저장소에 싣지 않는 정책을 보존.
- [harness 개편 평가 기록](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/evidence/harness-engineering-20261227/STATUS.md): 설치본/저장소 이원화와 소표본 평가 한계가 이미 기록됨. 전체 개편에 동일한 검증 착시가 생기지 않도록 한다.

## 3. 진행 문서

- [01-quality-contract.md](01-quality-contract.md): 설계 철학, 지식·실물 레퍼런스, 연구·검증·DoD.
- [10-execution-roadmap.md](10-execution-roadmap.md): 웨이브·병렬 작업·검토·완료 판정.
- [11-biz-pilot-spec.md](11-biz-pilot-spec.md): 디자인/기획 첫 파일럿의 구체적 산출물·평가 시나리오.
- [inventory.tsv](inventory.tsv): 기준 트리의 모든 SKILL.md 경로와 크기/번들 수; 초기 상태 NOT_AUDITED 또는 EXCLUDED. 계획 존재와 본문 전수 감사 완료를 구별한다.

- [12-new-skills-plan.md](12-new-skills-plan.md): 사용자 선정 신규 12개 추가 계획 및 책임/검증 계약.
- [13-new-biz-skills.md](13-new-biz-skills.md), [14-new-dev-skills.md](14-new-dev-skills.md), [15-new-workflow-skill.md](15-new-workflow-skill.md): 신규 개별 설계, 원전·실물 조사 및 검증 과제.
- [new-skills-inventory.tsv](new-skills-inventory.tsv): 신규 후보 12개 별도 추적. 기존 기준선 255개(254개 검토+하네스 제외 1개)는 유지; 신규가 모두 채택되면 267개 경로 예상(통합/삭제 없다는 가정). 신규 스킬 구현·등록·실측 미실행.

## 4. 실행 명세 v2.1 (추가)

- [16~20 실행 표준 및 22 작업 패킷 인덱스](22-knowledge-workpacks.md): 심층 연구·실물 레퍼런스·지식 깊이·실제 평가·실행/감독 기준.
- [21-skill-work-queue.tsv](21-skill-work-queue.tsv): 기존 255(제외 1) + 신규 12의 경로/ID·웨이브·개별 계획/작업 패킷 연결. 기존/신규 분모를 분리한다.
- [23 BIZ](23-biz-workpacks.md), [24 DEV](24-dev-workpacks.md), [25 STOCK/LIFE](25-stock-life-workpacks.md), [26 글로벌/외부](26-global-workpacks.md), [27 신규](27-new-skills-workpacks.md): 스킬별 세부 연구 축·실물/실행·판정 초점.
- [28-vertical-pilot-acceptance.md](28-vertical-pilot-acceptance.md): 디자인·기획·창작·교육·AI/SDK·제품 출시의 수직 파일럿과 실제 결과 판정 앵커.

계획의 실행 해상도를 높인 것이며 원전 전문의 전수 연구/기존 스킬 감사/실측은 아직 미완료다.

## 5. 현재 한계

전체 트리와 카탈로그 대조, 대표 스킬 원문 확인, 255개 경로별 개선 방향 작성까지 수행했다. 255개의 SKILL.md 및 references/scripts를 전수 정독하거나 원전 후보를 검증한 연구 보고서는 아니다. 각 문서에서 제안한 부족한 영역은 확인된 결함과 구분되는 개편 가설이다. 각 항목별 원문·실사용·참조의 심층 감사를 실행 웨이브 첫 과제로 수행한다. 성능 향상은 실제 비교 평가 전까지 미확정이며 P0/P1/P2는 사용 빈도 통계가 아닌 제안된 우선순위다. 이 디렉토리는 후속 작업의 정본이며 스킬 개편은 별도 커밋으로 진행한다.

## 2차 검증 현재 체크포인트 (2026-12-30)
[Phase 2 integrity checkpoint](evidence/phase2-integrity-20261230/audit.md) · [원전 검증 범위](evidence/phase2-integrity-20261230/source-provenance-policy.md) · [원전 재확인](evidence/phase2-integrity-20261230/source-recheck.tsv). 266/266은 1차 지식 문서 보강 범위이며 최종 수락 0/266. 외부 원본 보존, 신규 12개 미등록. 실제 모델 A/B/C·실물/런타임 및 전체 원전 검증은 별도. 2차 read-only 검증 도구: `tools/audit-phase2.mjs`.

## Phase 2 global and imported companion discovery (2026-12-30)
[Integration audit](evidence/phase2-global-integration-20261230/audit.md) · [manual discovery index](evidence/phase2-global-integration-20261230/discovery-index.tsv). This is a refactor review aid, not automatic registration, a new runtime router, or evidence of actual skill activation. 22 protected entrypoints have no direct companion path; resolve installation/precedence and independent evaluation before acceptance.

## Phase 2 overall knowledge coverage (2026-12-30)
[종합 감사](evidence/phase2-knowledge-coverage-20261230/audit.md) · [266개 개별 원장](evidence/phase2-knowledge-coverage-20261230/coverage.tsv) · [원전 재확인](evidence/phase2-knowledge-coverage-20261230/source-recheck.tsv). 구조 전수 감사와 12개 심화 문서 표본 내용 검토를 구분한다. 이전 queue는 계획 당시 상태, status-w1은 현재 검증 대기, coverage는 후속 작업 우선순위다. 실제 독립 평가 및 수락과 혼동하지 않는다.

## Phase 3 checkpoint (2026-12-30)
P-A~F 여섯 파일럿에서 실제 실물 또는 실행 근거를 확보했고 P-F에서 보존 파일 28개, 소스 7개와 이전 원격 영수증을 재대조했다. [종합 감사](evidence/phase3-pilot-f-release-20261230/audit.md) · [파일럿별 현황](evidence/phase3-pilot-f-release-20261230/pilot-coverage.tsv). 6/6 실행 착수 및 부분 근거, 0/6 전체 수락, 독립 A/B/C NOT_RUN. 266개 검증 대기와 신규 12개 미등록을 유지한다. 다음 작업은 독립 평가의 실제 실행과 필수 품질/환경 공백 해결이다.
