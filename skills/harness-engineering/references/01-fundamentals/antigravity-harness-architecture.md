---
name: antigravity-harness-architecture
topic: Google Antigravity 하네스 아키텍처 — 4개 표면·5계층 로딩·관측 체계
category: 01-fundamentals
added: 2026-10-16
source: https://antigravity.google/docs/cli/commands/context/ · 내장 agy-customizations SKILL.md
tags: [antigravity, architecture, surfaces, loading-priority, context-observability]
last_verified: 2026-12-27
volatility: runtime
status: revised-2026-12-27
revision_note: 2026-12-27 사실 정정만 했다. Gemini CLI 소비자 서비스 2026-06-18 종료, ~/.agents/skills 전역 경로(CLI ≥1.5.16), agy 1.4.0은 2026-10-16 로컬 관측 값이라는 점, workflows 종료 서술의 현행 상태를 반영했다. 변경점 상세는 09-runtime-profiles/antigravity 로 보낸다. 2026-12-27 감사 반영: hook 이벤트 수를 antigravity 프로파일 링크로 바꾸고 현행 수치 정본이 그쪽임을 명시했다(A2#7).
verification_note: 정정 근거는 R3:X1·X2·X3·X5와 V-R3#12·#13(2026-12-27 원문 대조)이다. 5계층 로딩 우선순위, /context 패널 구성, 4개 표면 구조는 이번에 다시 확인하지 않았다(2026-10-16 spec_verified·local_observed 그대로).
---

# Google Antigravity 하네스 아키텍처 — 4개 표면·5계층 로딩·관측 체계

> 2026-10-16 이후 변경점과 현행 수치(rules 한도, hook 이벤트 수, 중첩 깊이, 스킬 경로)의 정본은 [[antigravity]] 런타임 프로파일이다. 이 문서는 표면·로딩·관측 체계의 구조를 해설한다.

## 핵심 한 줄
Google Antigravity는 4개 실행 표면(App 2.0, CLI agy, IDE, Python SDK)에 걸쳐 5단계 로딩 우선순위와 파일 경로 기반 중복 제거를 적용하며, `/context` 패널과 전용 슬래시 명령으로 컨텍스트를 관측·관리하는 에이전틱 실행 하네스다.

## 본문

### 1. Antigravity 4개 실행 표면 (Surfaces)

Antigravity는 단일 CLI가 아닌 4가지 형태로 제공되는 통합 에이전틱 하네스다 (`spec_verified`, `local_observed`). 모델이 Claude이든 Gemini이든 실행 하네스가 Antigravity라면 에이전트의 생명주기, 파일 로딩, 권한 통제는 Antigravity 규격을 따른다 (**Model ≠ Execution Harness 원칙**).

| 실행 표면 | 기반 기술 및 위치 | 주요 상호작용 방식 | 커스터마이징 반영 경로 |
|---|---|---|---|
| **App 2.0** | Electron 데스크톱 앱 | Left-hand Sidebar (프로젝트·스케줄 태스크), Chat Canvas, `@` 멘션, 미디어 드롭 | `~/.gemini/config/` (글로벌), `<repo>/.agents/` (프로젝트) |
| **CLI (`agy`)** | 경량 터미널 TUI (`agy --version 1.4.0`은 2026-10-16 로컬 관측 값. changelog상 CLI는 이후 1.5.x로 올라갔다, R3:X5·X7) | 터미널 대화, 단축키(`Alt+J`, `Ctrl+K`), 슬래시 명령, `/context` 패널 | `~/.gemini/antigravity-cli/` 및 `~/.gemini/config/`, `<repo>/.agents/` |
| **IDE** | VS Code 기반 독립 IDE | 인라인 코드 렌즈, 시각적 Diff 오버레이, 탭 자동완성(Autocomplete/Supercomplete), 사이드바 에이전트 | `~/.gemini/config/` (레거시 `~/.gemini/antigravity/` 포함), `<repo>/.agents/` |
| **Python SDK** | `google-antigravity` (PyPI 배포 라이브러리) | `Agent(LocalAgentConfig)` 비동기 컨텍스트 매니저, 스트리밍 토큰·생각(`thoughts`)·도구 호출 파이프라인 | `<repo>/.agents/` 자동 발견, 명시적 설정 객체 주입 |

#### 하네스 핵심 컴포넌트 매핑

Antigravity의 5대 기본 커스터마이징 및 실행 통제 계층은 다음과 같이 구성된다:
- **Rules**: `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md` (상시 지침 및 파일 glob/트리거 기반 모듈식 규칙)
- **Skills**: `.agents/skills/<name>/SKILL.md` (3단계 Progressive Disclosure 절차서)
- **Plugins**: `.agents/plugins/<name>/plugin.json` (Skills, Rules, Hooks, MCP를 하나로 묶은 배포 패키지)
- **Hooks**: `.agents/hooks.json`, `~/.gemini/config/hooks.json` (라이프사이클 이벤트 결정론적 가드, 현행 이벤트 목록은 [[antigravity]])
- **MCP Servers**: `.agents/mcp_config.json`, `~/.gemini/config/mcp_config.json` (외부 도구 표준 연동)
- **Subagents**: `invoke_subagent`, `define_subagent` (격리 워크스페이스 및 독립 컨텍스트 태스크 분할)
- **Permissions & Sandbox**: `action(target)` 규칙, macOS/Linux 내장 터미널 샌드박스, `Deny > Ask > Allow` 우선순위

---

### 2. Google 제품군 혼동 방지 (Product Boundary)

Antigravity는 오픈소스 도구 및 클라우드 플랫폼과 엄격히 구분된다. 이를 혼동하면 설정 파일 위치와 CLI 인자가 완전히 어긋나게 된다.

```
[구분해야 할 제품군 경계]
├── Google Antigravity (App 2.0, CLI agy 1.4.0, IDE, Python SDK)
│   └── .agents/, ~/.gemini/config/, ~/.gemini/antigravity-cli/ 사용
├── Gemini CLI (오픈소스 CLI. 소비자 대상 서비스는 2026-06-18 종료, Antigravity CLI가 승계)
│   └── gemini-extension.json 매니페스트 사용 (Antigravity 플러그인과 다름)
├── Gemini API SDK (google-genai)
│   └── 원시 LLM 호출용 Python/TS SDK (하네스 런타임 없음)
└── Google Cloud Vertex AI Agent Platform
    └── GCP 클라우드 기반 엔터프라이즈 에이전트 엔진 (Vertex Agent Engine)
```

- **Gemini CLI 서비스 종료(2026-12-27 정정)**: Gemini CLI와 Gemini Code Assist IDE 확장은 Google AI Pro·Ultra와 무료 개인 사용자 요청 처리를 2026-06-18에 중단했다. 유료 API 키와 Enterprise 경로는 유지된다. Antigravity CLI가 Agent Skills·Hooks·Subagents·Extensions를 승계하며 1:1 기능 동등성은 처음부터 보장되지 않는다고 공식 공지가 밝힌다 [공식 블로그 · 2026-05-19 · R3:X1, V-R3#12]. `agy plugin import gemini`로 확장을 플러그인으로 옮긴다 [R3:X2].
- **Antigravity vs Gemini CLI**: Gemini CLI는 `gemini-extension.json`을 쓰는 별개 도구다. Antigravity의 `agy plugin install`이 이를 가져올 때 일부 스테이징을 지원하지만, 네이티브 플러그인은 `plugin.json`을 사용한다.
- **Antigravity Python SDK vs `google-genai`**: `google-antigravity`는 내장 런타임 바이너리와 도구 루프, 샌드박스, 훅을 포함하는 하네스 SDK이며, 단순 API 래퍼가 아니다.

---

### 3. 커스터마이징 발견 위치 및 5계층 로딩 우선순위 (Loading Priority)

Antigravity는 현재 작업 디렉터리(CWD)에서 리포지토리 루트(`.git`이 있는 위치)까지 상향 탐색하며 커스터마이징을 발견한다 (`spec_verified`, `local_observed`).

#### 발견 디렉터리
1. **워크스페이스 프로젝트**: `<repo>/.agents/` (하위 호환: `.agent/`, `_agents/`, `_agent/`)
2. **글로벌 디렉터리**: `~/.gemini/config/` (모든 표면 공통)
   - 2026-12-27 정정: CLI 1.5.16(2026-11-24)부터 `~/.agents/skills/`도 교차 도구 전역 스킬 위치로 발견한다. 같은 이름이면 `~/.gemini/config/skills/`가 우선한다. App의 지원 시점은 미확인이다 [공식 문서 · R3:X5, V-R3#13].
3. **CLI 전용 디렉터리**: `~/.gemini/antigravity-cli/` (CLI 전용 설정 및 규칙/스킬)

#### 로딩 우선순위 5단계 (높음 → 낮음)
동일한 이름의 스킬이나 규칙이 충돌할 경우 아래 우선순위에 따라 상위 항목이 하위를 덮어쓴다:

```
[1단계] Workspace Project (CWD부터 Git Root까지 계층적 상향 탐색)
   ▼
[2단계] Declared Workspace JSON Configs (.agents/skills.json, .agents/plugins.json)
   ▼
[3단계] Global Discovery (~/.gemini/config/)
   ▼
[4단계] Built-in Customizations (어플리케이션 번들 내장 스킬)
   ▼
[5단계] Global Declared JSON Configs (~/.gemini/config/skills.json 등)
```

#### 파일 경로 기준 중복 제거 (Deduplication)
규칙(`Rules`)과 스킬은 해석된 실제 파일 경로(resolved file path) 기준으로 중복 제거된다. 심링크나 중복 glob 매칭이 발생하더라도 한 번의 대화 턴에 동일 파일 내용이 두 번 주입되지 않는다.

---

### 4. CLI `/context` 관측 체계와 컨텍스트 관리 (Observability)

Antigravity CLI(`agy`)는 파일이 디스크에 존재하는 것과 실제로 컨텍스트에 로드된 것을 명확히 구분할 수 있도록 `/context` 패널을 제공한다 (`spec_verified`).

#### Context Usage 패널 구성
`/context`를 실행하면 시각적 셀 그리드와 카테고리별 토큰 상세가 표시된다:
- `◉` **대화 토큰**: User messages, Agent responses, Tool calls
- `⛁` **시스템 및 커스터마이징 토큰**: System prompt, System tools, System overhead, **Rules, Skills, Subagents, Workflows, and Plugins**, MCP tools, System messages
- `□` **Free space**: 현재 모델의 최대 컨텍스트 윈도우 중 남은 여유 공간
- `⊠` **Checkpoint buffer**: 체크포인트 저장을 위해 보존되는 버퍼

#### 하단 섹션 상세
1. **Checkpoints**: 활성 체크포인트 및 과거 요약본 상태 표시 (`/rewind`로 이전 턴 롤백 가능).
2. **Tracked file sections**: 주입된 Knowledge, Artifact, Skill 파일별 개별 토큰 비용 표시. 자동 감지된 `~/.gemini/GEMINI.md`, `.agents/rules/*.md` 등의 시스템 파일 목록 노출.

#### 장기 세션 관리 명령
- `/btw <질문>`: 사이드 질문을 수행하며, 메인 대화 히스토리에 기록을 남기지 않아 컨텍스트 오염을 방지한다.
- `/clear` (또는 `/new`): 세션 컨텍스트를 초기화한다.
- `/fork` (또는 `/branch`): 현재 대화 상태를 분기하여 새 세션을 연다.
- `/rewind`: 최근 체크포인트 시점으로 대화를 되돌린다.
- `/mcp`: 불필요한 MCP 서버를 비활성화하여 도구 정의 스키마 오버헤드를 줄인다.
- 관련 상태 조회: `/rules`, `/skills`, `/hooks`, `/artifact`.

---

### 5. 근저 학술 물리 및 설계 원칙

> **근저 학술 물리**: [[../07-llm-theory/harness-structure-vs-prose]] · [[../07-llm-theory/context-rot-length-vs-performance]]

- **구조화된 파일 분리**: 5계층 로딩과 progressive disclosure는 프롬프트 비대화로 인한 어텐션 분산(Attention Distraction)과 성능 감퇴(Context Rot)를 물리적으로 방어하는 기제다.
- **관측 가능성(Observability)**: 파일이 존재한다고 가정하지 않고 `/context`와 `Tracked file sections`를 통해 실제 소비 토큰을 검증하는 것이 하네스 엔지니어링의 기본 원칙이다.

## 관련 자료
- [[../02-components/antigravity-skills-and-workflows-migration]] — Antigravity 스킬 구조와 레거시 workflows 전환. 2026-12-27 기준 레거시 workflows는 deprecated지만 계속 동작하며, 10-19 강제 종료는 증거를 찾지 못했다(R3:X3). 신형은 Dynamic Workflows([[antigravity]])
- [[antigravity]] — 2026-10-16 이후 변경점 런타임 프로파일
- [[../02-components/antigravity-rules-and-hooks]] — Rules 모듈화와 Hook 계약
- [[../02-components/antigravity-subagents-mcp-permissions]] — 격리 서브에이전트, MCP, 샌드박스 권한
- [[12-standard-components]] — 구성 요소 진단 체크리스트와 Claude Code 매핑
- [[../99-sources/antigravity-docs-skills-workflows-context-2026-10-16]] — 1차 출처 및 원문 인용

## 출처
- **공식 문서 (`spec_verified`, 2026-10-16)**:
  - https://antigravity.google/docs/cli/commands/context/ (`Context command (/context) - Antigravity CLI`)
  - https://antigravity.google/docs/skills/ (`Agent skills | Google Antigravity Docs`)
- **로컬 내장 스킬 문서 (`local_observed`, 2026-10-16)**:
  - `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/SKILL.md`
  - `~/.gemini/antigravity-cli/builtin/skills/antigravity_guide/SKILL.md` 및 `references/{cli,ide,app,sdk}.md`
