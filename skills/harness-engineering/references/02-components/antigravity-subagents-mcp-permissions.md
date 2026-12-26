---
name: antigravity-subagents-mcp-permissions
topic: Antigravity Subagents, MCP & Permissions — 격리 생명주기, MCP 전송/인증 계약, 샌드박스 동적 허용 및 exact-match 함정
category: 02-components
added: 2026-10-16
volatility: runtime
source: https://antigravity.google/docs/subagents/ · https://antigravity.google/docs/mcp/ · https://antigravity.google/docs/permissions/ · Claude Code 대조는 https://code.claude.com/docs/en/sub-agents, /permissions, /mcp
tags: [antigravity, subagents, mcp, permissions, sandbox, clean-slate, exact-match]
status: revised-2026-12-27
revision_note: Claude Code 대조표의 사실 오류 4건(기본 fork 전체 상속, 1회성 요약 후 종료, 단일 CWD 공유, 허용 도구 리스트 보안 모델)과 MCP 설정 위치를 Claude Code 공식 문서 기준으로 정정했다. /teamwork-preview를 현행 /teamwork, /swarm으로 고쳤다. 대조표는 사실 이중화를 막기 위해 Claude Code 쪽 세부를 정본 파일로 링크한다. 2026-12-27 감사 반영: 중첩 깊이·동시 실행 수치를 antigravity·claude-code 링크로 바꿨다(A2#5·#7).
verification_note: 2026-12-27에 Antigravity subagents 문서 HTML을 받아 clean slate, 10단계 중첩, inherit/branch/share, Idle 재개, 오케스트레이터 명령을 재확인했다. MCP·permissions 절과 로컬 agy 문서 대조는 2026-10-16 확인 그대로다(확인 필요). Claude Code 쪽 값은 2026-12-27 원문 대조.
---

# Antigravity Subagents, MCP & Permissions — 서브에이전트 오케스트레이션, 도구 확장 및 보안 경계

## 핵심 한 줄
서브에이전트는 대화 히스토리 미상속(clean slate)과 깊은 중첩(한도는 [[antigravity]])을 지원하고, MCP는 Stdio 및 Streamable HTTP를 통한 도구 확장 프로토콜이며, Permissions & Sandbox는 Deny > Ask > Allow 우선순위와 exact-match 폴백 메커니즘으로 터미널 샌드박스 파일/네트워크 경계를 동적으로 규정한다.

## 본문

### 1. Subagents 오케스트레이션 및 생명주기

Antigravity의 서브에이전트는 독립된 모델 티어와 격리된 작업 환경에서 병렬 탐색, 검증, 코드 작성을 수행하는 하위 실행 주체다.

#### 도구 인터페이스
- `invoke_subagent`: 서브에이전트 단일 또는 다중 병렬 실행.
- `define_subagent`: 세션 런타임 중 새로운 역할과 도구셋을 가진 서브에이전트 정의.
- `send_message`: `Idle` 상태의 서브에이전트에게 추가 지침 전달 (사용자 대화창에는 미노출).
- `manage_subagents`: 서브에이전트 상태 조회(`list`), 강제 종료(`kill`), 전체 종료(`kill_all`).

#### 내장 서브에이전트 (Built-in)
1. `research`: 읽기 전용 도구(`view_file`, `list_dir`, `grep_search`, `read_url_content`, `search_web`)를 탑재한 코드베이스 및 웹 탐색기.
2. `browser`: 브라우저 자동화 전용 (`/browser` 슬래시 명령 시 구동).
3. `self`: 부모의 도구셋, 시스템 프롬프트, 모델 티어를 그대로 상속하여 독립 세션에서 작업 수행.

#### 커스텀 서브에이전트 정의
- **정의 위치**:
  - 프로젝트: `.agents/agents/<name>.md` 또는 `.agents/agents/<name>/agent.md`
  - 글로벌: `~/.gemini/config/agents/<name>.md`
  - 플러그인: `plugins/<name>/agents/`
  - 런타임: `define_subagent` 도구 호출
- **Frontmatter 9대 필드**:
  ```yaml
  ---
  name: security-reviewer
  description: 코드 보안 취약점 점검 전용 에이전트
  tools: [view_file, grep_search, run_command]
  mainAgent: false
  subagent: true
  model: inherit  # inherit | flash | pro
  commandExecutionPolicy: sandbox  # off | auto | eager | sandbox
  mcpServers: [snyk-scanner]
  skills: [security-audit]
  ---
  ```
- **⚠️ 도구 오타 정지 이슈 (Known Issue)**:
  - `tools` 목록에 매핑되지 않거나 오타가 있는 도구명을 적을 경우 서브에이전트 프로세스가 실행 중 멈춤(hang) 현상을 일으킬 수 있음 (`spec_verified`, `확인 필요`: CLI 1.4.0 실현 여부).

#### 컨텍스트 및 워크스페이스 격리 메커니즘
- **대화 히스토리 미상속 (Clean Slate)**:
  - 부모 대화창의 컨텍스트 윈도우를 상속하지 않고 깨끗한 빈 컨텍스트로 구동된다 (`spec_verified`).
  - Claude Code의 non-fork 서브에이전트와 같은 방향이다(대화 이력 미상속). 차이는 Claude Code non-fork가 CLAUDE.md 전 계층을 받는다는 점, 그리고 Claude Code에는 대화 전체를 상속하는 별도 fork 타입이 있다는 점이다([[subagent-context-inheritance]]).
- **워크스페이스 3대 모드 (`Workspace`)**:
  - `inherit` (기본값): 부모의 CWD 및 작업공간을 그대로 공유.
  - `branch`: 격리된 Git worktree를 자동 생성하여 독립 브랜치에서 작업.
  - `share`: 기본 저장소 디렉터리를 공유하되 스토리지를 복제하지 않는 경량 워크트리 방식.
- **생명주기 3단계**:
  - `Running` (실행 중) → `Idle` (작업 완결 후 메시지 대기; `send_message` 수신 시 이전 컨텍스트 유지한 채 자동 재깨우기) → `Killed` (영구 종료; 생성했던 임시 Git worktree 자동 삭제 정리, JSONL 트랜스크립트 로그는 보존).
- **중첩 깊이 한도**: Claude Code 기본값보다 깊은 중첩을 강제 한도와 함께 허용한다. 현행 값은 Antigravity는 [[antigravity]], Claude Code는 [[claude-code]].
- **권한 상속 및 버블링**:
  - 부모의 허용 명령 prefix, 파일 접근 허용 경로, 샌드박스 정책을 자동 상속.
  - 서브에이전트가 승인되지 않은 명령이나 도구를 호출하면 부모 UI로 권한 요청이 버블링됨 (CLI에서는 `Alt+J`로 해당 서브에이전트 텔레포트, `Ctrl+K`로 즉시 승인, `/agents`, `/tasks` 패널 지원).
- **고도 오케스트레이터**:
  - `/boost`: 3계층(Lead Orchestrator → Specialized Agents → Workers) 심층 추론 워크플로우.
  - `/swarm`: 이름 붙은 워커와 검증자가 공유 메시지 보드로 병렬 작업(2026-12-27 문서 확인).
  - `/teamwork`: 장기 프로젝트용 협업 에이전트 팀(이전 판의 `/teamwork-preview`는 현행 문서에 없다).

---

### 2. MCP (Model Context Protocol) 연동 및 설정

MCP는 AI 모델과 외부 데이터/도구/프롬프트를 표준화된 방식으로 연결하는 프로토콜이다.

#### 설정 파일 위치
- 워크스페이스: `.agents/mcp_config.json`
- 글로벌: `~/.gemini/config/mcp_config.json`
- 플러그인: `plugins/<name>/mcp_config.json`
- CLI 관리: `/mcp` 대화형 오버레이 명령 제공

#### Stdio 전송 (로컬 프로세스)
```json
{
  "mcpServers": {
    "local-db": {
      "command": "python3",
      "args": ["-m", "db_mcp_server"],
      "env": { "DB_URL": "sqlite:///test.db" },
      "cwd": "/path/to/project"
    }
  }
}
```

#### 원격 전송 규격 불일치 분석 (`확인 필요`)

| 비교 항목 | 웹 공식 문서 (`docs/mcp/`) | 로컬 내장 문서 (`mcp_servers.md`) | 하네스 실무 대응 |
|---|---|---|---|
| **필드명** | **`serverUrl` 필수** (`url` 미지원) | **`url` 필수** (`serverUrl` 레거시 허용) | 양쪽 필드 동시 선언 또는 `url` 기본에 `serverUrl` 병기 |
| **전송 프로토콜** | Streamable HTTP, SSE, WebSocket | Streamable HTTP 필수 (레거시 SSE 미지원) | 원격 엔드포인트 `/mcp` (Streamable HTTP) 우선 |
| **SSE 처리** | 원격 SSE 연결 직접 지원 | 미지원 (로컬 `mcp-remote` stdio 브리지 권장) | SSE 서버는 stdio 래퍼 브리지로 우회 |

#### 인증 메커니즘 3종
1. **Google Credentials (`google_credentials`)**:
   - `"authProviderType": "google_credentials"` 선언 시 Google Cloud ADC(Application Default Credentials)를 통해 서비스 계정 및 엔드포인트 호출 인증.
2. **OAuth 2.0**:
   - OAuth DCR(동적 클라이언트 등록) 자동 처리 지원.
   - 수동 자격증명 시 `clientId`, `clientSecret` 지정.
   - Redirect URI: `https://antigravity.google/oauth-callback`.
   - 토큰 저장소: `~/.gemini/antigravity/mcp_oauth_tokens.json`.
3. **사용자 지정 헤더 (`headers`)**:
   - 정적 API 키 및 Bearer 토큰을 `"headers": {"Authorization": "Bearer ..."}`로 직접 전달.

#### 제어 및 세분화 권한
- 비활성화: `"disabled": true` (서버 전체 정지), `"disabledTools": ["dangerous_tool"]` (특정 도구만 마스킹).
- 권한 제어: 리소스 표현식 `mcp(server/tool)`, `mcp(server/*)`, `mcp(*)`.

---

### 3. Permissions & Terminal Sandbox 보안 아키텍처

Antigravity의 보안 체계는 **호스트 실행 환경**, **제품 표면(App/CLI/IDE)**, **권한 정책(Permissions)**, **터미널 샌드박스(Sandbox)** 의 4계층으로 분리되어 작동한다.

#### 1) 평가 우선순위 (Evaluation Precedence)
```
Deny  >  Ask  >  Allow
```
규칙 간 충돌 시 더 엄격한 정책이 항상 승리한다. 예를 들어 `Ask`에 `command(*)`가 지정되어 있고 `Allow`에 `command(git)`이 지정되어 있더라도, 모든 git 명령은 `Ask`(사용자 확인)로 처리된다 (`spec_verified`).

#### 2) 리소스 권한 문법: `action(target)`
- **지원 액션 6종**:
  - `read_file(path)`: 파일 읽기 권한.
  - `write_file(path)`: 파일 쓰기/수정 권한.
  - `read_url(pattern)`: 도메인 및 서브도메인 웹 열람 권한.
  - `execute_url(pattern)`: 브라우저 클릭/타이핑 등 웹 액추에이션 권한.
  - `command(cmd_prefix)`: 셸 명령어 접두사 권한 (`regex:` 지원).
  - `mcp(target)`: MCP 서버 및 도구 호출 권한.
  - Windows 및 CLI: `unsandboxed(...)` 액션 명시 지원.

#### 3) 함축 규칙 (Implication Rules)
- **`write_file` 허용 시 `read_file` 암묵 허용** (`write implies read`): 파일 쓰기가 허용되면 해당 대상에 대한 읽기는 자동으로 승인된다.
- **`read_file` 거부 시 `write_file` 자동 차단** (`deny read implies deny write`): 읽기가 거부된 파일에 대해서는 쓰기 규칙이 등록되어 있어도 자동으로 차단된다.

#### 4) macOS/Linux 프리셋 3종 vs Windows 차이
- **`Default`**: 샌드박스 활성화. 샌드박스 내부 명령은 자동 실행, 외부 시스템 명령·비워크스페이스 파일·네트워크·MCP는 사용자 승인(`Ask`).
- **`Request Review`**: 샌드박스 비활성화. 모든 셸 명령 실행 시 사용자에게 확인(`Ask`).
- **`Turbo`**: 샌드박스 비활성화. 모든 도구 및 명령어 자동 허용.
- **Windows 차이**: 플랫폼 특성상 샌드박스 분리 모델이 다르며, `settings.json` 내 `"permissions"` 배열에서 `unsandboxed(...)` 규칙을 통해 명시적으로 관리된다.

#### 5) 터미널 샌드박스 동적 허용목록 연동
권한 규칙은 정적인 승인 확인에 그치지 않고 터미널 격리 컨테이너의 보안 경계를 직접 프로비저닝한다:
- `read_file` 및 `write_file`로 허용된 디렉터리 경로가 터미널 샌드박스의 파일시스템 마운트/접근 허용목록에 **동적으로 추가**된다.
- `read_url`로 허용된 도메인은 샌드박스 컨테이너의 **아웃바운드 네트워크 허용목록(firewall allowlist)** 에 실시간으로 등록된다.

#### 6) ⚠️ Exact-match 폴백 함정 (Prefix-Matching Trap)
명령어 자동 허용(`Allow`)은 기본적으로 공백 기준 첫 토큰(바이너리 및 서브커맨드)의 **접두사 일치(prefix matching)** 로 판정된다. 그러나 아래 구문이 포함되면 **전체 명령줄에 대해 prefix 매칭이 즉시 비활성화**되고 전체 문자열 일치(exact-match)로 폴백된다 (`spec_verified`):

- **명령 치환**: `$(...)`, 백틱(`` `...` ``)
- **프로세스 치환 및 산술식**: `<(...)`, `>(...)`, `$((...))`
- **브레이스 확장**: `{a,b}`, `{1..5}`
- **위험 플래그 및 서브셸 인자**: `git -c core.pager=...`, `tar --to-command=...`, `find ... -exec`

전체 명령어 문자열이 `Allow` 목록에 정확히 일치하지 않는 한, 시스템은 안전을 위해 무조건 `Ask`(승인 요청) 모드로 전환된다.

---

### 4. Claude Code vs Antigravity 컴포넌트 대조표
[2026-12-27 정정] Claude Code 열은 Claude Code 공식 문서 원문 기준이다. 세부는 [[subagent-context-inheritance]], [[subagents]], [[mcp]]가 정본이다.

| 비교 영역 | Claude Code | Google Antigravity |
|---|---|---|
| **서브에이전트 컨텍스트** | non-fork: 대화 이력 미상속, CLAUDE.md 전 계층·git status·선로딩 스킬은 받음. fork(별도 타입): 대화 전체·prompt cache 상속 | 대화 미상속(clean slate) |
| **서브에이전트 워크스페이스** | 기본은 같은 작업 디렉터리. `isolation: worktree`로 임시 git worktree 격리(기본 브랜치 기준) | `inherit`, `branch`(git worktree), `share` |
| **서브에이전트 중첩 깊이** | `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`로 조정, 기본값은 [[claude-code]] | 강제 한도, 값은 [[antigravity]] |
| **서브에이전트 상태 복귀** | 완료 뒤 `SendMessage`에 이름이나 ID를 주면 전체 이력을 유지한 채 재개. `maxTurns` 도달 시 부분 출력 후 재개 가능 | `Running` → `Idle`(메시지로 재개) → `Killed` |
| **동시 실행** | 기본값은 [[claude-code]](메모리 4GB 이하 머신은 낮음) | 확인 필요 |
| **MCP 설정 위치** | `.mcp.json`(project), `~/.claude.json`(local·user), 플러그인 | `.agents/mcp_config.json`, `~/.gemini/config/mcp_config.json` |
| **MCP 원격 전송** | HTTP(Streamable), WebSocket. SSE는 deprecated, HTTP 실패 시 SSE로 전환 | Streamable HTTP(`serverUrl`/`url` 표기 주의) |
| **권한 평가** | deny → ask → allow 순서, 첫 일치가 결정. 구체성은 순서를 바꾸지 않음. 샌드박스는 별도 | Deny > Ask > Allow + 터미널 샌드박스 연동 |
| **명령 매칭** | 셸 연산자(`&&`, `;`, 파이프 등)로 하위 명령을 나눠 각각 허용돼야 함. deny·ask는 서브셸·명령 치환 안의 하위 명령에도 적용 | prefix 매칭. `$(...)`·브레이스 등 포함 시 exact-match 강제 |

이전 판의 "CC 기본 fork 시 부모 대화 전체 상속", "1회성 요약 반환 후 종료", "단일 로컬 CWD 공유", "허용 도구 리스트 및 자동 승인 플래그", "`~/.claude/mcp.json`"은 모두 사실과 달랐다.

---

### 5. 자문 및 하네스 설계 가이드

1. **서브에이전트 설계 시 컨텍스트 전달**:
   - Antigravity는 clean slate이므로 부모의 이전 분석 결과나 파일 위치는 `invoke_subagent`의 `Prompt` 파라미터에 명시적으로 압축 요약하여 넘겨야 한다. Claude Code non-fork에 위임할 때도 같은 원칙이 적용된다.
2. **원격 MCP 연동 시 호환성 확보**:
   - `mcp_config.json` 작성 시 `serverUrl`과 `url`의 클라이언트 버전별 충돌에 대비하여 최신 agy CLI(1.4.0) 환경을 사전 점검한다.
3. **샌드박스 자동 승인 스크립트 작성**:
   - 훅이나 자동화 스크립트에서 백틱이나 `$()`를 사용하면 prefix 매칭이 깨져 승인 모달이 뜨므로, 파이프나 변수 대입을 분리하여 단순 명령줄 형태를 유지해야 한다.

## 언제 이 컴포넌트를 쓰지 않는가
- 깊은 중첩이 허용된다는 이유로 깊은 체인을 설계하지 않는다. 단계마다 요약 손실과 비용이 쌓인다. 나눌지의 판단은 [[subagents]]를 따른다.
- 부모 맥락이 많이 필요한 작업. clean slate라 위임 프롬프트에 다 실어야 한다. 메인 에이전트에서 하는 편이 싸다.
- 권한 규칙만으로 보안 경계를 삼는 경우. exact-match 폴백과 샌드박스 프리셋을 함께 본다.
- Claude Code용 MCP 설정을 그대로 복사하는 경우. 파일 위치와 원격 필드명이 다르다.

## 관련 자료
- [[antigravity-rules-and-hooks]] — Antigravity 규칙 및 라이프사이클 훅
- [[antigravity-skills-and-workflows-migration]] — Dynamic Workflows와 스킬
- [[subagents]] · [[subagent-context-inheritance]] — Claude Code 서브에이전트 정본
- [[mcp]] — Model Context Protocol 기본 사양
- [[antigravity]] · [[capability-matrix]] — 런타임 프로필과 비교표
- [[antigravity-docs-rules-hooks-subagents-mcp-permissions-2026-10-16]] — 공식 사료 대조 원문

## 출처
- https://antigravity.google/docs/subagents/ (공식 웹 문서, 2026-10-16 확인, 2026-12-27 재확인)
- https://antigravity.google/docs/mcp/ (공식 웹 문서, 2026-10-16 확인)
- https://antigravity.google/docs/permissions/ (공식 웹 문서, 2026-10-16 확인)
- `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/mcp_servers.md` (로컬 설치 문서)
- Claude Code 대조: https://code.claude.com/docs/en/sub-agents, https://code.claude.com/docs/en/permissions, https://code.claude.com/docs/en/mcp (원문 .md, 2026-12-27 확인)
