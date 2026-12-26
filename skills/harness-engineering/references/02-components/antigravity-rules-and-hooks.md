---
name: antigravity-rules-and-hooks
topic: Antigravity Rules & Hooks — 누적 로딩 규칙, flat 스캔, 훅 이벤트별 camelCase 입출력 계약 해설(현행 수치는 antigravity 프로파일)
category: 02-components
added: 2026-10-16
last_verified: 2026-12-27
volatility: runtime
source: https://antigravity.google/docs/rules/ · https://antigravity.google/docs/hooks/ (HTML 원문 2026-12-27 재수신) · 로컬 agy-customizations 내장 문서(2026-10-16) · Codex AGENTS.md 문서(R3:C2)
tags: [antigravity, rules, hooks, lifecycle, cumulative-rules, silent-failures, camelCase]
status: revised-2026-12-27
revision_note: 하네스 비교표의 Codex 행(nearest-wins 단일 적용, `.codex/rules/*.md` 지시 폴더)을 공식 문서 기준(루트에서 CWD까지 누적 연결, Codex rules는 Starlark 명령 규칙)으로 정정하고, Claude Code 행에 user·project rules가 서로 덮어쓰지 않는다는 사실을 넣었다. PreToolUse decision 6종, PostToolUse `result`·`overwriteResult`, Stop `continuationActive`, Agent Plugins 1.1.0 이식형 hooks 형식을 현행 웹 문서로 반영하고 웹-로컬 불일치 표기를 정리했다. 2026-12-27 감사 반영: rules 파일당 한도·합계 예산·hook 이벤트 수를 antigravity 요약표 링크로 바꾸고 해설만 남겼다(A2#7).
verification_note: rules·hooks 웹 문서는 2026-12-27 HTML 원문으로 재대조했다(flat 스캔, 무경고 폐기, 24KB·20,000토큰, decision 6종, overwriteResult, continuationActive). 로컬 agy 내장 문서와의 대조, Stop terminationReason 열거형 전체는 2026-10-16 관측 그대로다.
---

# Antigravity Rules & Hooks — 지침 주입과 결정론적 라이프사이클 제어

## 핵심 한 줄
Rules는 상위~하위 디렉터리 누적 로드 및 1단계 flat 스캔 기반 컨텍스트 주입이며, Hooks는 라이프사이클 이벤트에서 camelCase JSON 계약으로 동기 실행(`type: "command"`)되어 도구 차단·인자 재작성·종료 방지를 강제하는 결정론적 제어기다.

## 본문
> 파일당 한도, 합계 예산, hook 이벤트 수 같은 현행 값의 정본은 [[antigravity]] 요약표다. 이 문서는 동작과 설계 함의를 해설한다.


### 1. Rules 아키텍처 및 저장 위치

Antigravity에서 규칙(Rules)은 에이전트가 특정 디렉터리 또는 전체 워크스페이스에서 작업을 수행할 때 따라야 하는 영구적인 코딩 표준, 아키텍처 제약, 보안 가이드라인이다.

#### 저장 위치 및 스코프
규칙은 시스템 전역(Global), 워크스페이스(Workspace), 디렉터리(Directory) 수준에서 로드된다:
- **디렉터리 기반 규칙 (`AGENTS.md` / `GEMINI.md`)**:
  - 프로젝트 내 임의 디렉터리에 직접 위치.
  - 작업 디렉터리(CWD)에서 레포지토리 루트까지 상향 탐색(walk-up)하여 자동 로드.
  - 해당 디렉터리와 모든 하위 디렉터리에 적용.
- **규칙 전용 디렉터리 (`.agents/rules/*.md`)**:
  - 워크스페이스 루트의 `.agents/rules/*.md` (레거시 `.agent/rules/*.md` 호환).
  - 글로벌: `~/.gemini/config/rules/*.md` (CLI는 `~/.gemini/antigravity-cli/rules/*.md` 포함).
  - 글로벌 마크다운: `~/.gemini/{AGENTS,GEMINI}.md`, `~/.gemini/config/{AGENTS,GEMINI}.md`.
  - 플러그인: `plugins/<name>/rules/` (보통 `rules/AGENTS.md` 권장).

#### 누적 로딩(Cumulative Loading)과 우선순위
- **누적 병합**: Antigravity는 상위 디렉터리부터 하위 디렉터리, 글로벌까지 발견된 모든 규칙을 단일 프롬프트로 병합(combine)한다.
- **충돌 해결**: 지침이 상충할 경우 **더 구체적인 디렉터리(하위 디렉터리) 규칙이 상위 규칙보다 우선**한다 (`spec_verified`).
- **중복 제거(Deduplication)**: 여러 경로를 통해 동일 파일이 발견되더라도, 해석된 실제 파일 경로(resolved file path) 기준으로 대화당 한 번만 적용된다 (`local_observed`).

#### 하네스별 규칙 로딩 방식 비교
[2026-12-27 정정] 다른 런타임 열은 각 공식 문서 기준이다. 전체 비교는 [[capability-matrix]]가 정본이다.

| 비교 항목 | Antigravity (`agy`) | Claude Code | OpenAI Codex |
|---|---|---|---|
| **기본 지시 파일** | `AGENTS.md`, `GEMINI.md` | `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`. CLAUDE.md가 없으면 `AGENTS.md`(v2.1.277+) | `AGENTS.md`(디렉터리마다 `AGENTS.override.md` 우선) |
| **규칙 폴더** | `.agents/rules/*.md` | `.claude/rules/*.md` | 지시용 규칙 폴더 없음. Codex "Rules"는 샌드박스 밖 명령을 제어하는 Starlark `prefix_rule`(실험 기능) |
| **로딩 방식** | 누적 병합, 구체 디렉터리 우선 | 계층 전부 로드. 상충 시 임의 선택 가능. user rules와 project rules는 서로 덮어쓰지 않음 | 전역 하나, 루트에서 CWD까지 디렉터리당 최대 1파일을 이어 붙임. 가까운 파일이 뒤에 와서 앞선 지침을 덮음. 32KiB에서 중단 |
| **폴더 스캔** | 1단계 flat | 재귀 | 해당 없음 |
| **Frontmatter** | `rules/*.md`는 `trigger` 필수, `AGENTS.md`는 선택 | `paths`만 읽음(없으면 상시) | 없음 |

이전 판의 "Codex nearest-wins(가장 가까운 상위 하나만)"와 "`.codex/rules/*.md`"는 틀렸다 [R3:C2, C12, V-R3 #9].

---

### 2. Rules 트리거 형식과 조용한 실패 2대 함정 (Silent Discards)

#### Frontmatter 트리거 스키마
독립형 `AGENTS.md` / `GEMINI.md`는 frontmatter가 필요 없고 상시 활성화(`always_on`)된다. `description`(없으면 `summary`)만 있는 frontmatter를 선택적으로 둘 수 있으며, rules 예산 초과로 강등될 때 요약으로 쓰인다(2026-12-27 확인). 반면 `.agents/rules/*.md` 파일은 **반드시 YAML frontmatter**를 가져야 한다:

```markdown
---
trigger: model_decision
description: Next.js App Router API 라우트 작성 시 필수 검증 규칙
globs: "src/app/api/**/*.ts"
---
# Next.js API Standards
...
```

- **`trigger` 지원 값 (4종)**:
  - `always_on`: 세션 시작 시 항상 로드.
  - `model_decision`: 모델이 상황에 따라 로드 여부를 능동 판단. **`description` 필드 필수**.
  - `glob`: 특정 파일 작업 시 로드. **`globs` (또는 `glob`) 필드 필수** (쉼표 구분 문자열 또는 리스트, `*` 시작 시 따옴표 필수).
  - `manual`: 사용자 또는 슬래시 명령이 명시적으로 호출할 때만 활성화.

#### ⚠️ 조용한 실패 2대 함정 (Silent Discard Pitfalls)

1. **Frontmatter 누락 및 camelCase 오류 시 무경고 폐기**:
   - `.agents/rules/*.md` 파일에서 frontmatter가 누락되었거나 인식할 수 없는 trigger 값(예: camelCase `alwaysOn`, `modelDecision`)이면 **Antigravity는 에러나 경고 없이 해당 규칙 파일을 조용히 버린다** (`spec_verified`, 2026-12-27 재확인). Claude Code식 `paths:`만 있는 파일은 `trigger`가 없으므로 같은 결과가 된다(추론).
   - 반대로 `AGENTS.md`·`GEMINI.md`의 frontmatter는 선택이고, 없거나 깨져도 내용은 그대로 적용된다(fail open).
2. **1단계 Flat Directory Scan 함정**:
   - Antigravity는 `.agents/rules/` 바로 아래의 직속 `.md` 파일만 탐색한다.
   - `.agents/rules/frontend/react.md`처럼 서브디렉터리에 중첩된 파일은 **완전히 무시**된다.
   - 서브디렉터리 규칙을 사용하려면 `.agents/rules.json`에 `entries` 또는 `inherits`로 명시 등록해야 한다.

---

### 3. 파일 인클루드 문법 및 컨텍스트 예산 상한

#### 인클루드 문법: `@[label](path)` vs `@filename`
- **`@[label](path)` (인라인 본문 치환)**:
  - 참조된 파일의 내용이 frontmatter 제거 후 해당 위치에 직접 텍스트로 인라인 확장된다.
  - 확장된 전체 텍스트가 단일 파일 크기 상한 계산에 포함된다.
- **`@filename` (경로 포인터 치환)**:
  - 파일 본문을 직접 삽입하지 않고, 워크스페이스 기준 절대 경로(`@/workspace/path`)로 치환하여 에이전트가 필요 시 도구로 읽도록 유도한다.

#### 크기 및 예산 제약 (`local_observed`)
- **단일 파일 상한** (값은 [[antigravity]]):
  - 개별 규칙 파일은 `@[label](path)` 확장 후 크기로 잰다.
  - 상한 초과 시 줄 단위 경계(line boundaries)에서 잘린다. 큰 include는 `@filename` 포인터로 바꾼다.
- **누적 규칙 예산** (`defaultRulesBudget`, 값은 [[antigravity]]):
  - 활성화된 글로벌 및 `always_on` 규칙들이 공유하는 전용 예산이다 (스킬·서브에이전트·MCP 커스터마이징 예산과 별도).
  - 합산이 예산을 넘으면 가장 큰 규칙 파일부터 전체 본문 대신 `- <path>: <description>` 포인터로 자동 강등(demote)된다.
  - 내장 플러그인(builtin plugins)에 포함된 규칙은 예산 한도 적용이 면제된다.

---

### 4. Hooks 아키텍처 및 설정 위치

훅(Hooks)은 에이전트 실행 루프의 특정 라이프사이클 지점에서 외부 셸 명령을 동기식으로 실행하는 결정론적 제어기다.

#### 설정 파일 위치
- 워크스페이스: `.agents/hooks.json`
- 글로벌: `~/.gemini/config/hooks.json`
- CLI 전용: `~/.gemini/antigravity-cli/settings.json` 내부 `hooks` 객체
- 플러그인: `plugins/<name>/hooks.json` (CLI `/hooks` 명령으로 로드 상태 확인 가능)
- **⚠️ 플러그인 루트 배치 함정 (`local_observed`)**:
  - 네이티브 플러그인은 반드시 플러그인 루트(`plugins/<name>/hooks.json`)에 직접 두어야 한다.
  - `plugins/<name>/hooks/hooks.json`은 외부 확장(`gemini-extension.json` 또는 `.claude-plugin`)을 `agy plugin install`로 임포트할 때만 자동 스테이징된다.

#### 설정 스키마 (`hooks.json`)
최상위 키는 **hook 식별자 이름**이며, 하위에 `enabled`와 이벤트 핸들러 배열을 둔다:

```json
{
  "safety-guard": {
    "enabled": true,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "./scripts/guard.sh",
            "timeout": 15
          }
        ]
      }
    ]
  },
  "session-init": {
    "SessionStart": [
      {
        "type": "command",
        "command": "./scripts/welcome.sh"
      }
    ]
  }
}
```

- **`type`**: 오직 `"command"`(셸 실행)만 지원한다. Unix는 `sh -c`, Windows는 `cmd /c`로 구동된다.
- **`timeout`**: 초 단위 타임아웃 (기본값 `30`).
- **동기식 블로킹**: 모든 훅은 동기식으로 실행되며 에이전트 루프를 블로킹한다 (비동기 HTTP/프롬프트 훅 미지원).
- **이식형 형식**: 위는 네이티브 `hooks.json` 형식이다. Antigravity App은 Agent Plugins 1.1.0 사양의 이식형 hooks 형식도 지원하며, 그쪽 이벤트는 `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop` 5종이다(2026-12-27 확인). 교차 런타임 플러그인은 이 형식을 검토한다.

---

### 5. Hooks 입출력 계약 (camelCase JSON)

훅 명령은 **stdin으로 JSON 입력을 받고 stdout으로 JSON 결과를 출력**한다. 모든 JSON 키는 **camelCase**를 사용한다 (`protojson` 인코딩).

#### 공통 입력 필드 (stdin)
모든 훅 이벤트는 공통 메타데이터를 포함한다:
```json
{
  "conversationId": "bf4b4092-5a48-46b9-8367-210825788a95",
  "workspacePaths": ["~/.claude"],
  "transcriptPath": "/path/to/.gemini/<app_data_dir>/transcript.jsonl",
  "artifactDirectoryPath": "/path/to/.gemini/<app_data_dir>/artifacts",
  "modelName": "auto"
}
```
*표면별 `<app_data_dir>`: App = `antigravity`, CLI = `antigravity-cli`, IDE = `antigravity-ide`.*

---

### 6. 라이프사이클 이벤트 상세 명세 (2026-12-27 기준 목록, 현행은 [[antigravity]])

| 이벤트 | 발동 시점 | 매처 대상 | 구조 |
|---|---|---|---|
| `SessionStart` | 새 세션 시작 시 1회 | 없음 (무시) | Flat (핸들러 배열) |
| `PreToolUse` | 도구 호출 실행 직전 | 도구명 regex (예: `run_command`) | Grouped (`matcher` + `hooks`) |
| `PostToolUse` | 도구 호출 완료 직후 | 도구명 regex | Grouped (`matcher` + `hooks`) |
| `PreInvocation` | LLM 추론 호출 직전 | 없음 (무시) | Flat (핸들러 배열) |
| `PostInvocation` | LLM 도구 호출 완료 직후 | 없음 (무시) | Flat (핸들러 배열) |
| `Stop` | 실행 루프 종료 직전 | 없음 (무시) | Flat (핸들러 배열) |

#### 1) `PreToolUse`
- **입력**: `toolCall` (`name`, `args`), `stepIdx`, 공통 메타데이터.
- **출력**:
  - `decision`: 도구 실행 여부 결정.
    - 웹 공식 명세 6종: `"allow"`, `"auto_approve"`, `"deny"`, `"ask"`(Always Allow 존중), `"force_ask"`(캐시된 권한 무시), `"deny_unless_prior_grant"`(이전 승인 없으면 거부). 2026-12-27 재확인.
    - 2026-10-16 로컬 내장 문서(agy 1.4.0)는 4종만 적었다. 현행 CLI가 6종을 모두 받는지는 확인 필요.
  - `reason`: 사용자/에이전트에 전달될 설명 문자열.
  - `permissionOverrides`: 일시적 권한 부여 목록 (예: `["command(npm test)"]`).
  - `overwrite`: 도구 인자 얕은 최상위 병합(shallow top-level merge).
    - 중첩 객체는 통째로 대체되며, 변경된 키는 에이전트에게 통지된다.

#### 2) `PostToolUse`
- **입력**: `toolCall`(`id`, `name`, `args`), `stepIdx`, `result`(도구 텍스트 출력, 앞선 PostToolUse hook이 바꿨으면 바뀐 값), `error`, 공통 메타데이터.
- **출력**: 출력을 그대로 두려면 `{}`. `overwriteResult`(문자열)로 에이전트가 보기 전 도구 출력을 바꾼다(예: 비밀 가리기, `""`면 제거). 여러 hook이 맞으면 차례로 현재 출력을 받는다(CLI 1.5.21 changelog, R3:X7).

#### 3) `SessionStart` / `PreInvocation`
- **입력**: `invocationNum`, `initialNumSteps`, 공통 메타데이터.
- **출력**: `injectSteps` 배열 지원.
  - `systemMessage`: 영구 보존 시스템 메시지. **주의: 반드시 중첩 객체 `{"systemMessage": {"systemMessage": "..."}}` 형태여야 함**.
  - `userMessage`: 일반 사용자 메시지 문자열 `{"userMessage": "..."}`.
  - `ephemeralMessage`: 현재 턴 이후 버려지는 휘발성 안내 문자열 `{"ephemeralMessage": "..."}`.

#### 4) `PostInvocation`
- **출력**: `injectSteps` 배열 + `terminationBehavior` (`"force_continue"`, `"terminate"`, `""`).

#### 5) `Stop`
- **입력**:
  - `executionNum`: 실행 횟수.
  - `terminationReason`: 종료 사유.
    - 2026-12-27 웹 문서 예시 입력은 `"NO_TOOL_CALL"`을 쓴다. 2026-10-16 판이 적은 웹 예시(`"model_stop"` 등)는 현행 예시와 다르다.
    - 로컬 내장 문서 열거형(2026-10-16): `"NO_TOOL_CALL"`, `"MAX_INVOCATIONS"`, `"MAX_FORCED_INVOCATIONS"`, `"MAX_TOKEN_BUDGET_EXCEEDED"`, `"ERROR"`, `"USER_CANCELED"`, `"TERMINAL_STEP_TYPE"` (`확인 필요`).
  - `error`: 종료 에러 문자열.
  - `fullyIdle`: 백그라운드 태스크까지 완전히 종료되었는지 나타내는 불리언 (`boolean`).
  - `continuationActive`: 이미 hook에 의해 계속 중인지 나타내는 불리언(CLI 1.5.6 추가, R3:X7). 무한 계속을 막는 종료 조건에 쓴다.
- **출력**:
  - `decision: "continue"`: 에이전트 루프 종료를 막고 추가 작업 진행.
  - `reason`: 지속 사유 설명 문자열 (시스템 메시지로 주입).

---

### 7. 도구 매처 대상 이름 (Claude Code vs Antigravity)

훅 작성 시 대상 도구 이름은 Claude Code와 완전히 다르므로 주의해야 한다:

| 작업 영역 | Antigravity 도구명 (`matcher`) | Claude Code 도구명 |
|---|---|---|
| **명령어 실행** | `run_command` | `Bash` |
| **파일 읽기** | `view_file` | `Read` |
| **파일 쓰기/생성** | `write_to_file` | `Write` |
| **파일 수정** | `replace_file_content`, `multi_replace_file_content` | `Edit` |
| **디렉터리 목록** | `list_dir` | `LS` |
| **파일 검색** | `find_by_name`, `grep_search` | `Glob`, `Grep` |
| **웹 열람** | `read_url_content`, `search_web` | `WebFetch`, `WebSearch` |
| **서브에이전트** | `invoke_subagent`, `send_message`, `manage_subagents` | `Agent` |
| **태스크/일정** | `manage_task`, `schedule` | 없음 (백그라운드 고유 도구) |

---

### 8. 자문 및 하네스 설계 가이드

1. **컨텍스트 주입(Rules) vs 결정론적 통제(Hooks)**:
   - "테스트 통과 전 커밋 금지"나 "위험 명령 차단"을 Rules에만 적어두면 모델 탈옥이나 망각으로 실패한다. 절대적인 가드는 반드시 `PreToolUse` 훅으로 구현해야 한다.
2. **Claude Code 규칙 마이그레이션 시 점검 목록**:
   - [ ] 서브디렉터리에 있던 rules 파일을 flat하게 풀거나 `.agents/rules.json`에 등록했는가?
   - [ ] frontmatter에 `trigger: glob`과 `globs:`가 올바르게 기재되었는가 (`paths:` 단독 사용 시 무경고 폐기)?
   - [ ] 훅 매처 도구명이 `Bash`가 아닌 `run_command`로 변경되었는가?
   - [ ] 훅 페이로드가 camelCase 키(`conversationId`, `toolCall`)를 준수하는가?

## 언제 이 컴포넌트를 쓰지 않는가
- Claude Code의 `.claude/rules/`를 그대로 복사해 쓰지 않는다. `trigger` 없는 파일은 조용히 버려지고 하위 폴더는 스캔되지 않는다.
- 판단형 품질 지침을 hook으로 만들지 않는다. 네이티브 hook은 `command`만 지원하므로 모델 판단이 필요하면 rules나 스킬이 맞다.
- Claude Code용 hook 스크립트를 수정 없이 연결하지 않는다. 도구 이름(`Bash` 대 `run_command`)과 페이로드 키 표기가 다르다.
- rules 합계 예산([[antigravity]])을 넘길 만큼 `always_on` 규칙을 쌓지 않는다. 큰 파일부터 포인터로 강등돼 의도한 지시가 빠진다.

## 관련 자료
- [[antigravity-subagents-mcp-permissions]] — 서브에이전트, MCP 연동 및 권한·샌드박스 규격
- [[rules]] — Claude Code path-scoped rules 메커니즘
- [[hooks]] — Claude Code 훅 이벤트 및 차단 메커니즘
- [[antigravity]] · [[capability-matrix]] · [[cross-harness-portability-and-steering]] — 런타임 프로필과 비교표
- [[antigravity-docs-rules-hooks-subagents-mcp-permissions-2026-10-16]] — 2026-10-16 공식 사료 대조 원문

## 출처
- https://antigravity.google/docs/rules/ (공식 웹 문서, 2026-10-16 확인, 2026-12-27 재확인)
- https://antigravity.google/docs/hooks/ (공식 웹 문서, 2026-10-16 확인, 2026-12-27 재확인)
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/rules.md` (로컬 설치 문서)
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/hooks.md` (로컬 설치 문서)
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/plugins.md` (로컬 설치 문서)
- Codex Custom instructions with AGENTS.md, https://learn.chatgpt.com/docs/agent-configuration/agents-md.md · Codex Rules [R3:C2, C12, V-R3 #9]
