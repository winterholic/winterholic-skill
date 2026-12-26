---
name: subagent-context-inheritance
topic: 서브에이전트가 실제로 무엇을 물려받는가 — fork / non-fork 상속 표, 중첩·동시성 한도, 런타임 비교
category: 02-components
added: 2026-08-25
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/sub-agents · https://code.claude.com/docs/en/skills §Run skills in a subagent (원문 .md 직접 수신, 2026-12-27) · Claude Code CHANGELOG 2.1.349
tags: [subagents, context, fork, isolation, omitClaudeMd, concurrency, compaction, runtime-comparison]
status: revised-2026-12-27
revision_note: 동시 실행 기본값을 20에서 64(4GB 이하 32, v2.1.349)로 고쳤다. omitClaudeMd(v2.1.271), AGENTS.md 상속, web-fetch 에이전트 예외, fork 모드 전 표면 기본 on(v2.1.302), 커스텀 서브에이전트 background 기본값, 워크플로·팀원 한도 제외를 추가했다. 다른 런타임의 상속 기본값 비교 절을 넣었다. 2026-12-27 감사 반영: 중첩·동시 한도 표에서 기본값 수치를 빼고 동작만 남겨 claude-code로 링크했다(A2#5).
---

# 서브에이전트 컨텍스트 상속

## 핵심 한 줄
"서브에이전트 = 깨끗한 컨텍스트"는 절반만 맞다. non-fork 서브에이전트도 CLAUDE.md 전 계층·git status·선로딩 스킬을 받고, fork는 대화 전체와 prompt cache까지 받는다.

> 이 문서는 무엇이 실제로 넘어가는가의 확정 표다. 언제 나눌지와 어떤 형태를 쓸지는 [[subagents]]가 다룬다.

## non-fork 서브에이전트

**초기 컨텍스트에 들어가는 것** [Official Doc · sub-agents §What loads at startup · 2026-12-27]
- **시스템 프롬프트**: 그 에이전트 자신의 프롬프트와 환경 정보. Claude Code 메인 시스템 프롬프트가 아니다.
- **태스크 메시지**: Claude가 쓴 위임 프롬프트.
- **CLAUDE.md 전 계층**: `~/.claude/CLAUDE.md`, 프로젝트 rules, `CLAUDE.local.md`, managed policy, 프로젝트 지시로 로드된 `AGENTS.md`까지 메인이 로드하는 것 전부.
- **git status**: 서브에이전트 시작 시점의 스냅샷. 자체 worktree에서 돌면 그 worktree의 브랜치·상태. git 밖이거나 `includeGitInstructions`로 끄면 없다.
- **선로딩 스킬**: `skills` 필드에 적은 스킬의 전문. 내장 에이전트는 선로딩하지 않는다.
- **형제 로스터**: `SendMessage` 도구가 있고 이름 붙은 다른 에이전트가 있을 때만, 시작 시점 스냅샷으로.

**들어가지 않는 것**
- 대화 이력, 이미 호출한 스킬, Claude가 이미 읽은 파일.
- output style. 메인의 auto memory(서브에이전트는 `memory` 필드로 자체 메모리를 가질 수 있다).
- 부모의 컨텍스트 창 크기. 창 크기는 서브에이전트 자신의 모델이 정한다. 작은 창의 모델에 위임하면 그 서브에이전트는 작은 창을 받는다.

**예외와 조절 수단**
- 내장 Explore, Plan, `web-fetch` 에이전트는 CLAUDE.md를 건너뛴다. Explore와 Plan은 git status도 건너뛴다.
- `omitClaudeMd: true`(v2.1.271+)를 준 커스텀 서브에이전트는 사용자·프로젝트·로컬 CLAUDE.md 없이 시작한다. managed policy 파일은 여전히 로드된다. 이런 에이전트도 하위 디렉터리 파일을 만지면 그 디렉터리의 CLAUDE.md와 path-scoped rules는 on-demand로 로드된다.
- 공식 문서의 권고: 결과를 읽는 메인에는 CLAUDE.md가 있으므로 대부분의 규칙은 서브에이전트까지 갈 필요가 없다. 꼭 닿아야 하는 규칙은 위임 프롬프트에 다시 적는다.

### 이것이 뒤집는 통념
"서브에이전트를 쓰면 CLAUDE.md 부담에서 벗어난다"는 틀렸다. CLAUDE.md는 서브에이전트마다 복제되므로, 길수록 서브에이전트를 띄울 때마다 그 비용이 곱해진다. 서브에이전트를 많이 쓰는 하네스일수록 CLAUDE.md 다이어트나 `omitClaudeMd`의 이득이 커진다. 크기 기준은 [[claude-md]], 비용 실측은 [[harness-cost-measurement]].

## `fork`는 두 곳에서 반대 뜻이다

| | 상속 |
|---|---|
| **스킬 frontmatter `context: fork`** | 대화 이력에 접근하지 않는다. `agent` 필드의 에이전트 타입이 SKILL.md를 프롬프트로 받고, CLAUDE.md는 그 에이전트의 시작 규칙대로 받는다 |
| **서브에이전트 fork(`/subtask`, Agent 도구의 fork)** | 지금까지의 대화 전체를 상속한다 |

공식 스킬 문서도 이름과 달리 `context: fork`는 대화의 fork가 아니라고 적는다. 이 코퍼스에서 `fork`를 쓸 때는 어느 쪽인지 밝힌다.

스킬 `context: fork` 쪽 추가 사실: `background` 기본값이 true다. 백그라운드로 돈 스킬은 좁은 툴셋으로 돌고, 편집이 세션 checkpoint 밖에서 일어나 `/rewind`로 되돌릴 수 없다. git으로 복구한다. 태스크 없이 지침만 있는 스킬에 `context: fork`를 걸면 실행할 프롬프트가 없어 의미 있는 결과가 나오지 않는다 [Official Doc · skills §Run skills in a subagent · 2026-12-27].

## fork 서브에이전트

**물려받는 것**: 대화 이력 전체, 메인과 같은 시스템 프롬프트·도구·모델, 메인과 공유하는 prompt cache. 첫 요청이 부모 캐시를 재사용하므로 같은 컨텍스트가 필요한 작업에서는 fresh 서브에이전트보다 싸다.

**격리되는 것**: fork의 도구 호출은 메인 대화에 남지 않고 최종 결과만 돌아온다. Agent 도구로 띄울 때 `isolation: "worktree"`를 주면 편집이 별도 worktree에 쓰인다. fork는 다시 fork를 만들 수 없다.

> 요약: fork는 입력 격리를 버리고 출력 격리를 유지한다.

**제어**: fork 모드는 v2.1.302부터 기본 on이다(대화형 터미널은 v2.1.232부터). `"Agent(fork)"`를 deny에 넣으면 fork만 막고, `CLAUDE_CODE_FORK_SUBAGENT=0`이면 fork 모드를 끈다. fork 모드가 켜진 대화형 세션에서는 Claude가 `web-fetch` 외 서브에이전트를 기다릴 수 없다. 메인에서 띄운 커스텀 서브에이전트는 기본 background로 시작한다 [Official Doc · sub-agents §Fork / §Run subagents in foreground or background · 2026-12-27].

### 선택 기준
- **컨텍스트를 새로 시작하고 싶다**: non-fork. 단 CLAUDE.md와 git status는 여전히 온다. 그것까지 빼려면 `omitClaudeMd`.
- **맥락을 다시 설명하기 싫고 중간 산출물만 감추고 싶다**: fork. 캐시 재사용으로 싸다.
- **오염 차단이 목적**: fork는 답이 아니다. 부모 대화를 통째로 들고 간다.

## 중첩과 동시성

현행 기본값(깊이, 동시 수)은 [[claude-code]]가 정본이다. 이 표는 한도의 동작만 적는다.

| 항목 | 동작 | 근거 |
|---|---|---|
| 중첩 깊이 | `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`로 조정, 1이면 중첩 off. 한계에서 fork 외 모든 서브에이전트의 `Agent` 도구를 회수, fork는 도구를 갖되 에러 반환 | sub-agents §Let subagents spawn |
| 동시 실행 | `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`로 조정. 메모리 4GB 이하 머신은 기본값이 낮다. v2.1.349에서 기본값이 올랐다 | sub-agents §Concurrent subagent limit, CHANGELOG 2.1.349 [R2:D6, V-R2 #13] |
| 한도 예외 | `/subtask` fork와 재개된 서브에이전트는 한도에 세지만 막히지 않는다. ultracode 세션은 면제. 워크플로 에이전트와 agent team 팀원은 세지 않는다 | 같은 절 |

대화형 터미널에서는 최상위 서브에이전트의 요약만 메인으로 올라온다. `claude -p`와 Agent SDK에서는 background 중첩 서브에이전트가 부모보다 오래 살면 메인 대화에 직접 보고한다.

## 결과 반환과 실패 모드
- **foreground**: 동기 반환. API 에러 시 텍스트 출력이 있으면 끊겼다는 표시와 함께 부분 출력을, 출력이 없거나 도구 호출뿐이면 `Agent terminated early due to an API error`를 돌려준다.
- **background**: 실패로 표시되고, 끝날 때 API 에러와 마지막 출력을 담은 메시지가 온다.
- **fallback 모델 체인**이 설정돼 있으면 모델 불가 같은 실패에서 체인의 다음 모델로 바꿔 계속한다. 보고서 첫 줄에 전환 표시가 붙는다.
- **재개**: 완료된 서브에이전트는 `SendMessage`의 `to`에 ID나 이름을 주어 전체 이력을 유지한 채 이어 간다. agent teams를 켤 필요는 없다. Explore와 Plan은 재개용 ID 없이 끝날 수 있으므로 이어 갈 작업은 general-purpose나 커스텀 에이전트로 한다.

> 이전 라운드에서 수집 에이전트 하나가 `StructuredOutput retry cap (5) exceeded`로 죽어 한 각도가 통째로 비었다. 멀티에이전트 하네스는 에이전트 사망을 정상 경로로 처리해야 한다. 실패 조각을 걸러 내고 생존 수를 보고한다.

## 트랜스크립트와 compaction
- 서브에이전트 트랜스크립트는 메인과 별도 파일(`~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`)이다. 메인이 compaction돼도 영향받지 않는다.
- 서브에이전트도 자기 컨텍스트가 auto-compact 창에 다가가면 자동 compaction된다. `autoCompactWindow` 필드(v2.1.296+)로 한 서브에이전트만 더 일찍 압축할 수 있다.
- `cleanupPeriodDays`(기본 30일) 뒤 삭제된다.

서브에이전트 경계는 compaction 경계이기도 하다. "무엇을 어디서 잃는가"를 볼 때 두 층을 따로 본다([[context-reset-vs-compaction]]).

## 다른 런타임의 상속 기본값
같은 "서브에이전트"라도 지시 파일 상속 기본값이 다르다. 상세 비교는 [[capability-matrix]]가 정본이다.

| 런타임 | 대화 이력 | 지시 파일 | 근거 |
|---|---|---|---|
| Claude Code non-fork | 안 받음 | CLAUDE.md 전 계층 받음 | 위 |
| GitHub Copilot CLI 커스텀 서브에이전트 | 안 받음 | 저장소 지시를 기본으로 넣지 않음 | R3:X16 |
| Antigravity | 안 받음(clean slate) | 권한·샌드박스 정책은 상속 | [[antigravity-subagents-mcp-permissions]] |
| Codex | 확인 필요 | 미설정 시 부모의 모델·reasoning effort, 샌드박스·승인 설정 상속 | R3:C9 |

## 언제 이 컴포넌트를 쓰지 않는가
상속 규칙을 이유로 서브에이전트를 고르지 않는다.
- 격리가 목적인데 CLAUDE.md까지 비워야 한다면 `omitClaudeMd`나 별도 세션을 쓴다. 일반 non-fork로는 비워지지 않는다.
- 대화 맥락이 필요한 작업에 스킬 `context: fork`를 쓰지 않는다. 대화 이력을 받지 못한다.
- 이 표는 Claude Code 한정이다. 다른 런타임에 그대로 옮기지 않는다.
나눌지 말지 자체의 판단은 [[subagents]]를 따른다.

## 관련 자료
- [[subagents]]: 언제 나누고 어떤 형태를 쓰는가
- [[claude-md]] · [[harness-cost-measurement]] · [[context-reset-vs-compaction]]
- [[capability-matrix]] · [[claude-code]] · [[antigravity-subagents-mcp-permissions]]
- [[2026-07-08-claude-code-updates]]: fork 대화형 기본 활성화(v2.1.232)의 changelog 맥락

## 출처
- Create custom subagents, https://code.claude.com/docs/en/sub-agents (원문 .md, 2026-12-27 확인)
- Skills §Run skills in a subagent, https://code.claude.com/docs/en/skills (원문 .md, 2026-12-27 확인)
- Claude Code CHANGELOG 2.1.349 동시 서브에이전트 기본값 변경 (2026-12-27 확인, 값은 [[claude-code]])
- R2:D6, D7 · V-R2 #13 · R3:X16, C9: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/
