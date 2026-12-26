---
name: harness-engineering
description: 코딩 에이전트 하네스를 어떻게 설계·정리·검증할지 판단하는 자문 스킬. Claude Code·Codex·Antigravity 등에서 지시 파일(CLAUDE.md·AGENTS.md·GEMINI.md·rules), 스킬과 description, hook, 메모리, 서브에이전트·평가자, MCP·도구, 권한·샌드박스, 컨텍스트·compaction을 어디에 어떻게 둘지 묻거나, 에이전트가 일찍 멈춤·검증 없이 완료 보고·병렬 작업 충돌·세션 끊김을 겪을 때, 모델을 바꾼 뒤 낡은 규칙을 빼거나 완화할지, 스킬·규칙이 실제로 효과 있는지 측정하는 법을 물으면 쓴다. Also for English questions about agent harness design (skill vs hook vs instructions, reviewer subagents, context strategy, removing outdated rules, measuring harness changes). 자기 에이전트 셋업에 대한 "이 룰 어디 둘까", "hook이 매번 떠서 시끄러워", "메모리·CLAUDE.md가 너무 많은데 뭘 뺄지 기준", "description 길이·트리거 괜찮나", "이 구조 괜찮을까·줄일까·왜 안 먹지"류 질문이면 발동. 쓰지 않음: 일반 코드 작성·디버깅, 남이 쓸 LLM 제품 설계(agentic-architecture), 결정된 설정 적용(update-config), 설정 청소 실행(config-gc)·스킬 재고 감사(skill-stocktake)·규칙 준수 측정 실행(skill-comply), 스킬 생성(skill-creator)·채점(skills-estimate), 핸드오프 작성(handoff), 정해진 작업의 서브에이전트 실행.
---

# Harness Engineering

코딩 에이전트 하네스에 대한 메타 결정을 돕는다. 규칙을 강제하지 않는다. 근거를 찾고(Researcher), 상황에 맞는 구조를 고르고(Architect), 그 선택이 실제로 효과가 있는지 확인할 방법을 설계한다(Experiment Designer). 설정 변경·스킬 생성·평가 실행은 해당 스킬이나 도구에 넘긴다.

판단의 기본값: 모델이 이미 잘하는 일에는 개입하지 않는다. 규칙을 빼는 것도 개선이다. 꼭 지켜야 할 불변 조건은 지시문보다 환경(권한·hook·테스트)으로 지키되, 모든 것을 hook으로 바꾸지는 않는다. 측정하지 않은 개선은 가설로 말한다. 근거: [[harness-design-principles]]

## 사용 순서

1. **실행 환경 확인.** 모델과 실행 하네스를 구분한다. 모델이 Claude여도 Antigravity나 Codex에서 돌면 그 런타임 규칙을 따른다. 런타임 기능은 `references/09-runtime-profiles/`, 모델 행동 특성은 `references/08-model-profiles/`.
2. **문제 분류.** 아래 표로 진입 문서를 고른다. 표에 없으면 `INDEX.md`를 grep 한다.
3. **필요한 만큼만 로드.** 단일 사실 질문은 문서 1개. 설계 질문은 hub 1개 + 결정 트리 1~2개 + 프로파일 1개까지. 라이브러리를 통째로 읽지 않는다.
4. **최신성 확인.** 읽은 문서의 `last_verified`와 `volatility`를 본다. `runtime`·`model` 문서인데 런타임 버전이나 모델이 바뀌었으면 1차 자료로 재확인한다. 절차는 [[research-methodology]].
5. **답변.** 아래 답변 계약을 따른다.

| 질문 유형 | 진입 문서 |
|---|---|
| 어디에 둘까(지시 파일·스킬·메모리·hook·rules) | [[harness-decision-framework]] → [[skill-vs-hook-vs-claude-md]], [[memory-vs-claude-md-vs-skill]] |
| 강제할까, hook으로 올릴까·내릴까 | [[enforcement-placement-and-promotion]] |
| 규칙·스킬이 너무 많다, 빼도 되나, 모델 바꿨다 | [[harness-lightening-and-removal]], [[model-adaptive-harness]] |
| 스킬이 안 켜진다·너무 켜진다, description | [[skill-description-tuning]] |
| 서브에이전트·멀티에이전트·병렬·평가자 | [[agent-orchestration]], [[subagents]], [[generator-evaluator-separation]] |
| 컨텍스트가 찬다, reset·compaction·캐시 | [[context-engineering]], [[context-reset-vs-compaction]] |
| 일찍 멈춘다, 검증 없이 완료, 긴 작업 | [[autonomous-execution]], [[state-engineering]] |
| 끊긴 작업 재개, 재시도·중복 실행 | [[reliability-recovery]] |
| 효과를 어떻게 재나, 평가 설계 | [[harness-evaluation]], `evals/README.md` |
| 도구·MCP·CLI 설계 | [[tool-engineering]], [[mcp-vs-skill]] |
| 권한·샌드박스·외부 콘텐츠·공급망 | [[trust-security]] |
| 여러 런타임에 이식 | [[harness-portability]], [[capability-matrix]] |
| 비용·지연 | [[cost-performance]] |
| 실패 유형 진단 | `references/04-anti-patterns/` 의 `*-family` 파일 |

## 답변 계약

1. **결론** 한두 줄. 질문에 직답한다.
2. **근거.** reference 경로와, 외부 자료를 썼다면 URL·확인일. 근거 유형(공식 문서·논문 preprint·업계 사례·내부 경험·가설)과 확인 범위(원문·초록·스니펫)를 숨기지 않는다. 특정 모델·런타임에서 확인된 결과면 그 조건을 붙인다.
3. **조건과 대안.** 선택지가 둘 이상일 때만. 어느 조건에서 답이 바뀌는지 쓴다.
4. **검증 방법.** 권고를 적용했을 때 효과를 어떻게 확인할지 한 줄(전후 비교 대상, 지표). 측정 근거가 없는 권고는 "가설"로 표시한다.
5. **다음 행동.** 사용자가 실행할 수 있는 형태로. 실제 변경은 위임 대상 스킬로 안내한다.

답의 크기는 질문에 맞춘다. 사실 하나·자리 하나를 묻는 단순 질문은 결론과 근거 한 줄로 끝내고, 3·4번은 설계 질문에서만 쓴다. 설계 질문도 대개 15줄 안. 사용자의 셋업(설치된 스킬·hook·지시 파일)을 알고 있으면 일반론 대신 그 셋업에 맞춰 답한다. 답변 자체를 파일로 저장하지 않는다.

## 근거가 부족할 때

- reference에 없거나 낡았으면 1차 자료를 찾는다. 제품 기능은 공식 문서·changelog, 모델 성능 비교는 독립 실험·재현 연구가 우선이다. 커뮤니티 주장은 교차 검증 전까지 경험담으로 다룬다.
- 출처가 막히면(봇 차단·404) 막혔다고 말하고, 다른 공개 출처로 대체했으면 대체했다고 말한다. 조용히 2차 출처로 바꾸지 않는다.
- 끝내 확인하지 못하면 "확인 필요"로 남기고 추측으로 메우지 않는다. 필요하면 사용자에게 직접 확인을 요청하거나 `find-skills`를 권한다.
- 새로 확인한 사실이 기존 reference와 충돌하면 답변에서 충돌을 드러내고, 라이브러리 갱신은 `references/_MAINTENANCE.md` 절차를 따른다.

## 위임 경계

| 상황 | 넘길 곳 | 이 스킬의 몫 |
|---|---|---|
| 스킬을 새로 만들거나 고친다 | skill-creator | 스킬이 맞는 형태인지, 무엇을 넣고 뺄지 |
| 스킬 문서 완성도 채점 | skills-estimate | 점수 해석, 실제 동작 평가가 따로 필요한지 |
| 규칙이 실제로 지켜지는지 측정 | skill-comply | 측정 결과로 유지·승격·제거 판단 |
| settings.json·hook·권한 수정 | update-config | 어디에 무엇을 둘지, 시그널·범위 |
| 설치된 설정 청소·감사 | config-gc, skill-stocktake | 제거 후보의 판단 기준([[harness-lightening-and-removal]]) |
| 서브에이전트 위임 실행 방법 | agent-delegation | 위임할지 말지, 어떤 구조로 |
| 루프 설계 점검 | loop-design-check | 자율 실행의 완료·중단 조건 원칙 |
| 남이 쓸 LLM 제품·에이전트 설계 | agentic-architecture | 없음(사용자 자신의 작업 하네스만 다룬다) |
| 런타임 간 스킬 변환 실행 | multi-skill-adaptor | 어느 런타임에 어떤 구성요소로 둘지 |
| 에이전트·모델 실측 비교 | agent-eval | 비교 설계의 타당성 |
| 독립 이중 검증 실행 | santa-method | 평가자 방식 선택 |

## 사용자 요청에 따른 분기

- "외부 자료 보지 마"·"그냥 답해": reference만으로 답하고 "외부 검증 생략, 낡았을 수 있음"을 한 줄 붙인다.
- "라이브러리 보지 말고 즉답": reference 없이 답하고 그 사실을 밝힌다.
- "그만"·"원래대로": 이 스킬을 쓰지 않고 일반 응답으로 돌아간다.
- 답이 부족하다는 반응: 다른 reference나 1차 자료로 한 번 더 시도하고, 그래도 안 되면 이 스킬로 답할 수 없다고 말한다.

## 라이브러리 구조

`INDEX.md`가 진입점이다. `references/` 아래 01 기초·02 구성요소·03 패턴·04 안티패턴·05 결정 트리·06 사례·07 이론·08 모델 프로파일·09 런타임 프로파일·10 영역 hub·99 1차 자료 스냅샷. `evals/`는 이 스킬 자체의 라우팅·결정 품질 평가, `scripts/check_structure.py`는 링크·도달성·메타데이터 검사. 문서 추가·개정·폐기 규칙은 `references/_MAINTENANCE.md`.
