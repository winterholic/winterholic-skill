---
name: capability-matrix
topic: 런타임 기능 비교표(Claude Code·Codex·Antigravity·Grok Build·Copilot·OpenCode), 셀마다 근거 ID
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: R3 Capability Matrix 초안 + V-R3 정정 + Claude Code 공식 문서 직접 확인(2026-12-27)
tags: [capability-matrix, cross-runtime, portability, skills, hooks, subagents, agents-md]
status: active
verification_note: Claude Code 열은 작성자가 2026-12-27에 공식 문서·CHANGELOG로 직접 확인했다. 나머지 열은 R3 docs-page claim이며 V-R3가 일부(C2·C5·C7·X1·X5·X11·X19)를 원문 대조했다. "미확인" 셀은 조사하지 않았거나 문서에서 찾지 못한 것이다.
revision_note: 2026-12-27 감사 반영: 관측(OTel) 행 Claude Code 셀을 R6-20~22 공식 문서 claim으로 채웠다(A1 F8).
---

# 런타임 기능 비교표

## 핵심 한 줄
여러 런타임에 같은 하네스를 둘 때 가장 크게 갈리는 축은 AGENTS.md 해석(누적 대 nearest), 스킬 트리거 신호(description 노출 여부), hook 이벤트 이름과 신뢰 모델, 서브에이전트의 지시 상속 기본값이다. 셀의 괄호는 근거 ID다.

## 읽는 법
- 지원 / 부분 / 미지원 / 미확인. 괄호 안 근거: `R2:Dn`·`R3:Xn` 등은 연구 claim, `V-R3#n`은 독립 검증, `CC문서`는 작성자가 2026-12-27에 code.claude.com 문서·CHANGELOG를 직접 확인한 것.
- 세부와 버전 조건은 각 프로파일에 있다: [[claude-code]], [[codex]], [[antigravity]], [[other-runtimes]].
- Gemini CLI는 소비자 서비스가 2026-06-18에 종료돼 열에서 뺐다(R3:X1, V-R3#12). 유료 API 키·Enterprise 경로는 유지된다.

## 지시 파일과 스킬
| 기능 | Claude Code | Codex | Antigravity | Grok Build(구 Cursor) | Copilot | OpenCode |
|---|---|---|---|---|---|---|
| 기본 지시 파일 | CLAUDE.md 계층. CLAUDE.md가 없을 때만 AGENTS.md(v2.1.277+), 설정으로 둘 다 (CC문서, V-R3#15) | AGENTS.md (R3:C2) | GEMINI.md·AGENTS.md·`.agents/rules` (R3:X2, 기존 코퍼스) | `.cursor/rules/*.mdc`(`.md` 무시)·AGENTS.md (R3:X9) | copilot-instructions·`applyTo`·AGENTS.md·루트 CLAUDE.md/GEMINI.md (R3:X13) | AGENTS.md, 없으면 CLAUDE.md (R3:X18) |
| AGENTS.md 계층 의미 | 해당 없음(CLAUDE.md 계층 규칙 적용) | 루트→CWD 누적 연결, 디렉터리당 1개, 32 KiB, 가까운 파일이 뒤 (R3:C2, V-R3#9) | 누적 로드 (기존 코퍼스) | 부모와 결합, 구체적인 것 우선 (R3:X9) | nearest가 우선 (R3:X13) | CWD→홈 방향 모두 로드 (R3:X18) |
| 스킬 지원 | 지원 (CC문서) | 지원 (R3:C4) | 지원 (R3:X5) | 지원 (R3:X10) | 지원 (R3:X14) | 지원 (R3:X18) |
| `~/.agents/skills` 읽음 | 미지원, `.agents/` 미로드 명시 (V-R3#15) | 지원 (R3:C4) | 지원, CLI ≥1.5.16 (R3:X5, V-R3#13) | 지원 (R3:X10) | 지원 (R3:X14) | 지원 (R3:X18) |
| `.claude/skills` 읽음 | 지원(정본) | 미확인 | 미확인 | 지원 (R3:X10) | 지원 (R3:X14) | 지원 (R3:X18) |
| 초기 스킬 목록의 트리거 신호 | name+description, 1% 예산, 1,536자 상한, 덜 쓰는 스킬부터 description 탈락 (CC문서, R2:D1) | CLI ≥0.176.0 name+위치만, 2%·최대 10,000토큰 (R3:C5, V-R3#10) | progressive disclosure (기존 코퍼스) | 미확인 | 미확인 | 미확인 |

## hooks·서브에이전트
| 기능 | Claude Code | Codex | Antigravity | Grok Build | Copilot | OpenCode |
|---|---|---|---|---|---|---|
| hook 이벤트 | 35종, PascalCase (CC문서) | 14개, PascalCase (R3:C7, V-R3#11) | 6종, camelCase 필드 ([[antigravity]], docs/hooks 2026-12-27) | Agents Window camelCase, TUI PascalCase (V-R3#14) | camelCase, cloud agent는 부분집합 (R3:X15) | 미확인 |
| hook 기본 상태·신뢰 | 설정 파일 기반. workspace trust 절 존재 (CC문서 hooks §Security) | 기본 on, 비관리 hook 검토·신뢰 후 실행 (R3:C7) | 미확인(workspace trust 출시 시작, R3:X7) | workspace 신뢰 필요 문구 존재, Claude hook 적용 여부는 추론 (V-R3#14) | 미확인 | 미확인 |
| 다른 런타임 hook 로드 | 미지원 | Claude 호환 env 설정(`CLAUDE_PLUGIN_ROOT`) (R3:C8) | 미확인 | `.claude/settings*.json` hooks 기본 로드 (R3:X11, V-R3#14) | 미확인 | 미확인 |
| 서브에이전트 | 지원. 중첩 기본 3층, 동시 64 (CC문서, R2:D6) | 지원, TOML 커스텀, 동시 수 설정 (R3:C9) | 지원, 히스토리 미상속, 중첩 최대 10단계 ([[antigravity]], docs/subagents 2026-12-27) | 지원, `.claude/agents` 호환 (R3:X11) | 지원, 내장 6종 (R3:X16) | 미확인 |
| 서브에이전트 지시 상속 | non-fork도 CLAUDE.md 전 계층, fork는 대화 전체 (CC문서) | 모델·effort·샌드박스 상속, 지시 상속은 미확인 (R3:C9) | 미상속(clean slate) (기존 코퍼스) | 미확인 | 커스텀 서브에이전트는 저장소 지시 기본 미포함 (R3:X16) | 미확인 |
| 스크립트형 오케스트레이션 | dynamic workflows (R2:D9) | Agents API `multi_agent` (R3:D1) | Dynamic Workflows, App 2.32.0 (R3:X4) | 미확인 | 미확인 | 미확인 |

## 메모리·컨텍스트·실행
| 기능 | Claude Code | Codex | Antigravity | Grok Build | Copilot | OpenCode |
|---|---|---|---|---|---|---|
| 메모리 | auto memory, MEMORY.md 200줄/25KB, v2.1.348부터 강제 지시로 제시 안 함 (CC문서) | 로컬 메모리, 회상 계층으로만 (R3:C13) | 부분(Knowledge, 이번 미재확인) | 미확인 | Copilot Memory (R3:X17) | 미확인 |
| compaction | 지원, 1M 모델 기본 약 400K (CC문서 CHANGELOG 2.1.334) | 지원, Pre/PostCompact hook, `task.compact` (R3:C7·C17) | `/compact` (R3:X7) | 미확인 | auto-compaction·`/compact` (R3:X17) | 미확인 |
| goal·장기 실행 | `/goal` = prompt 기반 Stop hook 래퍼, Stop block 8회 상한 (R2:D10) | Persistent mode·`/goal` (R3:C10) | `/goal` 반복 상한 없음 (R3:X6) | 미확인 | Autopilot mode, goal 의미론 미확인 (R3:X17) | 미확인 |
| 샌드박스·승인 | auto mode, deny rule 우선, sandbox 설정 (R2:D17·D18) | 샌드박스·승인 2축, Auto-review (R3:C11) | 권한 Deny>Ask>Allow, 터미널 샌드박스 (기존 코퍼스) | `sandbox.json` (R3:X12) | `/sandbox enable`·`--cloud` (R3:X17) | 미확인 |
| MCP | 지원 (기존 코퍼스) | 지원, `codex mcp-server` 제거 (R3:C16) | 지원, `serverUrl` (R3:X2) | 지원 (R3:X12) | 지원 (R3:X16) | 미확인 |
| plugin | 지원 (기존 코퍼스) | ChatGPT 공용 디렉터리 (R3:C15) | `agy plugin import` (R3:X2) | 지원 (R3:X12) | 부분, 플러그인 제공 hook 언급만 (R3:X15) | 미확인 |
| 다른 런타임 설정 가져오기 | 미확인 | `/import`(Claude Code·Cursor) (R3:C14) | `agy plugin import gemini` (R3:X2) | 호환 경로 기본 로드 (R3:X10·X11) | 호환 경로 로드 (R3:X14) | 호환 경로 로드 (R3:X18) |
| 관측(OTel 등) | 지원. OTel 이벤트 `claude_code.skill_activated`(`invocation_trigger`), `subagent_completed`, `api_retries_exhausted`, `hook_execution_*`, `compaction` 등. 사용자 스킬 이름은 `OTEL_LOG_TOOL_DETAILS=1` 없이는 `custom_skill`로 가려진다. trace는 beta(`CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`) (monitoring-usage 문서, R6-20~22) | OTel 로그, 기본 꺼짐 (R3:C17) | OTel 내보내기 App 2.39.0 (R3:X7) | 미확인 | 미확인 | 미확인 |
| 하네스 측정 도구 | `/doctor`, `/doctor prompt-audit`, `/skill-doctor`, `claude plugin eval` (CC문서, R2:D2·D3) | 스킬 eval 절차(블로그, `codex exec --json`) (R3:D7) | `/context` 관측 (기존 코퍼스) | `agent-sdk eval` (R3:X12) | 미확인 | 미확인 |

## 이 표에서 나오는 결정 단서
- **description 튜닝은 이식되지 않는다.** Claude Code에서 다듬은 description은 Codex CLI 기본값에서 보이지 않는다. 교차 스킬은 이름에 작업 동사를 넣는다(R3:C5).
- **전역 스킬 경로가 하나로 모이지 않았다.** `~/.agents/skills`는 Claude Code를 뺀 다섯 런타임이 읽는다. Claude Code까지 덮으려면 `~/.claude/skills` 정본과 별도 도달 경로가 여전히 필요하고, 그 경우 Grok Build·Copilot·OpenCode에서 이중 노출을 점검한다.
- **hook은 런타임마다 다시 검증한다.** 이벤트 이름 규칙이 다르고, Grok Build는 Claude Code hook을 기본으로 실행한다.
- **서브에이전트 상속 기본값이 반대인 런타임이 있다.** Claude Code는 CLAUDE.md를 넘기고 Copilot 커스텀 서브에이전트는 넘기지 않는다. 위임 메시지에 필요한 지시를 직접 넣는 쪽이 이식에 안전하다.

이 단서를 실제 이식 판정(portable·dual-adapter·native)으로 바꾸는 절차는 [[cross-harness-portability-and-steering]]과 [[harness-portability]]가 맡는다.

## 관련 자료
- [[claude-code]] · [[codex]] · [[antigravity]] · [[other-runtimes]] — 각 열의 세부
- [[harness-portability]] — 이식 hub
- [[cross-harness-confusion-anti-patterns]] — 런타임 혼동 실패 유형

## 출처
- R3 Capability Matrix 초안과 claim 표 (`evidence/harness-engineering-20261227/research/R3-openai-cross.md`)
- V-R3 정정: C7 이벤트 14개, X11 trust-step 범위와 TUI PascalCase, X19 `.agents/` 미로드 명시 (`V-R3.md`)
- Claude Code: https://code.claude.com/docs/en/skills.md, sub-agents.md, hooks.md, memory.md, CHANGELOG (2026-12-27 직접 확인)
