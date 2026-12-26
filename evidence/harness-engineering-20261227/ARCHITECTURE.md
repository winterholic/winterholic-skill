# harness-engineering 지식 아키텍처 (2026-12-27 재설계)

## 1. 설계 목표

지식은 풍부하게, 주입은 가볍게. 이번 재설계의 측정 가능한 목표는 세 가지다.

1. 상주 비용 감소: description과 SKILL.md 본문을 줄인다. 라이브러리 확장이 상주 비용으로 새지 않는다.
2. 도달성 유지: 모든 활성 reference가 INDEX 계층에서 2홉 안에 도달한다(`scripts/check_structure.py`가 검사).
3. 결정 경로 연결: 새 지식은 반드시 하나 이상의 결정 경로(decision tree 또는 domain hub)에 연결된다. 연결되지 않은 지식은 dead reference로 본다.

## 2. 계층

| 계층 | 위치 | 변하는 속도 | 재검증 트리거 |
|---|---|---|---|
| Core Principles | `01-fundamentals/`, `07-llm-theory/` | 느림 | 근거 논문 반박·재현 실패 |
| Model Profiles | `08-model-profiles/` | 모델 출시마다 | 모델 변경·공식 마이그레이션 가이드 개정 |
| Runtime Profiles | `09-runtime-profiles/` | 런타임 버전마다 | CLI/IDE 버전 변경·changelog |
| Engineering Domains (hub) | `10-domains/` | 중간 | 하위 패턴 개정 시 |
| Patterns / Anti-patterns | `03-patterns/`, `04-anti-patterns/` | 중간 | 근거 변경 |
| Decision Trees | `05-decision-trees/` | 중간 | 입력 변수 의미 변경 |
| Case Studies | `06-case-studies/` | 사용 결과 변화 시 | 내부 실측 변화 |
| Evidence | `99-sources/` | 고정(스냅샷) | 원문 개정 시 새 스냅샷 추가 |
| Evaluation | `evals/` (스킬 루트) | 스킬 개정마다 | description·라우팅·결정 규칙 변경 |

제안서의 `08`~`20` 13개 폴더 안은 채택하지 않았다. 대부분의 영역이 처음에 문서 1~2개라, 폴더를 나누면 탐색 단계만 늘고 중복이 생긴다. 대신 14개 영역을 `10-domains/` 아래 영역당 하나의 canonical hub로 두고, hub가 기존 패턴·안티패턴·결정 트리·근거를 연결한다. 영역 문서가 커지면 그때 폴더로 승격한다(승격 기준: hub 밖 전용 문서 4개 이상).

## 3. 모델 프로파일과 런타임 프로파일 분리

- 모델 프로파일: 모델 자체의 행동 특성(지시 준수 강도, 과잉 명세 반응, 트리거 성향, 장기 작업 지속성, effort별 차이)과 그 근거. 런타임 기능은 쓰지 않는다.
- 런타임 프로파일: 실행 환경이 제공하는 기능·제약(스킬 로딩, hook 이벤트, 서브에이전트, compaction, goal, sandbox). 모델 특성은 쓰지 않는다.
- 같은 사실이 양쪽에 걸치면(예: "Fable 5에서 todo 도구 제거") 런타임 프로파일에 사실을, 모델 프로파일에 그 이유가 되는 모델 특성을 쓰고 서로 링크한다.
- 날짜별 changelog 다이제스트(`01-fundamentals/2026-*-claude-code-updates.md`)는 역사 자료로 남기고, 런타임 프로파일이 "현재 상태"의 canonical이 된다.

## 4. Progressive Disclosure 단계

1. description (상주): 무엇을 결정하는 스킬인지와 경계만. 키워드 나열 대신 의미 범주.
2. SKILL.md 본문 (발동 시): 문제 분류 → 로딩 규칙 → 답변 계약 → 위임 → 거부 분기. 지식 본문 없음.
3. INDEX.md (발동 시 grep): 문제·결정 시점 → hub/결정 트리. 카테고리별 세부 키워드는 `references/*/_INDEX.md`.
4. hub/결정 트리 1~3개 (질문 복잡도에 비례).
5. 패턴·근거·프로파일 (hub가 가리킬 때만).

단일 질문은 1개, 아키텍처 질문은 hub 1개 + 결정 트리 1~2개 + 프로파일 1개까지를 기본 상한으로 둔다. "reference 1개만"이라는 기존 규칙은 단일 질문에만 적용되도록 완화했다.

## 5. 갱신 정책 변경

- 기존 "기존 파일 직접 수정 금지, append only"는 폐기한다. 2026-08-26에 스스로 확인했듯 옛 파일을 먼저 연 독자가 틀린 내용을 읽는 문제가 있었다. git이 이력을 보존하므로 canonical 파일은 제자리에서 개정하고 `revision_note`를 남긴다. 주장 전체가 대체되면 그때 `status: superseded` + `superseded_by`.
- 최신성 메타데이터는 두 필드만 추가한다: `last_verified`(마지막 확인일), `volatility`(model | runtime | experiment | principle | internal). 일괄 3개월 기준 대신 volatility별 재검증 트리거(위 표)를 쓴다.

## 6. 관련 스킬과의 경계

R1b 감사(연관 스킬 20개)를 근거로 정했다. 이 스킬은 판단과 근거만 맡고, 실행·채점·측정은 넘긴다.

| 스킬 | 그 스킬의 몫 | harness-engineering 의 몫 |
|---|---|---|
| skill-creator | 스킬 작성·수정 실행, description 최적화 루프 | 스킬이 맞는 형태인지, 넣고 뺄 것, 트리거 평가를 어떻게 설계할지 |
| skills-estimate | 문서 완성도 채점 | 점수 해석. 문서 점수와 실제 동작 평가를 분리하라는 판단 |
| skill-comply | 규칙 준수율 측정 실행 | 측정 결과로 유지·승격·제거 판단 |
| config-gc, skill-stocktake | 설정·스킬 청소와 재고 감사 실행 | 제거 후보 판단 기준([[harness-lightening-and-removal]]) |
| update-config(내장) | settings.json·hook·권한 수정 | 어디에 무엇을 둘지 |
| agent-delegation | 위임 실행 절차 | 위임할지, 어떤 구조로 |
| loop-design-check | 루프 실패 모드 점검 실행 | 자율 실행의 완료·중단 원칙 |
| agentic-architecture | 남이 쓸 LLM 제품 설계 | 없음(사용자 자신의 작업 하네스만) |
| multi-skill-adaptor | 런타임 간 스킬 변환 실행 | 어느 런타임에 어떤 구성요소로 둘지 |
| agent-eval, santa-method | 에이전트 실측 비교, 독립 이중 검증 실행 | 비교·평가 설계의 타당성, 평가자 방식 선택 |

다른 스킬에서 발견한 문제는 고치지 않고 기록만 했다: SKILL.md의 학습 루프 그림이 전제하던 weekly-review·work-history 스킬은 존재하지 않는다(그림 삭제). caveman은 등록 스킬이 아니라 sub-skill이다. 여러 스킬 description이 '하네스 다이어트'·'description 다듬어' 같은 표현을 공유해 발동이 겹칠 수 있다(실측은 harness-engineering 쪽만 했다).

## 7. 유지보수와 모델 마이그레이션 절차

새 모델 출시 시: (1) `08-model-profiles/`에 프로파일 추가 (2) `10-domains/harness-lifecycle`의 마이그레이션 체크리스트로 기존 규칙 재평가 (3) `evals/`의 routing·decision 세트를 새 모델로 재실행 (4) 회귀 없으면 프로파일 `last_verified` 갱신. 스킬 본문 재작성은 하지 않는다.
