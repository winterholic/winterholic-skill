---
name: antigravity-docs-skills-workflows-context-2026-10-16
topic: Antigravity 공식 문서 백업 — Skills·Workflows Migration·Context (2026-10-16)
category: 99-sources
added: 2026-10-16
source: https://antigravity.google/docs/
tags: [antigravity, primary-source, docs-backup, migration, context]
status: active
revision_note: 2026-12-27 사실 정정 2건을 frontmatter 에 추가했다. 본문은 2026-10-16 시점 기록으로 그대로 둔다.
verification_note: (1) 본문의 "Legacy Workflows 2026-10-19 작동 종료 예정"은 2026-12-27 현재 공식 문서와 다르다. 현재 문서는 "Legacy Markdown workflows are deprecated"이면서 FAQ 에서 "Your existing Markdown workflows keep working while you transition"이라고 쓴다. 10-19 강제 종료 기록은 찾지 못했다(R3:X3, V-R3 #13). 신형은 Dynamic Workflows(App 2.32.0, 2026-11-13)다(R3:X4). (2) 본문의 "~/.agents/skills/ 는 Antigravity 전역 스캔 경로가 아님"은 Antigravity CLI 1.5.16(2026-11-24) 이후 틀렸다. 현재 문서는 ~/.agents/skills/ 를 "Global (cross-tool Agent Skills location; all workspaces)"로 등재한다(R3:X5, V-R3 #13). App 지원 시점은 미확인.
---

# Antigravity 공식 문서 백업 — Skills·Workflows Migration·Context (2026-10-16)

## 핵심 한 줄
2026-10-16에 직접 검증한 Antigravity 공식 문서 3종과 로컬 내장 스킬 문서의 핵심 인용구, 사실 요약, 문서 간 불일치 및 미검증 항목을 압축 보존한 1차 출처 기록이다.

## 본문

### 1. Workflows to skills migration (`spec_verified`)

- **URL**: `https://antigravity.google/docs/migration/workflows-to-skills/`
- **문서 제목 (`<title>`)**: `Workflows to skills migration | Google Antigravity Docs`
- **확인일**: 2026-10-16
- **직접 인용 (Verbatim, 8단어)**:
  > *"Current workflows will stop working on October 19, 2026..."*
- **핵심 사실 요약**:
  - Legacy Workflows(`.agents/workflows/<name>.md`, `~/.gemini/config/workflows/<name>.md`, 단일 파일, 12,000자 제한, 전체 프롬프트 즉시 로드)는 2026-10-19 작동 종료 예정이며 신형 워크플로 시스템 전환 안내가 뒤따를 예정이라고 명시됨.
  - 마이그레이션: `/migrate-workflows` 슬래시 명령을 통해 `.agents/skills/<name>/SKILL.md`로 자동 변환하고 원본은 `<name>.md.bak`으로 보존.
  - 동일한 이름이 존재할 경우 Skill이 Workflow보다 항상 우선함.
- **문서 간 불일치 및 주의점**:
  - 이 문서는 전역 스킬 경로를 `~/.gemini/config/skills/`로 단일화하여 표현하나, 아래 #2(`docs/skills/`) 문서는 CLI 전용 경로(`~/.gemini/antigravity-cli/skills/`)를 별도로 규정함.
  - 예고된 "new workflows system"은 2026-10-16 확인한 공식 문서상 세부 구현 명세가 없고 실행이 미검증된 상태이므로, 이미 작동 중인 것으로 단정하여 기술하지 않음 (`확인 필요`).

---

### 2. Agent skills (`spec_verified`)

- **URL**: `https://antigravity.google/docs/skills/`
- **문서 제목 (`<title>`)**: `Agent skills | Google Antigravity Docs`
- **확인일**: 2026-10-16
- **직접 인용 (Verbatim, 9단어)**:
  > *"Skills follow a progressive disclosure pattern: Discovery ... Activation ... Execution."*
- **핵심 사실 요약**:
  - 디렉터리 번들 구조 (`SKILL.md`, `scripts/`, `examples/`, `resources/`, `references/`).
  - 디렉터리 기본값: `.agents/skills` 기본 사용, `.agent/skills` 하위 호환 유지.
  - Frontmatter: `description` 필수, `name` 선택 (생략 시 디렉터리 이름 사용).
  - 표면별 전역 경로: App은 `~/.gemini/config/skills/`, IDE는 `~/.gemini/config/skills/` (레거시 `~/.gemini/antigravity/skills/` 지원), CLI는 `~/.gemini/antigravity-cli/skills/` 및 `plugins/<name>/skills/`.
  - 스킬 등록 시 CLI 및 UI에서 `/<skill-name>` 슬래시 명령으로 자동 노출.
- **문서 간 불일치 및 주의점**:
  - Antigravity 공식은 `name`이 선택(생략 시 폴더명 폴백)이지만, Claude Code 공식 규격은 `name` 필드 자체를 필수로 요구하며, 사용자 환경의 로컬 검증 도구(`check-skill.py`)는 디렉터리명과의 완전 일치(`name == dirname`)를 검사함.
  - 로컬 홈 디렉터리의 `~/.agents/skills/` 심링크는 Codex 전용이며, Antigravity가 전역 스캔하는 경로가 아님 (Antigravity는 `<workspace-root>/.agents/skills/` 스캔).

---

### 3. Context command (/context) - Antigravity CLI (`spec_verified`)

- **URL**: `https://antigravity.google/docs/cli/commands/context/`
- **문서 제목 (`<title>`)**: `Context command (/context) - Antigravity CLI | Google Antigravity Docs`
- **확인일**: 2026-10-16
- **직접 인용 (Verbatim, 11단어)**:
  > *"The context command shows you a visual breakdown of your token usage..."*
- **핵심 사실 요약**:
  - 시각적 셀 그리드와 토큰 카테고리 구분:
    - `◉` 대화 토큰: User messages, Agent responses, Tool calls.
    - `⛁` 시스템 토큰: System prompt, System tools, System overhead, Rules/Skills/Subagents/Workflows/Plugins, MCP tools, System messages.
    - `□` Free space: 남은 여유 컨텍스트 윈도우.
    - `⊠` Checkpoint buffer: 롤백용 체크포인트 버퍼.
  - 하단 섹션: 활성/요약 체크포인트 수표시 및 Tracked file sections (Knowledge, Artifact, Skill, System 파일 개별 토큰).
  - 세션 관리 명령: `/btw` (사이드 질의, 히스토리 미추가), `/clear` (`/new`), `/fork` (`/branch`), `/rewind`, `/mcp`.

---

### 4. 로컬 내장 스킬 문서 (`local_observed`)

- **경로**: `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/` (`SKILL.md`, `docs/{skills,plugins,json_configs}.md`)
- **확인일**: 2026-10-16
- **핵심 사실 요약**:
  - **로딩 우선순위 5단계**: Workspace Project > Declared Workspace JSON Configs > Global Discovery > Built-in > Global Declared JSON Configs.
  - **중복 제거(Deduplication)**: 해석된 실제 파일 경로(resolved file path) 기준으로 한 턴에 중복 주입 방지.
  - **비표준 경로 등록 (`skills.json`, `plugins.json`)**:
    - `entries`: 스캔할 경로 목록 (1단계 깊이만 스캔).
    - `inherits`: 상속받을 외부 JSON 설정 목록 (`include_only`, `exclude` 패턴 지원).

## 관련 자료
- [[../01-fundamentals/antigravity-harness-architecture]] — 4개 표면 및 로딩 체계
- [[../02-components/antigravity-skills-and-workflows-migration]] — 스킬 구조 및 마이그레이션 절차

## 출처
- https://antigravity.google/docs/migration/workflows-to-skills/
- https://antigravity.google/docs/skills/
- https://antigravity.google/docs/cli/commands/context/
- 로컬 내장 스킬 `agy-customizations` 번들 문서 (2026-10-16 관측)
