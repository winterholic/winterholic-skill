---
name: antigravity-skills-and-workflows-migration
topic: Antigravity Skills 구조와 레거시 Workflows 전환 — deprecated지만 동작, 대체는 Dynamic Workflows
category: 02-components
added: 2026-10-16
last_verified: 2026-12-27
volatility: runtime
source: https://antigravity.google/docs/migration/workflows-to-skills/ · https://antigravity.google/docs/skills/ · https://antigravity.google/docs/dynamic-workflows/ (HTML 원문 직접 수신, 2026-12-27) · R3:X3, X4, X5 · V-R3 #13
tags: [antigravity, skills, workflows, dynamic-workflows, migration, agents-skills, cross-tool]
status: revised-2026-12-27
revision_note: "2026-10-19 작동 종료 예정"을 현행 공식 문구로 정정했다. 레거시 Markdown workflows는 deprecated이지만 계속 동작하고(강제 종료 증거 미발견), 신형은 Dynamic Workflows다. ~/.agents/skills가 공식 교차 도구 전역 경로로 등재된 사실을 반영해 "Antigravity는 ~/.agents를 스캔하지 않는다"는 서술을 폐기했다. frontmatter(name 선택, disable-slash-command), 크기·예산 한도, 전역 workflows 경로를 고쳤다. 2026-12-27 감사 반영: 스킬 크기·예산 수치를 antigravity 요약표로 옮기고 동작만 남겼다. Claude Code listing 1%도 링크로 바꿨다(A2#5·#7).
verification_note: skills, workflows-to-skills, dynamic-workflows 페이지는 2026-12-27 HTML 원문으로 대조했다. IDE 표면과 로컬 agy 내장 문서는 다시 대조하지 않았다.
---

# Antigravity Skills 구조와 레거시 Workflows 전환

## 핵심 한 줄
Antigravity의 레거시 Markdown workflows는 deprecated이지만 지금도 동작한다. 단계형 지시는 Agent Skills(`.agents/skills/<name>/SKILL.md`)로, 다중 에이전트 조율은 Dynamic Workflows(`/run-workflow`)로 옮기는 것이 공식 경로다. 2026-10-19 강제 종료는 확인되지 않았다.

## 1. 레거시 Workflows의 현재 상태
- 공식 문구: "Legacy Markdown workflows are deprecated." FAQ "Will my workflows stop working immediately?"에 "No. Your existing Markdown workflows keep working while you transition." [Official Doc · workflows-to-skills · 2026-12-27, R3:X3, V-R3 #13].
- 같은 페이지의 팁: "The new workflows system is Dynamic Workflows."
- 2026-10-16 판이 적은 "2026-10-19부로 작동 종료 예정" 문구는 현재 페이지에서 찾을 수 없다. App changelog 2026-10-15에서 10-22 항목에도 workflows 종료 기록이 없다(R3:X3). 따라서 "종료됐다"도 "10-19에 끊긴다"도 쓰지 않는다. 쓸 수 있는 사실은 "deprecated, 동작 지속, 대체 경로 존재"다.
- 마이그레이션은 계속 권장된다. 이유는 컨텍스트 적재 방식이다. workflow는 호출 시 파일 전체를 넣고, 스킬은 이름·설명만 먼저 넣고 본문은 필요할 때 읽는다.

| 구분 | Legacy Workflows | Agent Skills |
|---|---|---|
| 형태 | 단일 `.md` | 디렉터리 번들(`SKILL.md`, references, scripts 등) |
| 워크스페이스 경로 | `.agents/workflows/<name>.md` | `.agents/skills/<name>/SKILL.md` |
| 전역 경로 | `~/.gemini/config/global_workflows/<name>.md` | 아래 2절 표 |
| 컨텍스트 적재 | 호출 시 전체 | 점진 공개 |
| 이름 충돌 | | 같은 이름이면 스킬이 우선 |

### 옮기는 방법
1. Antigravity App에서 `/migrate-workflows`를 실행하면 workflow를 읽어 스킬을 만든다. 원본은 `.bak`로 백업된다(2026-10-16 확인).
2. 수동: `.agents/skills/<name>/`을 만들고 본문을 `SKILL.md`로 옮긴 뒤 `description`을 쓴다. 긴 본문은 `references/`로 빼서 링크한다.
3. 여러 에이전트를 조율하던 workflow는 스킬이 아니라 Dynamic Workflows가 대상이다.

## 2. Agent Skills: 경로, frontmatter, 한도
### 전역·워크스페이스 경로 [Official Doc · skills · 2026-12-27]
| 표면 | 워크스페이스 | 전역 |
|---|---|---|
| App | `<repo>/.agents/skills/`(상위 폴더를 저장소 루트까지 탐색) | `~/.gemini/config/skills/`(우선), `~/.agents/skills/`("cross-tool Agent Skills location") |
| CLI | 위와 같음 | 위 둘에 더해 `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/`(App은 읽지 않음) |
| IDE | `<repo>/.agents/skills/` | `~/.gemini/config/skills/`, 레거시 `~/.gemini/antigravity/skills/` |

- `~/.agents/skills/`는 CLI 1.5.16(2026-11-24) changelog에 user-global 스킬 탐색으로 추가됐고, 현재 App 문서 표에도 있다 [R3:X5, V-R3 #13]. 같은 이름이면 `~/.gemini/config/skills/`가 이긴다.
- 같은 경로를 Codex(`$HOME/.agents/skills`), Grok Build, Copilot, OpenCode도 읽는다. Claude Code 문서에는 `.agents/skills`가 없고 메모리 문서는 `.agents/` 아래를 읽지 않는다고 명시한다 [R3:C4, X10, X14, X18, X19]. 따라서 `~/.agents/skills/`는 Claude Code 외 여러 런타임이 공유하는 교차 경로이고, Claude Code에는 별도 연결이 필요하다. 비교는 [[capability-matrix]], 이식 전략은 [[harness-portability]].
- 2026-10-16 판의 "Antigravity는 `~/.agents/`를 전역 스캔하지 않는다"는 CLI 1.5.16 이후 틀린 서술이다.
- 스캔은 `skills/` 아래 한 단계다. 다른 위치는 `.agents/skills.json` 또는 `~/.gemini/config/skills.json` 발견 매니페스트로 등록한다. `<package>/<version>/SKILL.md` 형태의 버전 디렉터리도 지원한다.

### frontmatter
| 필드 | 필수 | 내용 |
|---|---|---|
| `name` | 아니오 | 소문자·하이픈. 없으면 폴더명 |
| `description` | 예 | 무엇을 하고 언제 쓰는지. 에이전트가 적용 여부를 판단하는 근거 |
| `disable-slash-command` | 아니오 | true면 `/` 메뉴와 `/<skill-name>` 호출을 숨기고 자동 사용은 유지 |

Claude Code도 `name`은 선택이다(기본은 디렉터리명). 2026-10-16 판의 "Claude Code는 name 필수"는 틀렸다. 여러 런타임과 사용자 정적 검사(`name == dirname`)를 모두 통과하려면 `name`을 디렉터리명과 같게 명시하는 편이 안전하다는 결론은 유지한다.

### 크기와 예산
현행 값은 [[antigravity]] 요약표에 둔다. 여기서는 동작만 적는다.
- 파일 한 번 읽기에 상한이 있다. 넘으면 추가 읽기가 필요하고 놓칠 위험이 있으니 중요한 내용을 앞에 둔다.
- 선로딩 본문도 상한을 넘으면 frontmatter 뒤 본문을 잘라 앞부분만 남긴다.
- 사용자 스킬은 커스텀 서브에이전트, workflows, MCP 도구와 커스터마이징 예산을 공유한다(rules 예산과 별개). 넘으면 가장 큰 항목부터 이름만 남긴다.
- 권장선(Agent Skills 표준): name 64자, description 1,024자, 본문 500줄 미만.

Claude Code의 listing 예산(덜 쓰는 스킬부터 탈락, 값은 [[claude-code]])과는 축출 순서가 다르다. Antigravity는 큰 항목부터 줄인다. Claude Code 쪽은 [[skills]].

## 3. Dynamic Workflows
[Official Doc · dynamic-workflows · 2026-12-27, R3:X4]
- 에이전트가 짧은 Python 스크립트를 써서 여러 에이전트를 `parallel()`과 `pipeline()`으로 조율한다. App 2.32.0(2026-11-13), CLI `run_workflow` 1.5.9.
- 각 에이전트는 별도 대화에서 돌고 JSON Schema에 맞는 구조화 결과를 돌려준다. 에이전트는 스크립트도 서로도 보지 못하므로 스크립트가 각 프롬프트에 필요한 것을 다 넣어야 한다.
- 실행 전 스크립트를 보여 주고 승인을 받는다(Turbo 같은 프리셋이면 생략).
- Claude Code의 Dynamic Workflows(JavaScript, Workflow 도구)와 같은 범주다. 계획을 코드로 옮기고 중간 결과를 메인 컨텍스트 밖에 둔다. 언제 쓸지는 [[subagents]].

## 언제 이 컴포넌트를 쓰지 않는가
- 레거시 workflow를 새로 만들지 않는다. deprecated다. 단계형 지시는 스킬로 쓴다.
- 짧고 상시 필요한 규칙은 스킬이 아니라 rules나 AGENTS.md가 맞다([[antigravity-rules-and-hooks]]).
- 조각이 서로 의존하거나 같은 파일을 고치는 작업에 Dynamic Workflows를 쓰지 않는다. 각 에이전트가 서로를 보지 못한다.
- Claude Code와 같은 스킬 폴더를 공유하려고 `~/.agents/skills/`만 믿지 않는다. Claude Code는 그 경로를 읽지 않는다.

## 관련 자료
- [[antigravity-harness-architecture]] · [[antigravity]] · [[capability-matrix]] · [[harness-portability]]
- [[antigravity-rules-and-hooks]] · [[antigravity-subagents-mcp-permissions]]
- [[skills]] · [[subagents]] · [[progressive-disclosure]] · [[cross-harness-confusion-anti-patterns]]
- [[antigravity-docs-skills-workflows-context-2026-10-16]]: 2026-10-16 공식 문서 인용(역사)

## 출처
- Workflows to skills migration, https://antigravity.google/docs/migration/workflows-to-skills/ (2026-12-27 HTML 원문): deprecated, keep working, Dynamic Workflows, global_workflows 경로
- Agent skills, https://antigravity.google/docs/skills/ (2026-12-27 HTML 원문): 경로, frontmatter, 한도
- Dynamic Workflows, https://antigravity.google/docs/dynamic-workflows/ (2026-12-27 HTML 원문)
- Antigravity changelog(App 2.32.0, CLI 1.5.9, 1.5.16) [R3:X4, X5, V-R3 #13]
- 런타임 교차 경로 [R3:C4, X10, X14, X18, X19, V-R3 #15]
- 로컬 내장 문서(2026-10-16 관측): `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/skills.md`
