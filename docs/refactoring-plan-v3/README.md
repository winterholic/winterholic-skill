# Winterholic Skill — 심층 전문 지식 고도화 v3
작성: 2026-12-31 KST · 상태: ACTIVE_PLAN (실행 및 수락 미완료)
감사 기준: [67e2bf36](https://github.com/winterholic/winterholic-skill/commit/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9) → [77c12885](https://github.com/winterholic/winterholic-skill/commit/77c12885f3c33ab067bff09384a2d5cf867c75f6)

## 0. 이 문서가 정본이다
v2의 19개 웨이브는 초도 처리 이력이다. v2 계획과 큐를 더 이상 현재 진행 상태나 실행 지시로 사용하지 않는다. 기존 문서를 삭제하지 않고 [역사적 기록](../refactoring-plan-v2/README.md)으로 보존한다. 그 안의 개별 분야 연구 질문, 원전 후보, 실물 과제는 v3 workpack의 입력으로 재사용하되 v3 품질 계약 및 새 실측으로 갱신한다. v2 계획을 처음부터 반복하지 않는다.

## 1. 본질
Winterholic Skill은 지시를 많이 쌓아 모델의 사고를 억지로 제어하는 시스템이 아니다. 뛰어난 모델도 일반적인 사전 지식만으로는 하기 어려운 수준의 전문적 판단, 창의적 설계, 구현, 비평을 할 수 있게 **실제로 쓸 수 있는 전문 지식을 공급하는 개인 하네스**다. 무손실 고신호 지식과 필요 시 로딩, fresh context, 효율적인 작업 분해는 유지한다. 발동 개선이나 절차 강화만으로 목표 달성을 주장하지 않는다.
- 전문가의 사고방식은 페르소나나 유명인의 어록이 아니라 원리·선택 조건·관찰·반례·실제 사례로 전수한다.
- 기본 모범 사례를 반복하는 것보다 기본 모델이 놓칠 판단, 상충하는 접근, 전문적 디테일을 우선한다.
- 창작과 기획은 감각·의도·질을 상세히 가르친다. 기계적인 규칙 강제나 미감의 단일 스타일화를 경계한다.
- 실행·라우터·워크플로우는 지식형과 구분한다. 길어지는 것이 개선은 아니다. 실제 효과가 없는 절차는 축소할 수 있다.
- 품질은 문서 줄 수, 링크 수, 스킬 수, 정적 검사, 보고서 분량이 아니다. 정확성·깊이·검색 가능성·전이·실제 산출물과 비용으로 판단한다.

## 2. 범위
기존 255 경로 중 BIZ 52, DEV 92, LIFE 38, STOCK 22, 글로벌 20, 기존 workflow 5, 자작 sub 2 = 231개 직접 개정 대상. 나머지 sub/imported 23개는 원본 보존·적법성·호환 검토 대상. 기존 harness-engineering 1개는 참조 기준으로만 사용하며 변경 제외. 신규 BIZ 5, DEV 6, workflow 1 = 12개 미수락 후보. 총 267개 경로, 작업 범위 266개/제외 1개. 이는 Git 경로 분모이지 독립 스킬 설치 수가 아니다. 로컬 과학 166종·개인 전략 overlay·비공개 프로젝트는 별도 명시 승인과 접근 없이 수정/반입하지 않는다.

## 3. 문서 지도
| 문서 | 책임 |
|---|---|
| [01-audit-baseline.md](01-audit-baseline.md) | 감사 근거, 실제 변경 규모, 발견한 잔존 오류, 범위 한계 |
| [02-knowledge-and-research-standard.md](02-knowledge-and-research-standard.md) | 지식 깊이, 원전 연구, claim ledger, 사례 및 로딩 구조, 통합 |
| [03-biz-specialists.md](03-biz-specialists.md) | 기존 BIZ 52의 분야별 심층 연구 및 산출 기준 |
| [04-dev-specialists.md](04-dev-specialists.md) | 기존 DEV 92의 고급 원리, 실무, 실측 |
| [05-stock-life-specialists.md](05-stock-life-specialists.md) | STOCK 22/LIFE 38의 시점·정확성·안전·연구 |
| [06-new-candidates.md](06-new-candidates.md) | 신규 12 후보별 수직 연구·수락·격리 |
| [07-global-workflows-external.md](07-global-workflows-external.md) | 글로벌·워크플로우·서브·외부 및 하네스 경계 |
| [08-evaluation-and-acceptance.md](08-evaluation-and-acceptance.md) | A/B/C, 독립 평가, 실물·비용, 회귀 및 DoD |
| [09-execution-roadmap.md](09-execution-roadmap.md) | 우선순위, 웨이브, 상태와 증거, 지속 실행/통합 |
| [10-skill-work-queue.tsv](10-skill-work-queue.tsv) | 267 경로의 v3 작업 원장; 개별 v2 연구 질문은 과거 입력 링크 |
| [11-evidence-templates.md](11-evidence-templates.md) | 감사·연구·사례·평가·인계의 최소 증거 스키마 |
| [12-executable-batches.md](12-executable-batches.md) | 266개 경로별 실행 배치·의존성·작업 묶음 |
| [13-preserved-path-review.md](13-preserved-path-review.md) | 보존 대상 23개 경로별 권리·호환성 및 실물 검증 |
| [14-vertical-pilot-and-judgment-anchors.md](14-vertical-pilot-and-judgment-anchors.md) | 실제 산출물 파일럿·근접 실패·품질 판정 앵커 |
| [15-research-closure-and-evaluation-operations.md](15-research-closure-and-evaluation-operations.md) | 심층 연구 종료 기준·지식 효과 검증·독립 평가 운영 |

## 4. 첫 행동
09에서 현재 우선순위와 실행 방식을 읽고 10에서 대상 ID를 잡는다. 01의 잔존 결함을 재현하고 02·08의 계약 및 해당 도메인 문서를 적용한다. v2의 기존 상세 workpack은 해당 스킬 절만 읽는다. 하나의 영역을 원리→사례→판단→검증까지 수직 완결한 뒤 인접 스킬로 확장한다. 상시 description이나 하네스를 무지성 변경하지 않는다. 실제 작업의 증거와 상태를 원장에 저장하고 큰 작업 단위로 통합한다.
