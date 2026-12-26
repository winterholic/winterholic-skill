---
name: antigravity-docs-rules-hooks-subagents-mcp-permissions-2026-10-16
topic: Antigravity 공식 사료 및 로컬 내장 문서 대조 기록 (Rules, Hooks, Subagents, MCP, Permissions)
category: 99-sources
added: 2026-10-16
source: https://antigravity.google/docs/ 및 ~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/
tags: [antigravity, sources, official-docs, spec-comparison, 2026-10-16]
status: active
verification_note: 2026-10-16 공식 웹 문서 5건 및 로컬 내장 문서 4건 직접 대조. 25단어 이내 핵심 인용 및 충돌 2건 정리.
---

# Antigravity 1차 사료 대조 기록 — Rules, Hooks, Subagents, MCP, Permissions

## 핵심 한 줄
2026-10-16 기준 Antigravity 공식 웹 문서 5종과 설치 번들(`agy-customizations`, agy v1.4.0) 내장 문서 4종의 핵심 명세, 25단어 이내 직접 인용, 및 2대 사양 충돌(Hooks Stop/PreToolUse, MCP URL 필드) 대조 기록.

## 본문

### 1. 사료 수집 및 검증 개요

본 문서는 Antigravity 하네스의 Rules, Hooks, Subagents, MCP, Permissions & Sandbox 컴포넌트를 설계하고 검증하기 위해 2026-10-16에 수집된 1차 공식 명세와 로컬 설치 번들 문서를 교차 대조한 기록이다.

- **수집 및 확인일자**: 2026-10-16 (KST)
- **로컬 설치 버전 관측 (`local_observed`)**: `agy --version` = `1.4.0`
- **검증 방법**: 공식 웹 문서 직접 열람(`read_url_content`), 로컬 내장 스킬 번들(`agy-customizations/docs/`) 파일 열람(`view_file`)

---

### 2. 공식 웹 문서 5종 대조 요약표 (`spec_verified`)

> **인용 규칙**: 각 URL당 직접 인용(Verbatim)은 25단어 이내로 제한하고 핵심 사실을 압축 정리함.

| # | URL 및 문서 제목 | 직접 인용 (Verbatim, 25단어 이내) | 핵심 사실 요약 |
|---|---|---|---|
| 1 | `https://antigravity.google/docs/rules/`<br>`Rules \| Google Antigravity Docs` | *"Rules are cumulative rather than replacement-based: Antigravity combines all discovered rules across global, workspace, and directory scopes into the prompt."* | 상위~하위 디렉터리 누적 로드 및 구체 디렉터리 우선. `.agents/rules/*.md`는 `trigger` frontmatter 필수(누락 시 silently discard). 1단계 flat 스캔만 수행. 파일당 24KB 한도, always-on 규칙 20,000 토큰 초과 시 포인터 강등. |
| 2 | `https://antigravity.google/docs/hooks/`<br>`Hooks \| Google Antigravity Docs` | *"Hooks execute shell commands synchronously during the agent loop... Payloads use camelCase JSON on stdin and stdout."* | 6대 라이프사이클 이벤트(`SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`). `type: "command"` 동기 실행. `PreToolUse`에서 도구 차단(`deny`), 인자 재작성(`overwrite`), `Stop`에서 지속 강제(`decision: "continue"`). |
| 3 | `https://antigravity.google/docs/subagents/`<br>`Custom subagents \| Google Antigravity Docs` | *"The subagent runs using the specified model tier but does not inherit the parent's existing conversation history, starting with a clean slate."* | 대화 히스토리 미상속(clean slate). `invoke_subagent`, `define_subagent`, `send_message`. 워크스페이스 `inherit`, `branch`(Git 격리), `share`. 생명주기 `Running` → `Idle` → `Killed`. 최대 중첩 10단계. 부모 권한 자동 상속. |
| 4 | `https://antigravity.google/docs/mcp/`<br>`MCP \| Google Antigravity Docs` | *"When declaring remote SSE, Streamable HTTP, or WebSocket-based MCP connections, you must define the `serverUrl` field. Legacy fields aren't supported."* | 설정 위치 `mcp_config.json`. Stdio 및 원격 연결 지원. 인증 3종(`google_credentials`, OAuth DCR, 커스텀 headers). DCR 리다이렉트 `https://antigravity.google/oauth-callback`. |
| 5 | `https://antigravity.google/docs/permissions/`<br>`Permissions \| Google Antigravity Docs` | *"Antigravity evaluates permissions using Deny > Ask > Allow precedence. Permissions dynamically populate the terminal sandbox allowlists."* | `action(target)` 문법. `write implies read`, `deny read implies deny write`. 프리셋(`Default`, `Request Review`, `Turbo`). 백틱·`$()`·브레이스 사용 시 prefix 매칭 비활성화(exact-match 폴백). |

---

### 3. 로컬 내장 문서 4종 관측 요약 (`local_observed`)

설치 번들 경로: `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/`

1. **`rules.md`**:
   - 디렉터리 기반 `AGENTS.md` / `GEMINI.md`는 frontmatter를 지원하지 않고 항상 활성화됨.
   - 단일 파일 24 KB (24,000 bytes) 상한, 줄 단위 절단.
   - 글로벌/상시 규칙 합산 20,000 토큰 예산(`defaultRulesBudget`) 초과 시 포인터 강등. 내장 플러그인 규칙은 예산 면제.
2. **`hooks.md`**:
   - `hooks.json`은 최상위 키가 hook 이름인 맵 구조.
   - 공통 입력 필드: `conversationId`, `workspacePaths`, `transcriptPath`, `artifactDirectoryPath`, `modelName`.
   - `PreToolUse` 출력: `decision`, `reason`, `permissionOverrides`, `overwrite`(얕은 최상위 병합).
   - `Stop` 입력: `executionNum`, `terminationReason`, `error`, `fullyIdle`.
3. **`mcp_servers.md`**:
   - 설정 파일: `~/.gemini/config/mcp_config.json`, `plugins/<name>/mcp_config.json`.
   - 원격 전송 필드로 **`url`을 필수로 규정**하고 `serverUrl`을 레거시 허용으로 서술. 레거시 SSE는 직접 지원하지 않으며 `mcp-remote` stdio 브리지 권장.
4. **`plugins.md`**:
   - 네이티브 플러그인은 반드시 `<plugin_dir>/hooks.json` 루트에 배치해야 함 (`hooks/hooks.json`은 외부 확장 임포트 시에만 스테이징됨).

---

### 4. 사양 간 불일치 및 정면충돌 2대 항목 (웹 공식 vs 로컬 번들)

#### 1) 충돌 1: Hooks 이벤트 입출력 규격 차이
- **`PreToolUse`의 `decision` 지원 값**:
  - 공식 웹: 6종 (`"allow"`, `"auto_approve"`, `"deny"`, `"ask"`, `"force_ask"`, `"deny_unless_prior_grant"`).
  - 로컬 내장 문서: 4종 (`"allow"`, `"deny"`, `"ask"`, `"force_ask"`).
- **`Stop`의 `terminationReason` 명명 규칙**:
  - 공식 웹: 소문자 snake_case (`"model_stop"`, `"max_steps_exceeded"`, `"error"`).
  - 로컬 내장 문서: 대문자 열거형 (`"NO_TOOL_CALL"`, `"MAX_INVOCATIONS"`, `"MAX_FORCED_INVOCATIONS"`, `"MAX_TOKEN_BUDGET_EXCEEDED"`, `"ERROR"`, `"USER_CANCELED"`, `"TERMINAL_STEP_TYPE"`).
- **판정 및 권고**: 런타임 환경에 따라 직렬화 형식이 다를 수 있으므로 양쪽 포맷을 모두 수용하도록 파서를 방어적으로 작성할 것 (`확인 필요`).

#### 2) 충돌 2: MCP 원격 엔드포인트 선언 필드명
- **공식 웹 (`docs/mcp/`)**:
  - 원격 연결 선언 시 `serverUrl` 필드가 필수이며 `url`이나 `httpUrl` 같은 레거시 필드는 미지원으로 명시됨 (상단 §2의 4번 표 인용구 대조).
- **로컬 내장 (`mcp_servers.md`)**:
  - `url`이 필수이며, `serverUrl`은 레거시 키로 허용됨.
- **판정 및 권고**: 하네스 설정 생성 시 `url`과 `serverUrl`을 모두 명시하거나 환경별 버전에 맞추어 선언할 것 (`확인 필요`).

---

### 5. 런타임 미검증 항목 (`확인 필요` / `미실행`)

1. **서브에이전트 tools 오타 시 hang 버그 (`확인 필요`)**:
   - 공식 문서가 "Known issue: Specifying an unmapped or misspelled tool name... may cause the subagent process to hang"으로 경고하였으나, 본 Run의 비대화형 환경에서 실제 hang 여부를 직접 유발하여 검증하지는 못함.
2. **CLI 1.4.0에서의 MCP `serverUrl` vs `url` 실제 수용 여부 (`미실행`)**:
   - 실제 원격 MCP 엔드포인트 연결 테스트가 수행되지 않았으므로 CLI 1.4.0 바이너리가 내부적으로 둘 중 어느 필드를 필수로 요구하는지 추가 런타임 검증 필요.
3. **`PreToolUse` 신규 decision 2종(`auto_approve`, `deny_unless_prior_grant`) 동작 여부 (`미실행`)**:
   - 로컬 문서에 누락된 2종 decision이 agy 1.4.0 엔진에서 정상 인식되는지 검증 필요.

## 관련 자료
- [[../02-components/antigravity-rules-and-hooks]] — Rules & Hooks 컴포넌트 명세
- [[../02-components/antigravity-subagents-mcp-permissions]] — Subagents, MCP & Permissions 컴포넌트 명세
- [[hook-events-claude-code-docs-2026-05-26]] — Claude Code 훅 이벤트 원문

## 출처
- https://antigravity.google/docs/rules/ (2026-10-16 열람)
- https://antigravity.google/docs/hooks/ (2026-10-16 열람)
- https://antigravity.google/docs/subagents/ (2026-10-16 열람)
- https://antigravity.google/docs/mcp/ (2026-10-16 열람)
- https://antigravity.google/docs/permissions/ (2026-10-16 열람)
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/rules.md`
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/hooks.md`
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/mcp_servers.md`
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/plugins.md`
