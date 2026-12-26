---
name: antigravity
topic: Google Antigravity 런타임 프로파일: 현행 값 canonical 요약표(지시 파일·rules 한도·hook·서브에이전트·스킬 경로, 값별 확인일)와 2026-10-16 이후 변경점(workflows deprecated지만 동작, Dynamic Workflows, ~/.agents/skills, Gemini CLI 승계)
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: https://antigravity.google/changelog/ · https://antigravity.google/docs/skills/ · https://antigravity.google/docs/migration/workflows-to-skills/ · https://antigravity.google/docs/dynamic-workflows/
tags: [antigravity, agy, runtime, workflows, dynamic-workflows, agents-skills, gemini-cli, goal]
status: active
verification_note: 변경점 절의 근거는 R3가 원문으로 수집하고 V-R3#12·#13이 2026-12-27에 원문 대조한 claim이다. 현행 값 요약표의 rules·hooks·subagents·skills 값은 2026-12-27 감사 반영 때 antigravity.google/docs 의 rules·hooks·subagents·skills 페이지 HTML을 직접 받아 대조했다. permissions·mcp 페이지와 로컬 agy 문서는 다시 대조하지 않았다. App이 ~/.agents/skills를 읽기 시작한 버전, 2026-10-19 workflows 종료 공지 원문, 5계층 로딩 우선순위의 현행 여부는 미확인이다.
revision_note: 2026-12-27 감사 반영: 현행 값 canonical 요약표(지시 파일·rules 한도·hook·서브에이전트·스킬 경로·예산, 값별 확인일)를 추가하고 rules·hooks·subagents·skills 문서 HTML을 직접 받아 대조했다(A2#7). 이미 정정된 파일을 가리키던 '정정 대상' 표를 정정 이력 한 단락으로 바꿨다(A1 F9).
---

# Google Antigravity 런타임 프로파일

## 핵심 한 줄
Antigravity 현행 값의 정본은 아래 요약표다. 2026-10-16 기록 이후 바뀐 것은 셋이다. 레거시 Markdown workflows는 deprecated지만 계속 동작하고(10-19 강제 종료는 증거 미발견), 신형은 Python 스크립트로 에이전트를 조정하는 Dynamic Workflows이며, CLI 1.5.16부터 `~/.agents/skills`가 교차 도구 전역 스킬 경로로 공식 등재됐다.

## 이 문서의 범위
**Antigravity의 현행 수치·경로는 이 문서의 요약표가 정본이다.** 다른 문서는 값을 복제하지 않고 이 문서로 링크한다. 해설과 설계 함의는 컴포넌트 문서에 있다. 표면 구조(App·CLI·IDE·Python SDK)와 `/context` 관측 체계는 [[antigravity-harness-architecture]], Rules·Hooks 계약은 [[antigravity-rules-and-hooks]], 서브에이전트·MCP·권한은 [[antigravity-subagents-mcp-permissions]], 스킬 구조와 workflows 이전은 [[antigravity-skills-and-workflows-migration]]. 모델이 Claude여도 실행 하네스가 Antigravity면 Antigravity 규격을 따른다.

## 현행 값 요약표 (canonical)
확인일이 2026-12-27인 행은 공식 문서 HTML 원문을 직접 받아 해당 절을 읽은 값이다. 그보다 이른 날짜는 그 뒤 재대조하지 않았다.

| 축 | 현행 값 | 확인일 · 근거 |
|---|---|---|
| 지시 파일 | `GEMINI.md`, `AGENTS.md`(frontmatter 선택, 깨져도 fail open), `.agents/rules/*.md`. 상위에서 하위 디렉터리로 누적 로드 | 2026-12-27 · docs/rules |
| rules frontmatter | `.agents/rules/*.md`는 `trigger` 필수. 누락·인식 불가 값이면 경고 없이 버린다 | 2026-12-27 · docs/rules |
| rules 스캔 깊이 | `.agents/rules/` 바로 아래 한 단계. 하위 폴더는 `.agents/rules.json`에 등록해야 읽는다 | 2026-12-27 · docs/rules |
| rules 파일당 한도 | 24KB(24,000바이트, `@[label](path)` 확장 뒤). 넘으면 줄 경계에서 자른다 | 2026-12-27 · docs/rules |
| rules 합계 예산 | 활성 전역·`always_on` 규칙 합계 20,000토큰. 넘으면 큰 파일부터 `- <path>: <description>` 포인터로 강등. 내장 플러그인 규칙은 면제 | 2026-12-27 · docs/rules |
| hook 이벤트(네이티브) | 6종: `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`. 입출력 필드는 camelCase | 2026-12-27 · docs/hooks |
| hook 이벤트(이식형) | Agent Plugins 1.1.0 형식은 5종: `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop` | 2026-12-27 · [[antigravity-rules-and-hooks]] 재대조 기록 |
| PreToolUse decision | 6종(`allow`, `auto_approve`, `deny`, `ask`, `force_ask`, `deny_unless_prior_grant`). 현행 CLI가 6종 모두 받는지는 확인 필요 | 2026-12-27 · docs/hooks |
| 서브에이전트 컨텍스트 | 대화 히스토리 미상속(clean slate). 워크스페이스 `inherit`(기본)·`branch`·`share` | 2026-12-27 · docs/subagents |
| 서브에이전트 중첩 | 주 에이전트 아래 최대 10단계, 강제 적용 | 2026-12-27 · docs/subagents |
| 서브에이전트 동시 실행 | 문서에서 한도 미발견 | 확인 필요 |
| 스킬 워크스페이스 경로 | `<repo>/.agents/skills/<name>/SKILL.md`, `skills/` 아래 한 단계 스캔. 다른 위치는 `skills.json` 매니페스트 | 2026-12-27 · docs/skills |
| 스킬 전역 경로 | `~/.gemini/config/skills/`(우선), `~/.agents/skills/`(교차 도구 경로, CLI ≥1.5.16). CLI는 `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/`도 읽는다. App이 `~/.agents/skills`를 읽기 시작한 버전은 미확인 | 2026-12-27 · docs/skills, CLI changelog 1.5.16 |
| 스킬 크기 | 한 번 읽기 800줄 또는 46,080바이트. 선로딩 본문 24KB 초과분 절단 | 2026-12-27 · docs/skills |
| 커스터마이징 예산 | 사용자 스킬·커스텀 서브에이전트·workflows·MCP 도구가 20,000토큰 공유(rules 예산과 별개). 넘치면 큰 항목부터 이름만 남김 | 2026-12-27 · docs/skills |
| 레거시 workflows | deprecated, 동작 지속. 단일 파일 12,000자. 신형은 Dynamic Workflows | 2026-12-27 · R3:X3·X4, V-R3#13 (12,000자는 2026-10-16 기록) |
| 로딩 우선순위 | 5계층(워크스페이스 → 선언형 워크스페이스 JSON → 전역 발견 → 내장 → 전역 선언형 JSON) | 2026-10-16 · [[antigravity-harness-architecture]], 현행 여부 미확인 |
| 장기 실행 | `/goal` 반복 상한 없음 | R3:X6 |

## 변경점 1: workflows
- 현재 문서: "Legacy Markdown workflows are deprecated." FAQ: "No. Your existing Markdown workflows keep working while you transition." [R3:X3, V-R3#13].
- "2026-10-19 종료" 문구는 현재 페이지와 App changelog(2026-10-15에서 10-22 항목)에서 찾지 못했다. 증거 미발견이지 종료가 없었다는 증거는 아니다 [R3:X3].
- **Dynamic Workflows**(`/run-workflow`): 에이전트가 짧은 Python 스크립트를 써서 `parallel()`·`pipeline()`으로 여러 에이전트를 조정한다. 각 에이전트는 별도 대화이고 JSON Schema 구조화 결과를 반환하며 서로와 스크립트를 보지 못한다. 스크립트는 실행 전 승인. App 2.32.0(2026-11-13), CLI `run_workflow` 도구 1.5.9(2026-11-14) [R3:X4, V-R3#13]. Claude Code의 dynamic workflows와 같은 범주지만 스크립트 API는 런타임 전용이라 이식되지 않는다.

## 변경점 2: 스킬 경로
- `~/.agents/skills/`가 "Global (cross-tool Agent Skills location; all workspaces)"로 공식 등재됐다. 같은 이름이면 `~/.gemini/config/skills/`가 우선한다. CLI 1.5.16(2026-11-24) changelog: "discovery of user-global skills in ~/.agents/skills" [R3:X5, V-R3#13].
- App(데스크톱)이 이 경로를 읽기 시작한 버전은 미확인이다. gcli-migration 표에는 아직 이 경로가 없다(문서 간 불일치).
- 기존 코퍼스의 "`~/.agents/skills`는 Antigravity가 자동 발견하지 않는다"는 CLI 1.5.16 이상에서 무효다. 단, Claude Code는 이 경로를 읽지 않는다([[claude-code]]).

## 변경점 3: Gemini CLI 승계
- Gemini CLI와 Gemini Code Assist IDE 확장은 Google AI Pro·Ultra와 무료 개인 사용자 요청 처리를 2026-06-18에 중단했다. 유료 API 키와 Enterprise 경로는 유지된다. Antigravity CLI가 Agent Skills·Hooks·Subagents·Extensions(플러그인으로)를 승계한다. "there won't be 1:1 feature parity right out of the gate" [R3:X1, V-R3#12].
- 이전 방법: Antigravity CLI는 GEMINI.md·AGENTS.md 규칙을 그대로 쓰고, `agy plugin import gemini`로 확장을 플러그인으로 바꾼다(레거시 commands는 스킬로). 워크스페이스 스킬은 `.gemini/skills/`에서 `.agents/skills/`로 옮긴다. MCP `httpUrl`·`sseUrl`은 미지원이고 `serverUrl`을 쓴다 [R3:X2].
- Gemini CLI 오픈소스 저장소의 현재 상태는 미확인이다.

## 그 밖의 변경 (changelog 요약 수준)
- `/goal`: 정지를 막고 자기 감사를 요구하며 증거 기반 완료를 본다. "there's no iteration cap". 서브에이전트 대기 중에는 강제 지속하지 않고 권한은 바꾸지 않는다 [R3:X6]. 반복 상한이 없으므로 예산 가드는 하네스 몫이다.
- `/compact`(App 2.24.0, 2026-10-15), Stop hook `continuation_active`(CLI 1.5.6), PostToolUse `overwriteResult`(CLI 1.5.21), OpenTelemetry 내보내기(App 2.39.0), workspace trust 출시 시작(App 2.43.0), AGENTS.md 안 `@path` 참조 [R3:X7]. 세부 스펙은 미열람.
- Rules 예산은 유지됐다(값은 위 요약표) [R3:X7].

## 정정 이력
2026-10-16 판 코퍼스에 있던 `~/.agents/skills` 미발견, 2026-10-19 workflows 종료, Gemini CLI 오픈소스 커뮤니티 CLI 서술은 2026-12-27 개정에서 각 소유 문서가 정정을 마쳤다. 정정 내용은 각 문서의 revision_note에 있다.

## 관련 자료
- [[antigravity-harness-architecture]] — 표면·로딩·관측 체계(안정 사실)
- [[google-gemini-models]] — Antigravity에서 도는 모델
- [[capability-matrix]] — 런타임 비교
- [[cross-harness-confusion-anti-patterns]] — 혼동 안티패턴

## 출처
- Workflows to skills migration — https://antigravity.google/docs/migration/workflows-to-skills/ (R3:X3, V-R3#13)
- Dynamic Workflows — https://antigravity.google/docs/dynamic-workflows/ (R3:X4)
- Agent skills — https://antigravity.google/docs/skills/ (R3:X5, V-R3#13)
- Changelog — https://antigravity.google/changelog/ (R3:X4·X5·X7)
- Migrating from Gemini CLI — https://antigravity.google/docs/cli/gcli-migration/ (R3:X2)
- Transitioning Gemini CLI to Antigravity CLI — https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (2026-05-19, V-R3#12 원문 대조)
- Goal command — https://antigravity.google/docs/commands/goal/ (R3:X6)
- Rules · Hooks · Subagents · Agent skills — https://antigravity.google/docs/rules/ , /docs/hooks/ , /docs/subagents/ , /docs/skills/ (2026-12-27 HTML 원문 직접 수신, 요약표 대조)
