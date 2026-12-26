---
name: context-compaction-implementations
topic: 컨텍스트 압축을 실제로 구현한 두 방식 — 이벤트 소싱 요약(OpenHands) vs 무손실 elide + 캐시 보존(SWE-agent)
category: 03-patterns
added: 2026-08-25
source: docs.openhands.dev/sdk/arch/condenser · swe-agent.com history_processor_config · OpenHands PR #5306/#7311/#7578 (본문 직접 확인분 표기)
tags: [compaction, context, open-source, cache, event-sourcing, 2026-08]
status: revised-2026-12-27
last_verified: 2026-12-27
volatility: experiment
revision_note: SWE-agent식 이전 턴 elide를 이식 후보로 볼 때의 모델 조건 경고(preserved thinking 모델은 이전 턴 편집 시 thinking 무효·API 400)와 elision·요약 순서에 관한 preprint 근거를 추가했다.
verification_note: 아키텍처 문서·PR 본문은 확인. 소스 파일 원문과 일부 이슈는 미열람
---

# 컨텍스트 압축 구현 두 갈래

## 핵심 한 줄
압축은 "요약할까 말까"의 문제가 아니라 **①손실을 어디에 둘 것인가 ②되감을 수 있게 만들 것인가 ③프롬프트 캐시를 깨뜨릴 것인가** 세 축의 설계 문제이고, 오픈소스 하네스 둘이 **정반대 답**을 내놨다.

> 코퍼스의 [[context-reset-vs-compaction]]은 *"압축기에게 무엇을 버릴지 맡기지 않는다"*는 **원칙**을 세웠다. 이 문서는 그 원칙을 **코드로 구현한 두 사례**다.

---

## A. OpenHands — Condenser (LLM 요약 + 이벤트 소싱)

**계약**: `CondenserBase.condense(View) -> View | Condensation`. 변경 없는 View를 돌려주거나 `Condensation` 이벤트를 낸다.
**RollingCondenser**: 히스토리를 **Head / Middle / Tail** 3구간으로 나눠 **중간만 요약**한다(앞과 최근은 원문 보존).

**`LLMSummarizingCondenser` 기본값**
| 파라미터 | 값 | 의미 |
|---|---|---|
| `max_size` | **120** 이벤트 | 압축 트리거 임계 |
| `keep_first` | **4** | 앞쪽 원문 보존 개수 |
| 압축 후 목표 | `max_size // 2` = **60** | |

**요약용 LLM을 추론용과 분리해 주입**하며 문서가 *"흔히 더 싼 모델"*을 쓴다고 명시한다.

### ★ 배울 점 — 압축이 파괴적 연산이 아니다
`Condensation` 이벤트가 **`forgotten_event_ids` + `summary` + `summary_offset`** 을 담아 **이벤트 로그에 append**되고, 에이전트는 그 스텝을 early return 한다. 다음 스텝에서 **`View.from_events()`가 로그를 재생**해 잊힌 이벤트를 필터링하고 summary를 offset 위치에 삽입해 뷰를 재구성한다.

⇒ **원본 로그는 손실되지 않고, 압축이 재현·되감기 가능하다.** "압축 후 상태를 잃는다" 류 버그의 구조적 해법이다.

### 이 설계는 후행 수정이었다 (실패 사례가 본체다)
- **PR #5306**(최초 도입) — NoOp / RecentEvents / LLM 3종. **기본값을 NoOpCondenser로 두어 "설정 전에는 눈에 보이는 변화가 없게"** 했다. 계약은 아직 `list[Event] -> list[Event]`. PR의 명시 목적 중 하나가 *"서로 다른 condenser 구현의 효능을 평가할 evaluation framework의 기반"* 이었다
- **#7311** — `AgentCondensationAction`으로 압축 범위(`start_id`·`end_id`)와 summary를 기록해 **압축을 히스토리에서 추적 가능하게**
- **#7578** — 컨텍스트 초과 시 truncation을 `CondensationAction` emit으로 교체. **컨트롤러가 event stream과 history를 직접 동기화하던 방식을 없앴다**

⇒ **실패의 본체: 컨트롤러가 상태를 직접 잘라내던 초기 구현이 동기화 붕괴를 낳았고, 그래서 이벤트 소싱으로 갈아탔다.** 증상 리포트가 #7175 *"컨텍스트가 나중이 아니라 과거 시점으로 리셋된다"*.
관련 미해결 축 — 이벤트 **개수**가 아닌 **토큰** 기반 트리거 요구(#6707), Memory Condensation 상위 이슈(#5715).

> ⚠️ #7175·#6707·#5715는 **검색 스니펫만** 확인했다(본문 미열람). *"요약이 중요한 부분을 잊는다"*, *"Sonnet이 이벤트에 휩쓸려 요약 지시를 잊는다"* 같은 발화는 **정확한 출처를 특정하지 못했으므로 인용 금지**.

---

## B. SWE-agent — history_processor (무손실 elide + 캐시 경계 고정)

벤치마크 하네스가 **평가를 위해 무엇을 고정하는지**의 1차 자료다.

| 처리기 | 기본값 |
|---|---|
| `last_n_observations` | `n` 필수, `polling=1`, `always_keep_output_for_tags={'keep_output'}`, `always_remove_output_for_tags={'remove_output'}` |
| `tag_tool_call_observations` | `tags={'keep_output'}`, `function_names` 필수 |
| `cache_control` | `last_n_messages=2`, `last_n_messages_offset=0`, `tagged_roles=['user','tool']` |
| `remove_regex` | `remove=['<diff>.*</diff>']`, `keep_last=0` |

### ★★ 코퍼스에 없던 트레이드오프 — 컨텍스트 절약과 캐시 히트가 충돌한다
공식 문서 경고: **`last_n_observations` 사용은 프롬프트 캐싱을 깨뜨린다** — 관찰이 생략되면서 **매 쿼리마다 히스토리가 바뀌기 때문**이다.

⇒ 그래서 SWE-agent는 **요약 LLM 호출 없이** ⓐ **태그 화이트리스트 기반 선택적 보존**과 ⓑ **`cache_control`이라는 별도 처리기로 캐시 경계를 선언적으로 고정**하는 쪽을 택했다.

**이것이 [[harness-cost-measurement]]에 직접 붙는다** — 컨텍스트를 줄이면 캐시가 깨져 **비용이 오히려 늘 수 있다.** "토큰을 줄였다"를 성과로 보고하기 전에 **cache_read가 어떻게 변했는지**를 함께 봐야 한다. (4차 라운드 서브에이전트 세금 실측에서도 fan-out 시 캐시 라이트가 4,660 → 135,825로 급증했다.)

또한 SWE-agent의 툴은 **번들** 단위로 배포된다 — `bin/` 실행파일 + `config.yaml`(각 툴의 signature·docstring·arguments 선언) + `install.sh`. **`state`는 매 액션 이후 실행돼 JSON을 반환하는 특수 커맨드**로 현재 작업 디렉터리·열린 파일 같은 상태를 프롬프트 템플릿에 주입한다. (툴 번들 부분은 스니펫 확인 — 본문 미열람)

---

## 두 방식의 대비 (결정 축)

| | OpenHands | SWE-agent |
|---|---|---|
| 손실 위치 | **LLM 요약**(손실 압축) | **무손실 elide**(관찰만 생략) |
| 되감기 | **가능**(이벤트 소싱) | 해당 없음(원 히스토리 보존) |
| 트리거 | 이벤트 **개수**(120/4/60) | `n` 개 관찰 |
| 요약 LLM | **별도·저가 모델** | **호출 없음** |
| 프롬프트 캐시 | 요약 시점에 무효화 | **캐시 경계를 선언적으로 고정** |
| 우선순위 | **장기 세션 지속성** | **벤치마크 재현성·캐시 비용** |

> ⚠️ **이식 전 모델 조건 (2026-12 추가)**: preserved thinking 모델(Fable 5.2, Opus 5.6 등)에서는 시스템 프롬프트·도구·이전 메시지를 요청 사이에 바꾸면 그 뒤 thinking 블록이 무효가 되고 Messages API가 400(prefix check)을 낸다. 이력 축소는 context editing(`clear_tool_uses`·`clear_thinking`)이나 compaction으로만 하고 나머지는 append-only로 둔다 [Official Doc · Fable 5.2 가이드, Opus 5.6 migration · R2:E1, R1a:C9]. SWE-agent식 관찰 elide를 자체 API 하네스에 옮기려면 이 조건부터 확인한다. Claude Code 사용자는 런타임이 처리한다.
>
> **순서에 관한 근거(preprint)**: 규칙 기반 elision을 먼저 하고 LLM 요약을 나중에 하는 방식이 비용이 가장 낮았다(8개 패널 중 7개). 되돌리기용 recall 도구는 64개 설정 중 36개에서 한 번도 호출되지 않았다 [Preprint · arXiv 2609.20804 · R4:C-05·C-06, 오픈 모델·태스크당 1회]. 기본 self-summarization을 이긴 compaction 전략은 없었고, 더 많이 버리는 전략은 OpenAI 모델에서 최대 약 20pt를 깎았지만 Opus 4.6에서는 CI 안이었다 [Preprint · arXiv 2610.31778 · R4:C-23].

**선택 기준**: 세션이 길고 상태 연속성이 중요하면 A, 반복 실행·비용·재현성이 중요하면 B. **Claude Code의 auto-compaction은 A 계열**이므로, [[harness-cost-measurement]]의 *"compaction은 high-level 3/3 보존 · 세부 0/3 소실"* 실측이 그대로 적용된다.

## CLOSED를 "해결됨"으로 읽지 말 것 (검증자 정정)
- OpenHands 두 건은 `NOT_PLANNED` + Stale 라벨
- cline #5616은 **`COMPLETED`** 로 종료(*"Context management has been improved"*), 후속 **PR #5869(2025-08-28)로 Auto Compact 기본값을 OFF로 뒤집었다**
- Roo #10968도 `COMPLETED`

⇒ 규칙은 *"레포 불문 CLOSED는 무의미"* 가 아니라 **"`stateReason`과 Stale 라벨을 봐라"** 로 좁혀야 한다. (같은 주제의 다른 판정은 [[../04-anti-patterns/fake-multi-agent-verification]] — 거기서는 봇 자동 클로즈였다)

## 미확인
- OpenHands 소스 파일 원문 미열람(레포가 `All-Hands-AI/OpenHands` → `OpenHands/OpenHands`로 이동 + SDK 분리로 경로 변경 추정). **요약 프롬프트 원문**을 인용하지 못했다
- Cline `src/core/prompts/system-prompt/` 는 fetch 404 — 파일 목록·시스템 프롬프트 크기·모델별 variant 수 미확인
- **Goose · Aider · Continue · OpenCode · Roo Code 미조사.** 특히 **Aider의 repo-map(트리시터 기반 컨텍스트 선택)** 과 Goose의 extension/permission 모델은 이 질문의 핵심 공백일 가능성이 높다 — '없다'가 아니라 '안 봤다'

## 관련 자료
- [[context-reset-vs-compaction]] — 원칙 층
- [[harness-cost-measurement]] — 압축 손실 실측 + 캐시 충돌
- [[context-preselection-repomap]] — 압축 대신 사전 선택(Aider repo-map)
- [[../02-components/subagent-context-inheritance]] — 서브에이전트 경계 = compaction 경계
- [[../04-anti-patterns/fake-multi-agent-verification]] — 이슈 종료 상태 읽는 법

## 출처
- https://docs.openhands.dev/sdk/arch/condenser (**직접 fetch**)
- https://github.com/OpenHands/OpenHands/pull/5306 (**직접 fetch**)
- https://github.com/OpenHands/OpenHands/pull/7311 · /pull/7578 · /issues/7175 · /issues/6707 · /issues/5715 (스니펫)
- https://swe-agent.com/latest/reference/history_processor_config/ (**직접 fetch**)
- https://swe-agent.com/1.0/config/tools/ (스니펫)
- work-history 2026-08-25.md
