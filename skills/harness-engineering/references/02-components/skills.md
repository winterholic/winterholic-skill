---
name: skills
topic: Claude Code 스킬 — frontmatter 20필드, listing 예산, 호출 방식, compaction 재첨부, 측정 도구
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/skills (원문 .md 직접 수신, 2026-12-27) · Claude Code CHANGELOG 2.1.304 · https://code.claude.com/docs/en/plugin-evals
tags: [skills, skill-md, frontmatter, listing-budget, compaction, plugin-eval, skill-doctor, agent-skills]
status: revised-2026-12-27
revision_note: 전면 개정. "1024자 hard limit·필드 2개·API 베타 헤더 3종·pushy는 사용자 관행" 같은 2026-05 사실을 현행 공식 문서 값(20필드, 항목당 1,536자, 컨텍스트 1% 예산, 5,000/25,000 재첨부, compaction 뒤 listing 재전송)으로 교체했다. 런타임별 차이는 capability-matrix 로 넘겼다. 2026-12-27 감사 반영: listing 1%·1,536자는 기준 버전을 붙여 1회만 남기고 재첨부 한도 수치는 claude-code 링크로 바꿨다(A2#5).
verification_note: Claude Code 스킬 문서 원문(109,767자 전체)과 CHANGELOG 원문을 2026-12-27 직접 대조했다. /skill-doctor 도입 버전은 문서(v2.1.252)와 CHANGELOG(2.1.261)가 달라 확인 필요로 둔다.
---

# Skills: Claude Code 스킬 컴포넌트

## 핵심 한 줄
스킬은 "이름과 설명만 상시 노출하고 본문은 호출 때 한 번 주입되는" 지시 묶음이다. 설계를 가르는 것은 listing 예산(덜 쓰는 스킬부터 description이 빠짐, 항목당 절단)과 compaction 뒤 재첨부 한도다. 현행 수치는 [[claude-code]]에 둔다.

## 1. 수명주기: 언제 무엇이 컨텍스트에 있는가

| 단계 | 컨텍스트에 있는 것 | 근거 |
|---|---|---|
| 세션 시작 | 모든 스킬의 이름. 예산 안에서 `description`+`when_to_use` | skills §Skill descriptions are cut short |
| 호출 | 렌더된 SKILL.md 전체가 메시지 하나로 들어가 이후 턴에도 남는다. 파일을 다시 읽지 않는다 | §Skill content lifecycle |
| 재호출 | 내용이 같으면 "이미 로드됨" 메모만, 인자나 동적 주입 결과가 바뀌면 전문을 다시 붙인다 | 같은 절 |
| auto-compaction 뒤 | 스킬마다 가장 최근 호출의 앞부분을 재첨부하고 합계 상한까지 최근 호출 순으로 채운다(한도 값은 [[claude-code]]). 오래된 스킬은 통째로 빠질 수 있다 | 같은 절 [Official Doc · skills · 2026-12-27] |
| compaction 뒤 listing | 스킬 목록을 다시 보낸다 | CHANGELOG 2.1.304 "Changed compaction to send Claude the skill list again afterwards" |

설계 함의는 세 가지다. 작업 내내 지켜야 할 지시는 일회성 단계가 아니라 상시 문장으로 쓴다. 가장 중요한 지시는 SKILL.md 앞쪽에 둔다. compaction 뒤 스킬이 흐려지면 재호출한다. 공식 문서의 "Claude stops following a skill" 처방도 같은 세 갈래다. 매번 지켜야 하는 규칙은 hook으로 옮기고, 판단형 지침은 작업 전체에 걸리게 다시 쓰고, compaction이 원인이면 다시 호출한다 [R2:D4].

## 2. listing 예산: description이 잘리는 조건

- 예산은 모델 컨텍스트 창에 비례한다(2026-12-27, v2.1.352 기준 1%, 현행은 [[claude-code]]). 넘치면 **가장 적게 호출한 스킬부터** description을 뺀다. 이름은 항상 남는다 [Official Doc · skills · 2026-12-27, V-R2 #10 confirmed].
- 항목 하나의 `description`+`when_to_use` 합계는 예산과 무관하게 항목당 상한에서 잘린다(같은 기준 1,536자). `skillListingMaxDescChars`로 조정한다.
- 예산을 늘리려면 `skillListingBudgetFraction`(예 `0.02`) 또는 `SLASH_COMMAND_TOOL_CHAR_BUDGET`. 덜 중요한 스킬은 `skillOverrides`에서 `"name-only"`로 둔다.
- `/context`의 Skills 행은 v2.1.196부터 예산 적용 뒤 크기를 보여 준다. `/doctor`는 listing 비용 추정과 큰 기여자를 보여 준다.

이전 판의 "description 1024자 hard limit"은 Agent Skills 표준과 업로드 경로의 권장선이다. Claude Code listing의 실제 절단점은 그보다 길다. 상한을 다 채우라는 뜻은 아니다. 스킬이 많을수록 같은 예산 안에서 경합하므로 핵심 용도를 맨 앞에 두는 것이 공식 권고다. 트리거 문구를 어떻게 쓸지는 [[skill-description-tuning]]이 정본이다.

## 3. frontmatter: Claude Code 20필드와 표준 6필드

Claude Code가 인식하는 필드는 20개다 [Official Doc · skills §Frontmatter reference · 2026-12-27].

| 묶음 | 필드 | 메모 |
|---|---|---|
| 식별·트리거 | `name`, `description`, `when_to_use` | `name`은 선택(기본은 디렉터리명). `description`은 권장(없으면 본문 첫 줄) |
| 호출 제어 | `disable-model-invocation`, `user-invocable` | 아래 4절 |
| 인자 | `argument-hint`, `arguments` | `$name` 치환 |
| 권한 | `allowed-tools`, `disallowed-tools` | `allowed-tools`는 호출 뒤 승인 생략. 본문이 이후 턴에 남는 것과 달리 이 부여는 그 지속성에 포함되지 않는다 |
| 실행 환경 | `model`, `effort`, `shell` | `model`은 사용자가 `/name`으로 돌릴 때의 턴 모델 |
| 서브에이전트 실행 | `context`(`fork`), `agent`, `background`(기본 true) | 스킬 `context: fork`는 대화 이력에 접근하지 않는다. 서브에이전트 `fork`와 뜻이 반대다. [[subagent-context-inheritance]] |
| 조건부 활성 | `paths` | rules와 같은 glob 형식. 경계는 [[rules]] |
| 부가 | `hooks`, `metadata`, `license`, `compatibility` | `license`·`compatibility`는 받기만 하고 동작하지 않는다 |

claude.ai 업로드, Skills API, `package_skill.py` 경로는 표준 6필드(`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`)만 받고 나머지는 hard error를 낸다. Claude Code는 모르는 필드를 무시한다. 한 SKILL.md를 여러 경로로 배포한다면 6필드로 제한하는 편이 안전하다. API 업로드의 세부는 [[skills-api-hosted]]에 있다. Codex·Antigravity·Grok Build 등 다른 런타임의 경로, 노출 방식, 필드 차이는 [[capability-matrix]]가 정본이다. 대표적 차이 하나만 적는다. Codex CLI 0.176.0부터 초기 목록에 description을 넣지 않으므로 그 런타임에서는 이름이 트리거 신호가 된다 [R3:C5, V-R3 #10].

## 4. 호출 방식

| 설정 | 사용자 호출 | Claude 자동 호출 | description 상시 노출 |
|---|---|---|---|
| 기본 | 가능 | 가능 | 예 |
| `disable-model-invocation: true` | 가능 | 불가 | 아니오 |
| `user-invocable: false` | 불가 | 가능 | 예 |

- 메시지 맨 앞의 `/name`은 즉시 실행이다. 문장 중간의 `/name`은 실행이 아니라 그 메시지에 한한 허락이다. 부작용이 있는 스킬(배포, 전송)은 `disable-model-invocation: true`가 맞다.
- `disable-model-invocation: true`는 listing 예산을 쓰지 않는다. 수동 전용 스킬을 이쪽으로 돌리면 예산이 풀린다.
- 서브에이전트 `skills` 필드로 선로딩하면 description이 아니라 전문이 시작 시 주입된다.

## 5. 측정과 진단 도구

| 도구 | 하는 일 | 상태 |
|---|---|---|
| `/skill-doctor` | 스킬별 컨텍스트 비용과 사용 빈도, 미사용 스킬 표시 | 공식. 도입 버전은 문서 v2.1.252, CHANGELOG 2.1.261로 상충(확인 필요) [V-R2 #11] |
| `claude plugin eval` | 플러그인 스킬을 플러그인 없는 기준선과 비교. 기본 3회 실행, `tool_used: Skill` grader로 트리거율, 임계 미달 시 exit 1 | 공식, v2.1.269 [R2:D3, V-R2 #12]. 실행 비용이 실제로 과금된다 |
| skill-creator 플러그인 eval | 대화 안에서 스킬 하나를 반복 개선. 자체 `evals/evals.json` | 공식 플러그인. `plugin eval`과 파일 형식 비호환 |
| `/doctor prompt-audit` | 스킬·CLAUDE.md·rules에서 이전 모델용 문구, 없는 파일 참조, 상충을 찾아 diff 제안 | 공식, CHANGELOG 2.1.283 [R2:D2] |

감으로 고친 description은 측정으로 확인한다. 플러그인으로 배포하지 않는 개인 스킬은 `plugin eval` 대상이 아니므로 skill-creator 루프나 사용자 하네스의 비교 실행을 쓴다. 측정 설계는 [[two-instance-skill-authoring]]과 [[skill-description-tuning]]을 본다.

## 6. 신설 vs 보강 판단

- 신설은 트리거가 독립적이고 다른 스킬과 description 공간이 겹치지 않을 때만 정당하다. listing은 경쟁 자원이라 스킬 하나가 늘 때마다 덜 쓰는 스킬의 description이 먼저 빠진다.
- 이전 모델용으로 쓴 처방형 스킬은 최신 모델에서 품질을 떨어뜨릴 수 있다. 공식 Fable 5 가이드는 "기본 성능이 더 낫다면 이전 지시 제거를 고려하라"고 쓴다 [R2:B2, V-R2 #6]. 모델을 바꿀 때마다 기본 성능과 비교한다. 방법은 [[harness-lightening-and-removal]].
- 같은 내용을 CLAUDE.md, rules, 스킬에 중복하지 않는다. 배치 판단은 [[harness-decision-framework]]와 [[skill-vs-hook-vs-claude-md]].

## 언제 이 컴포넌트를 쓰지 않는가
- 매번 예외 없이 지켜야 하는 규칙. 스킬은 모델 재량으로 따르는 지시라 생략될 수 있다. hook이나 deny rule이 맞다([[enforcement-placement-and-promotion]]).
- 특정 파일을 만질 때만 필요한 짧은 관례. 작업 의도가 아니라 경로가 트리거라면 path-scoped rule이 더 싸다([[rules]]).
- 세션마다 반드시 있어야 하는 짧은 정책. 스킬은 호출되지 않으면 본문이 없다. CLAUDE.md가 맞다([[claude-md]]).
- 외부 시스템의 동적 데이터 접근. 절차가 아니라 연결이 필요하면 MCP다([[mcp]]).
- 모델이 이미 기본으로 잘하는 일. 스킬이 없을 때와 비교해 차이가 없으면 listing 비용만 남는다.

## 관련 자료
- [[skill-description-tuning]] · [[description-bloat]] · [[progressive-disclosure]]
- [[skills-api-hosted]] · [[capability-matrix]] · [[claude-code]]
- [[subagent-context-inheritance]] · [[rules]] · [[hooks]] · [[claude-md]]
- [[two-instance-skill-authoring]] · [[harness-lightening-and-removal]] · [[2026-11-claude-code-updates]]

## 출처
- Claude Code Skills, https://code.claude.com/docs/en/skills (원문 .md, 2026-12-27 확인): 수명주기, listing 예산, frontmatter 20필드, 표준 6필드, 호출 제어, /skill-doctor
- Claude Code CHANGELOG 2.1.304, https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2026-12-27 확인): compaction 뒤 listing 재전송
- Test plugins with evals, https://code.claude.com/docs/en/plugin-evals (R2:D3, V-R2 #12 confirmed)
- Prompting Claude Fable 5 §Recommended scaffolding changes (R2:B2, V-R2 #6)
- Codex Build skills (R3:C5, V-R3 #10)
- 연구 기록: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/R2-anthropic.md, V-R2.md, R3-openai-cross.md
