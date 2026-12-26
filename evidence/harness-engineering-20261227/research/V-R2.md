# V-R2: R2-anthropic.md 독립 사실 검증

- 검증일: 2026-12-27
- 대상: `research/R2-anthropic.md`
- 방법: 원 출처를 curl 로 직접 받아 grep 으로 대조했다. 공식 문서는 `.md` 원문, 블로그는 HTML 원문에서 텍스트를 추출했다. CHANGELOG 는 raw 원문을 봤고, 날짜는 GitHub Releases API 의 `published_at` 으로 확인했다. WebFetch 요약은 쓰지 않았다.
- 선정 기준: 신뢰도 H 표기, 또는 「하네스 설계 시사점」에서 근거로 쓰인 claim. 모두 15건.

## 결과 표

| # | Claim | 판정 | 대조한 출처 | 근거·메모 |
|---|---|---|---|---|
| 1 | A1 현행 Latest 4종의 가격·기본 effort·1M/128K·thinking·컷오프 | confirmed | platform.claude.com/docs/en/about-claude/models/overview.md | 표의 값이 원문과 모두 일치한다. Haiku 5.5 의 thinking 은 "Adaptive"로만 적혀 있고 "(always on)"은 붙지 않는다. D15 의 cache read 비율(Fable 2.5%, Opus/Sonnet 5.5·5.6 5%)도 같은 페이지에서 확인했다. |
| 2 | A2 출시일과 Claude Code 반영 버전 | confirmed | release-notes/overview.md, CHANGELOG.md | 출시일 09-01, 09-22, 09-28, 10-07, 11-09, 12-21 이 원문과 일치한다. 2.1.257, 280, 284, 293, 321, 354 에 각 모델 "Added" 줄이 있다. v2.1.354 의 published_at 은 2026-12-21T19:35Z 다. |
| 3 | A6 Haiku 5.5 는 low/medium 에서 검증 없이 완료 보고, 검증 문단 추가 권장, "answer directly"로 thinking 이 안 멈춤 | confirmed | prompting-claude-haiku-5-5.md §Tell coding agents to verify their changes | "At `low` and `medium` effort, Claude Haiku 5.5 sometimes reports a code change as done without running a check" 원문이 있다. answer-directly 건은 §effort tips 에 있다. 근거는 Anthropic 내부 테스트다. |
| 4 | A7 SWE-bench Pro 부분집합 89.9%/93%, Optiver 75.7% vs 75.0%, 출력 토큰 53% 감소, 포화 경고 | confirmed | claude.com/resources/articles/how-teams-evaluate-new-models (2026-12-17, Sara Mote) | 수치와 문구가 모두 원문에 있다. Optiver 수치는 "Optiver's internal testing … September 2026"로 표기돼 있다. R2 가 신뢰도를 L/M 으로 낮춘 판단은 적절하다. |
| 5 | B1 Fable 5.2 「Review prompts and harnesses designed for earlier models」 verbatim 과 재검토 대상 목록 | partially | prompting-claude-fable-5-2.md | 인용문은 글자 그대로 일치한다. 다만 원문 목록은 **7항목**(delegate, token budget, edits earlier turns, treat-as-done, think less, style rules, rules/notes/memories)이다. R2 의 표와 요약 2번은 "6종"이라고 적었다. 표 안에는 7개가 나열돼 있어서 개수만 틀렸다. |
| 6 | B2 "Skills developed for prior models are often too prescriptive for Claude Fable 5…" | confirmed | prompting-claude-fable-5.md §Recommended scaffolding changes | 원문과 일치한다. R2 가 미확인으로 남긴 시점은 좁힐 수 있다. Release notes 상 Fable 5 출시일은 2026-06-09 다. 가이드 게시일 자체는 여전히 확인하지 못했다. |
| 7 | B3+B4 "never"는 절대로 받아들임, 정지 조건을 줄이되 위험·비가역 확인 단계는 유지, 관찰 맥락은 주로 멀티에이전트 | confirmed | prompting-claude-fable-5-2.md §Keep caution from piling up | 세 문장 모두 원문에 있다. "In early testing, Anthropic saw this mostly when several agents worked together"도 있다. 단 적용 범위는 Fable 5.2 가이드에 한정된다. |
| 8 | B6 "A never or always in your CLAUDE.md [is read as absolute]… should be a deny rule, a hook or a CI check", "can you take it back?" | **partially (중요)** | claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, Lydia Hallie) | 원문은 "A never or always in your CLAUDE.md **is still up to the model**."이다. R2 가 대괄호로 보충한 "[is read as absolute]"는 원문과 **뜻이 반대**다. 블로그의 요지는 "산문 규칙은 결국 모델 재량이라 강제되지 않는다"이다. 결론(deny rule·hook·CI 로 옮겨라)과 "take it back" 질문은 원문과 일치한다. 요약 3번이 "never 를 문자 그대로 받는다"를 이 블로그에도 귀속한 부분은 바로잡아야 한다. 그 주장의 출처는 Fable 5.2 가이드뿐이다. |
| 9 | B9 "treat that answer as done"이 Opus 5.5 와 Fable 5.2 에서 **정반대 효과** | **refuted** | prompting-claude-opus-5-5.md §Thinking instructions in chat system prompts, prompting-claude-fable-5-2.md | Opus 5.5 가이드도 같은 문구에 대해 이렇게 경고한다. "might also make the model less likely to point out a mistake in an earlier answer on its own… test for it before adopting". 따라서 효과의 방향은 같고 정도만 다르다(Fable 5.2 는 "far less likely"). R2 는 서로 다른 두 지시도 섞었다. 하나는 "think carefully" 줄을 **제거**하는 것(원문 "replies start sooner, with no clear decline")이고, 다른 하나는 "treat as done" 줄을 **추가**하는 것이다. 이 claim 을 근거로 한 시사점 1("같은 문구가 정반대 효과")은 근거를 잃는다. 모델 프로파일을 분리하자는 결론 자체는 B4 와 A6 의 대비로 여전히 뒷받침된다. |
| 10 | D1 스킬 listing 예산: 컨텍스트 1%, 덜 쓰는 스킬부터 description 탈락, 항목당 1,536자, 설정 키 | confirmed | code.claude.com/docs/en/skills.md §Skill descriptions are cut short | "The budget scales at 1% of the model's context window… drops descriptions starting with the skills you invoke least"가 원문 그대로 있다. `skillListingBudgetFraction`, `SLASH_COMMAND_TOOL_CHAR_BUDGET`, `name-only`, `skillListingMaxDescChars` 모두 확인했다. |
| 11 | D2 `/doctor prompt-audit`(v2.1.283), `/skill-doctor`(v2.1.252) | partially | memory.md §Audit your instruction files, skills.md, CHANGELOG.md | prompt-audit 는 CHANGELOG 2.1.283 의 "Added `/doctor prompt-audit`"(published 2026-09-25)와 docs 문구, `/claude-api` 경유 여부까지 모두 일치한다. `/skill-doctor` 는 docs 가 "requires v2.1.252 or later"라고 쓰지만, CHANGELOG 의 "Added `/skill-doctor`" 줄은 **2.1.261** 절에 있다. 두 1차 출처가 서로 달라 도입 버전은 확인 필요로 둬야 한다. |
| 12 | D3 `claude plugin eval`(v2.1.269): 기본 3회, with/without 비교, 임계 미달 시 non-zero exit | confirmed | plugin-evals.md, CHANGELOG 2.1.269 | `--runs` 의 기본값은 3이고 `with-without` arm 이 있다. 임계 미달이면 exit 1 이다. Δ 는 exit code 에 영향을 주지 않는다는 점도 원문에 명시돼 있다. 2.1.269 의 published_at 은 2026-09-11 이다. |
| 13 | D6 동시 서브에이전트 기본 20→64(4GB 이하 32), v2.1.349, 중첩 3층, ultracode 면제 | confirmed | sub-agents.md §Concurrent subagent limit, CHANGELOG 2.1.349 | "From v2.1.349 … More than 4 GB: 64 / 4 GB or less: 32"가 원문에 있다. CHANGELOG 문구는 "from 20 to 64"다. published_at 은 2026-12-16 이다. |
| 14 | D12 v2.1.348 "MEMORY.md is no longer presented to Claude as instructions it must follow exactly", 200줄/25KB | confirmed | CHANGELOG 2.1.348, memory.md | 원문과 글자 그대로 일치한다. v2.1.348 의 published_at 은 2026-12-15 다. 200줄/25KB 는 memory.md 에 있다. |
| 15 | F1 fold-subagents 글: fewer subagents, "no longer needed", telephone game, dividing by context, 약 2배, Claude Code 시스템 프롬프트 80% 이상 축소 | confirmed (뉘앙스 보정) | claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop (2026-10-22, Diane Sarkis) | 인용문은 모두 원문에 있다. 80% 는 링크가 아니라 본문에 있다("we reduced Claude Code's system prompt **for more advanced models** by over 80%"). R2 의 한계란에 적힌 "80% 는 링크 원문 미확인"은 정정 대상이다. 다만 R2 가 한정어 "for more advanced models"를 빠뜨렸다. 2배는 고객 1곳의 사례다. |

## 추가 관찰(15건 외 부수 확인)

- F2(components of agent memory, 2026-11-06)는 R2 가 WebFetch 경유로 표기한 항목이다. HTML 원문으로 대조한 결과 "tell Claude what memory is for, but not how to use it", "record only failures"에서 이득을 잃었다는 결과, Sonnet 4.6 이 "nearly doubled", "an incorrect note can be carried into every session"이 모두 원문에 있었다. 다만 "강한 모델" 실험 대상은 Opus 4.7·Opus 5 이고, R2 가 적은 적용 모델 범위(Opus 5.5, Fable 5)는 이 실험보다 넓다.
- E3 의 "자동 계속 2~3회에서 멈춤"은 Opus 5.5 가이드의 "stop after two or three automatic continuations"와 일치한다.
- E4 의 `elapsed 340s / 1200s` 와 "teams finish sooner"는 원문과 일치한다.
- D14 의 400K 는 CHANGELOG 2.1.334(published 2026-12-01)의 "near 400K on most current 1M models … (rolling out)"과 일치한다.
- B5 의 auth helper 예시, D17 의 14%/89%(1,053명), F4 의 "more than fifty rounds", "Report five of those at most"도 원문에서 확인했다.

## 정정 권고 요약

1. **B9 와 시사점 1**: "정반대 효과"를 "같은 방향, Fable 5.2 에서 부작용이 훨씬 큼"으로 고친다. "think carefully 제거"와 "treat as done 추가"를 분리한다.
2. **B6 와 요약 3**: 대괄호 보충을 원문 "is still up to the model"로 바꾼다. "never 를 절대로 받는다"의 출처는 Fable 5.2 가이드로 한정한다.
3. **B1·요약 2**: "6종"을 "7종"으로 고친다.
4. **D2·요약 4**: `/skill-doctor` 도입 버전을 "docs v2.1.252 / CHANGELOG v2.1.261, 확인 필요"로 고친다.
5. **F1**: 80% 앞에 "for more advanced models" 한정어를 넣는다. 한계란의 "링크 원문 미확인"은 삭제한다.
6. **B2**: Fable 5 출시일을 2026-06-09(release notes)로 보강한다. 가이드 게시일은 미확인으로 유지한다.
