---
name: claude-code
topic: Claude Code 런타임 프로파일(v2.1.352 기준): 스킬 listing 예산, frontmatter, hook 35종, 서브에이전트 한도·fork, compaction, 메모리 지위, 진단 도구
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/skills · https://code.claude.com/docs/en/sub-agents · https://code.claude.com/docs/en/hooks · https://code.claude.com/docs/en/memory · CHANGELOG
tags: [claude-code, runtime, skills, listing-budget, hooks, subagents, fork, compaction, memory, doctor, plugin-eval]
status: active
verification_note: skills·sub-agents·hooks·memory 문서(.md)와 CHANGELOG 원문을 2026-12-27에 직접 받아 대조했다. 로컬 설치본은 v2.1.352이므로 v2.1.353 이상 항목은 문서상 존재 확인이다. /doctor prompt-audit·/skill-doctor·claude plugin eval은 실행하지 않았다.
revision_note: 2026-12-27 감사 반영: memory 문서 'Claude ignores the end' 절을 원문으로 재확인해 on-demand 절단 한도를 확정했다(200K 40,000자, 1M은 Opus·Sonnet 4.6 200,000자·이후 모델 150,000자, v2.1.309 이상). 시작 로드 40,000자는 경고뿐임을 분리했다(A2#6).
---

# Claude Code 런타임 프로파일

## 핵심 한 줄
v2.1.352 기준으로 스킬 description은 컨텍스트의 1% 예산 안에서 덜 쓰는 스킬부터 빠지고, 항목당 1,536자에서 잘린다. 서브에이전트는 기본 3층 중첩·동시 64개이며 fork 모드가 기본으로 켜져 있다. MEMORY.md는 v2.1.348부터 "반드시 따를 지시"로 제시되지 않는다.

## 기준 버전과 확인 범위
- 로컬 설치본 v2.1.352. 문서와 CHANGELOG는 v2.1.358(2026-12-24 게시)까지 봤다 [R2 수집 범위].
- 주간 whats-new는 Week 37 이후 발행되지 않는다. 변경 추적은 CHANGELOG로 한다 [R2:D21].

## 지시 파일 로딩
- CLAUDE.md 계층을 시작 시 로드한다. 파일당 200줄 이하 권장. 4MiB를 넘는 파일은 건너뛴다.
- **시작 로드 파일(CLAUDE.md·rules·`@path` import)은 잘리지 않고 경고만 뜬다.** 200K 창 기준 파일당 40,000자부터 `/status` 경고, 그보다 작아도 합계 한도를 넘으면 별도 경고 [직접 확인 · memory §My CLAUDE.md is too large · 2026-12-27].
- **on-demand 파일은 실제로 잘린다(v2.1.309 이상).** 대상은 시작 디렉터리 하위의 `CLAUDE.md`·`CLAUDE.local.md`와 그 `@path` import, 하위 `.claude/rules/`, 프로젝트·사용자 path-scoped rules다. 파일당 한도는 다음과 같다. 넘으면 앞부분만 받고 나머지는 Read로 읽으라는 메모가 붙는다 [직접 확인 · memory §Claude ignores the end of my subdirectory CLAUDE.md · 2026-12-27, R2:D13].

| 컨텍스트 창 | on-demand 파일당 절단 한도 |
|---|---|
| 200K | 40,000자 |
| 1M, Opus 4.6·Sonnet 4.6 | 200,000자 |
| 1M, 그 이후 모델 | 150,000자 |

- **AGENTS.md 직접 읽기는 v2.1.277 이상.** 작업 디렉터리와 상위에 `CLAUDE.md`·`.claude/CLAUDE.md`·`CLAUDE.local.md`가 없을 때만 AGENTS.md를 읽는다. `~/.claude/CLAUDE.md`는 이 판정에 세지 않는다. 둘 다 읽으려면 Project instructions 설정을 `claude-md-and-agents-md`로 둔다. `AGENTS.local.md`, `AGENTS.override.md`, `.agents/` 아래는 읽지 않는다. Bedrock·텔레메트리 off 세션은 v2.1.281 이상이 필요했다 [직접 확인 · memory 문서 · 2026-12-27, R3:X19, V-R3#15].
- compaction 뒤 루트 CLAUDE.md·unscoped rules·auto memory는 디스크에서 다시 읽고, path-scoped rules와 하위 CLAUDE.md는 필요할 때 다시 읽는다 [R2:D13].

## 메모리
- auto memory는 `MEMORY.md`의 앞 200줄 또는 25KB 중 먼저 닿는 쪽까지 로드한다. 주제 파일은 필요할 때 읽는다 [직접 확인 · memory 문서].
- **v2.1.348: "MEMORY.md is no longer presented to Claude as instructions it must follow exactly; put strict rules in CLAUDE.md"** [직접 확인 · CHANGELOG, V-R2#14]. 메모리에 둔 강제 규칙은 런타임 차원에서 약해졌다.
- v2.1.354부터 한도 초과 시 시작 경고와 `/status` 줄(로컬 미확인) [CHANGELOG].

## 스킬
- **listing 예산.** 모든 스킬 이름은 항상 들어가지만 description은 컨텍스트 창의 1% 예산에 맞춰 잘리고, 넘치면 가장 적게 호출한 스킬부터 description이 빠진다. 예산은 `skillListingBudgetFraction`이나 `SLASH_COMMAND_TOOL_CHAR_BUDGET`으로 조정, 저우선 스킬은 `skillOverrides`에서 `"name-only"` [직접 확인 · skills §Skill descriptions are cut short, R2:D1, V-R2#10].
- **항목당 상한.** `description`과 `when_to_use`를 합쳐 1,536자에서 잘린다. `skillListingMaxDescChars`로 조정 [직접 확인].
- **frontmatter 20종.** `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility`. 모르는 필드는 오류 없이 무시한다. claude.ai 업로드·Skills API·`package_skill.py` 경로는 Agent Skills 스펙 6필드(`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`)만 허용하고 다른 필드가 있으면 hard error다 [직접 확인 · skills §Frontmatter reference, R1a:C3].
- **수명주기.** 호출하면 렌더된 SKILL.md가 한 메시지로 들어가고 이후 다시 읽지 않는다. auto-compaction 뒤 스킬마다 가장 최근 호출의 앞 5,000토큰, 합계 25,000토큰까지 최근 호출 순으로 다시 붙인다. compaction 뒤 스킬 listing 재전송(v2.1.304) [R2:D4, R1a:C2].
- 그 밖: MCP 서버 제공 스킬 beta(v2.1.332), 프로젝트·플러그인 스킬 frontmatter 64KB 초과 시 미로드(v2.1.340), 서브에이전트 `skills` 선로딩 최대 32개(v2.1.295) [R2:D5].

## hooks
- **이벤트 35종.** SessionStart, Setup, InstructionsLoaded, UserPromptSubmit, UserPromptExpansion, PreSkillShellCommand, MessageDisplay, PreToolUse, PermissionRequest, PostToolUse, PostToolUseFailure, PostToolBatch, PermissionDenied, Notification, SubagentStart, SubagentStop, TaskCreated, TaskCompleted, Stop, StopFailure, Interrupt, TeammateIdle, ConfigChange, CwdChanged, DirectoryAdded, FileChanged, WorktreeCreate, WorktreeRemove, PreCompact, PostCompact, PreModelSwitch, PostModelSwitch, SessionEnd, Elicitation, ElicitationResult [직접 확인 · hooks 문서 목차 · 2026-12-27, R2:D11].
- 2026-08 이후 추가: PreModelSwitch·PostModelSwitch(v2.1.251), PreSkillShellCommand(v2.1.332), Interrupt(v2.1.335). 도구·권한·Stop hook 입력에 `model`·`context_window_size`(v2.1.345) [R2:D11].
- Stop hook이 도구 호출 없이 8회 연속 block하면 무시된다(`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`). `/goal`은 세션 범위 prompt 기반 Stop hook의 래퍼이며 판정자는 대화에 드러난 것만 본다 [R2:D10].
- 핸들러 종류는 [[hook-handler-types]], 이벤트별 설계는 [[hooks]].

## 서브에이전트·병렬
- **중첩 기본 3층.** 메인 대화 아래 세 층까지. 한도에 닿은 서브에이전트에는 `Agent` 도구를 주지 않는다. `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`로 조정 [직접 확인 · sub-agents 문서]. 2026-06 다이제스트의 "5단계"는 현행이 아니다.
- **동시 실행 기본 64**, 메모리 4GB 이하 32. v2.1.349에서 20에서 64로 바뀌었다. workflow 에이전트와 agent team 팀원은 이 한도에 넣지 않고, ultracode 세션은 면제 [직접 확인 · CHANGELOG, R2:D6, V-R2#13].
- **fork.** fork는 지금까지의 대화 전체, 시스템 프롬프트, 도구, 모델을 물려받고 최종 결과만 부모로 돌아온다. fork 모드는 기본으로 켜져 있어 Claude가 스스로 fork를 시작할 수 있다. 끄려면 `CLAUDE_CODE_FORK_SUBAGENT=0`. 사용자는 `/subtask`로 직접 fork한다 [직접 확인 · sub-agents §Fork the current conversation].
- **non-fork 시작 컨텍스트.** 새 컨텍스트에서 시작하지만 CLAUDE.md 전 계층(`~/.claude/CLAUDE.md`, rules, `CLAUDE.local.md`, 로드된 AGENTS.md 포함), git status, 선로딩 스킬을 받는다. 내장 Explore·Plan·web-fetch는 CLAUDE.md를 건너뛴다. `omitClaudeMd: true`(v2.1.271 이상)로 사용자·프로젝트·로컬 CLAUDE.md를 뺄 수 있다. 출력 스타일은 fork 외에는 전달되지 않는다 [직접 확인, R2:D7]. 상속 비용 판단은 [[subagent-context-inheritance]].
- Agent Teams는 여전히 experimental, 기본 비활성 [R2:D8]. Dynamic workflows는 동시 16(조정 가능), 런당 `agent()` 1,000회 한도 [R2:D9].

## 컨텍스트·compaction·effort
- auto-compact 기본 창이 대부분의 1M 모델에서 약 400K(v2.1.334, 롤아웃 중) [직접 확인 · CHANGELOG, R2:D14]. 1M이면 compaction이 거의 안 일어난다는 전제는 맞지 않다.
- idle compaction(v2.1.299), compaction 뒤 업로드·저장된 도구 결과 미재첨부(v2.1.333), 최근 수정 파일 경로 최대 5개 전달(v2.1.345) [R2:D14].
- effort: `/effort`, `ultracode`(작업마다 dynamic workflow를 계획, 비용 급증 경고), `maxEffortLevel`, managed `lockedEffortLevel`(v2.1.340), hook에서 `$CLAUDE_EFFORT` [R2:C5·C6]. Opus 5.6·Sonnet 5.6은 5.5에 저장한 effort·auto-compact 창을 이어받지 않는다(v2.1.354) [R2:C6].
- Todo·Task 도구는 Opus 4.7·Sonnet 4.6·Haiku 4.5 이하에서만 기본 제공한다. `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`로 복구 [R2:D16]. 모델에 따라 런타임 부품이 빠지는 사례다.

## 권한·샌드박스
- auto mode는 Pro·Max·Team 신규 세션 기본. 2027-02-16부터 v2.1.345 이상과 server-side classifier review가 필요하다. deny rule에 걸린 호출은 classifier가 보지도 않는다 [R2:D17·D18].
- 신규 키: `sandbox.filesystem.ask`(v2.1.354), `sandbox.network.allowLocalPorts`(v2.1.352), MCP 도구 단일 파라미터 deny/ask 규칙(v2.1.352), `permissions.denyInsteadOfPrompting`(v2.1.319) [R2:D18].

## 측정·진단 도구
| 도구 | 하는 일 | 버전 |
|---|---|---|
| `/doctor` | 설치 상태, 미사용 스킬·MCP·플러그인과 컨텍스트 비용, 코드에서 도출 가능한 CLAUDE.md 내용, 권한 제안 | 현행 [직접 확인] |
| `/doctor prompt-audit` | CLAUDE.md·스킬·설정에서 이전 모델용 지시, 없는 파일·명령 참조, 서로 모순되는 파일을 찾는다. 적용 전 변경 없음 | v2.1.283 이상 [직접 확인, V-R2#11] |
| `/skill-doctor` | 스킬별 컨텍스트 비용과 사용 빈도, 한 번도 호출 안 된 스킬 표시 | docs는 v2.1.252, CHANGELOG의 "Added" 줄은 2.1.261 절. 확인 필요 [V-R2#11] |
| `claude plugin eval` | 케이스당 기본 3회, with/without 플러그인 비교, 임계 미달이면 exit 1. Δ는 exit code에 영향 없음 | v2.1.269 [V-R2#12] |
| `/claude-api prompt-audit`·`harness-audit`·`preserved-thinking-migration` | API 코드 쪽 이전 모델용 지시·하네스 코드(루프 한도, 서브에이전트, 컨텍스트 관리)·이전 턴 편집 점검 | v2.1.221 / v2.1.335 / v2.1.282 [직접 확인 · skills 번들 표] |
| `--safe-mode`, `--restricted` | 커스터마이징 전부 끄기 / 실행 도구와 설정 없이 기동 | 2026-06·11 다이제스트 기록 |

## 이식성 주의
- Claude Code는 `.agents/skills`를 읽지 않는다. 교차 런타임 전역 경로 `~/.agents/skills`에 둔 스킬은 Claude Code에 도달하지 않는다 [V-R3#15].
- 다른 런타임이 `.claude/settings.json`의 hooks와 `.claude/skills`를 기본으로 읽는다. Claude Code 전용 가드 hook이 다른 런타임에서 실행될 수 있다 [[other-runtimes]].

## 기존 코퍼스 정정
| 기존 서술 | 현행 | 근거 |
|---|---|---|
| 중첩 서브에이전트 5단계 캡 | 기본 3층 | sub-agents 문서 |
| 동시 실행 20 캡 | 64(4GB 이하 32), v2.1.349 | CHANGELOG |
| hook 약 29개 | 35종 | hooks 문서 |
| description 1,024자 hard limit | Claude Code listing은 1,536자 절단. 1,024는 API·스펙 경로 맥락 | skills 문서, R1a:K8 |
| 1M이면 compaction 필요성 감소 | auto-compact 기본 약 400K | CHANGELOG 2.1.334 |
| "서브에이전트 = 깨끗한 컨텍스트" | non-fork도 CLAUDE.md 전 계층 상속, fork는 대화 전체 상속 | sub-agents 문서 |
| on-demand 절단은 1M 창 150,000자만(이 문서 이전 판) | 200K 창 40,000자도 절단, 1M은 4.6 세대 200,000자·이후 150,000자 | memory 문서 2026-12-27 재확인 |

## 관련 자료
- [[capability-matrix]] — 다른 런타임과 비교
- [[subagent-context-inheritance]] · [[skills]] · [[hooks]] · [[memory]] — 컴포넌트별 설계
- [[claude-fable-5-2]] · [[claude-opus-sonnet-5-6]] — 이 런타임에서 도는 모델의 행동
- [[2026-11-claude-code-updates]] — 시점 기록(historical)

## 출처
- https://code.claude.com/docs/en/skills.md, sub-agents.md, hooks.md, memory.md (2026-12-27, 원문 .md)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2026-12-27, 원문. 2.1.334·2.1.348·2.1.349·2.1.261 절 직접 확인)
- 연구 claim: R2:C5·C6·D1·D4·D5·D6·D7·D8·D9·D10·D11·D13·D14·D16·D17·D18·D21, R3:X19, R1a:C2·C3, 검증 V-R2#10·#11·#12·#13·#14, V-R3#15
