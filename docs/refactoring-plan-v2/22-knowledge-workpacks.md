# 스킬별 실행 작업 패킷 인덱스 — 계획 v2.1

작성 2026-12-29 KST. 255개 기존 경로(254개 검토, 하네스 1 제외)와 신규 12개를 위한 실행 명세. 원전/개별 개편 방향은 02~15 기존 문서에 있고 이 문서는 그 내용을 대체하지 않는다. 추가 조사 축·질문·실물/실행 작업·판정 앵커는 23~27 문서에 기록. 이는 실제 원문 전수 감사/연구/개발/검증 완료가 아닌, 에이전트가 실행할 계획을 구체화한 것이다.

## 1. 공통 필독 표준

| 문서 | 사용 시점 |
|---|---|
| [16-research-methodology](16-research-methodology.md) | 원문 감사·조사 질문·출처/주장 추적·상충 근거 해결 |
| [17-reference-curation-standard](17-reference-curation-standard.md) | 실물 선정·실제 관찰·근접 대조·전이·권리 |
| [18-knowledge-depth-standard](18-knowledge-depth-standard.md) | 전문 지식 분해·L0~L4 목표 해상도·상세 지침/지연 로드 |
| [19-evaluation-framework](19-evaluation-framework.md) | 유형별 실제 품질 rubric, A/B/C, 독립·holdout, 수락/회귀 |
| [20-execution-protocol](20-execution-protocol.md) | 실행·작업 큐·증거·중단/재개·통합 |
| [21-skill-work-queue.tsv](21-skill-work-queue.tsv) | 기존+신규 전체 작업 정본 연결 및 초기 상태 |

## 2. 개별 실행 패킷

| 대상 | 기본 계획 | 세부 연구/실물/판정 |
|---|---|---|
| BIZ 52 | [03](03-biz-experts.md) | [23](23-biz-workpacks.md) |
| DEV 92 | [04](04-dev-experts.md) | [24](24-dev-workpacks.md) |
| STOCK 22 · LIFE 38 | [05](05-stock-experts.md) / [06](06-life-experts.md) | [25](25-stock-life-workpacks.md) |
| 글로벌 21 · 워크플로우 5 · 서브 11 · 외부 14 | [02](02-global-skills.md) / [07](07-workflows.md) / [08](08-sub-skills.md) / [09](09-imported-skills.md) | [26](26-global-workpacks.md) |
| 신규 12 | [12](12-new-skills-plan.md) ~ [15](15-new-workflow-skill.md) | [27](27-new-skills-workpacks.md) |

총 267개 항목, 266개 개편/신규 검토와 제외 1개. 같은 이름의 upstream 경로는 기존 인벤토리와 작업 큐의 전체 경로로 구분한다. 파일럿 상세는 [11](11-biz-pilot-spec.md) 및 [28-vertical-pilot-acceptance](28-vertical-pilot-acceptance.md).

## 3. 스킬 한 개의 실제 작업 지시

1. 작업 큐에서 path/ID/우선순위/의존성 및 상태 확인. 기존/신규/외부/제외를 구분.
2. 기본 계획의 현행 근거/원전 후보/합격 과제와 해당 workpack의 지식 축/조사 질문/실물 작업/판정 초점을 함께 읽기. 기준선 SHA와 설치본 확인.
3. 실제 기존 본문과 references를 감사하고 중복/보존 사항을 기록. 신규는 인접 전문가 조합 baseline을 확인. 계획의 가설을 기존 결함으로 단정하지 않는다.
4. 조사 질문을 원리/조건/상충 접근/반례/실물/검증으로 세분화하고 원전을 읽어 claim/source/case ledger를 작성. 핵심 지식의 판단 가능성이 부족하면 질문을 확장.
5. 지식 분류와 의사결정→reference/실물 로딩 경로 설계. 상세 품질/의도 지침을 구체적으로 유지하며 불필요한 절차만 검증 결과에 따라 경량화.
6. 실제 산출물과 가까운 대조 사례/반례, 평가 rubric anchor 및 독립 평가 설계. 원본의 권리와 개인정보 확인.
7. 구현 및 실제 렌더/실행/실측, A/B/C와 비용/실패/미검증 기록. 현재 도구로 할 수 없는 실측은 완료 처리 금지.
8. 독립 감사 및 보완, 수락 상태/근거와 롤백. 공유 정본/라우팅·설치 경계 확인. 상태와 증거를 큐에 연결.

문서 템플릿을 채우는 것만으로 완료하지 않는다. 각 스킬에서 업무의 실제 난점과 판단을 바꾸는 정보가 확보되어야 한다. 지식 분류·조사 질문은 조사하면서 더 구체화할 수 있다. 원전 전체를 읽지 않은 것을 읽었다고 표시하거나, 실제 산출물을 보지 않고 미감/성능을 평가하지 않는다. 하네스는 참고만 하며 수정하지 않는다.
