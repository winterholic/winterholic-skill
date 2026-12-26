---
name: 12-standard-components
topic: 하네스 구성 요소 진단 체크리스트(awesome-harness-engineering 12개 Design Primitives)와 Claude Code 매핑
category: 01-fundamentals
added: 2026-05-26
last_verified: 2026-12-27
volatility: principle
source: https://github.com/ai-boost/awesome-harness-engineering · https://code.claude.com/docs/en/skills · hooks · sub-agents
tags: [components, taxonomy, awesome-harness-engineering, diagnostic-checklist, claude-code-mapping]
status: revised-2026-12-27
revision_note: 2026-12-27 claude-code-7-components를 흡수해 진단 체크리스트 하나로 합쳤다(R1a 클러스터 F 통합 판정). README를 다시 받아 Design Primitives가 12개임을 확인하고 '11개' 서술(자기모순, R1a:C12)을 정정했다. Claude Code 매핑을 2026-12 런타임 기준으로 갱신했다(hook 35종, Todo 도구 모델 종속, fork, rules·permissions·dynamic workflows 추가). 2026-12-27 감사 반영: Claude Code 매핑 칸의 휘발성 수치(hook 수, 중첩·동시 한도, listing 예산, auto-compact, 재첨부 한도)를 claude-code 링크로 바꿨다(A2#5).
verification_note: awesome README 원문을 2026-12-27에 받아 섹션 구조만 확인했다. 리스트 항목의 개별 링크·품질은 평가하지 않았다. 커뮤니티 큐레이션 1개이며 "업계 표준"이나 "수렴"의 근거로 쓰지 않는다.
---

# 하네스 구성 요소 진단 체크리스트

## 핵심 한 줄
awesome-harness-engineering의 **Design Primitives 12개**를 체크리스트로 삼아 자기 셋업에서 빈 칸과 과잉 칸을 찾는다. Claude Code에서 각 칸이 무엇으로 구현되는지는 아래 매핑을 보고, 한도·버전 같은 런타임 사실은 [[claude-code]]에서 확인한다.

## 본문

### 출처 리포 구조 (2026-12-27 확인)
Design Primitives 아래 12개 소절: Agent Loop · Planning & Task Decomposition · Context Delivery & Compaction · Tool Design · Skills & MCP · Permissions & Authorization · Memory & State · Task Runners & Orchestration · Verification & CI Integration · Observability & Tracing · Debugging & Developer Experience · Human-in-the-Loop.

메타 카테고리: Foundations, Reference Implementations, Security·Sandbox & Permissions, Evals & Verification, Templates, Production Infrastructure & Operations(2026-05-26 기록에는 없던 항목), Related Awesome Lists.

정정: 2026-05-26 개정은 "11개"라고 쓰면서 12개를 나열했다(R1a:C12). 현재 README 기준 12개다. Skills와 MCP는 한 소절로 묶여 있다.

인용(2026-05-26 확인): "Every component here exists because the model can't do it alone — and the best harnesses are designed knowing those components will become unnecessary as models improve." / "tool design is agent UX"

### 진단 체크리스트
칸마다 두 질문을 한다. **빈 칸인가**(필요한데 없다), **과잉 칸인가**(모델이나 런타임이 이미 하는데 사용자 하네스가 또 한다). 두 번째 질문은 2026-12 기준 공식 자료가 같은 방향으로 권한다 [공식 문서 · Fable 5.2 가이드 · R2:B1, 공식 블로그 · R2:F3].

| Primitive | 빈 칸 질문 | 과잉 칸 질문 |
|---|---|---|
| Agent Loop | 무한 루프·조기 종료를 막는 장치가 있나 | 런타임의 `/goal`·Persistent mode가 하는 재촉을 Stop hook으로 또 하나 |
| Planning & Task Decomposition | 큰 작업에 계획·승인 단계가 있나 | 강한 모델에 단계 나열 지시를 그대로 두었나(planning 효과는 모델 역량 조건부, preprint R4:C-07) |
| Context Delivery & Compaction | 토큰 예산, 캐시, reset·compaction 정책이 있나 | 모델에게 토큰 잔량을 보여주나(Fable 5.2에서 제거 시 비용 감소, R2:B1) |
| Tool Design | 도구 스키마·에러 규약이 일관되나 | 강한 모델에 typed tool을 과하게 주나(preprint R4:C-08) |
| Skills & MCP | progressive disclosure로 필요한 지식이 닿나 | listing 예산을 넘겨 description이 빠지고 있나(R2:D1) |
| Permissions & Authorization | 되돌릴 수 없는 동작이 결정론으로 막히나 | 같은 금지를 산문·hook·권한에 세 번 쓰나 |
| Memory & State | 세션 간 상태가 남나 | 이유가 사라진 주의 문구가 쌓였나(R2:B1, B3) |
| Task Runners & Orchestration | 격리·파일 소유 규칙이 있나 | 상시 위임 지시가 남았나(R2:B1, F1) |
| Verification & CI Integration | 완료 주장에 증거를 요구하나 | 진행 중 정지 조건형 검증이 자율 작업을 막나(R2:B4) |
| Observability & Tracing | 어디서 막혔는지 추적되나 | 런타임 OTel·`/context`가 하는 일을 커스텀 로깅이 중복하나 |
| Debugging & DevEx | 하네스 자체를 끄고 비교할 수 있나(`--safe-mode`) | 진단 도구(`/doctor`, `/skill-doctor`)를 두고 수동 점검만 하나 |
| Human-in-the-Loop | 위험 동작에 승인 게이트가 있나 | 일상 작업까지 승인을 구하게 만드나(R2:B1) |

빈 칸을 채울지, 과잉 칸을 뺄지의 판단 절차는 [[harness-decision-framework]]와 [[harness-lightening-and-removal]]이 맡는다.

### Claude Code 매핑 (2026-12-27, v2.1.352 기준)
이 매핑은 사용자 셋업 분류이며 Anthropic 공식 분류가 아니다. 칸 안의 한도·개수 같은 현행 수치는 [[claude-code]]에만 둔다.

| Primitive | Claude Code 구현 | 비고 |
|---|---|---|
| Agent Loop | 런타임 루프, `/goal`(prompt 기반 Stop hook 래퍼), Stop hook | Stop block 연속 상한이 있다 |
| Planning | Plan mode, dynamic workflows | Todo·Task 도구는 Opus 4.7·Sonnet 4.6·Haiku 4.5 이하에서만 기본 제공(R2:D16). 2026-05 분류의 "TaskCreate·TaskList" 칸은 최신 모델에서 비어 있는 게 정상 |
| Context Delivery & Compaction | CLAUDE.md 계층, auto-compact(1M 모델도 창 전체보다 낮은 기본 임계), compaction 뒤 스킬 재첨부 | [[context-reset-vs-compaction]] |
| Tool Design | 내장 도구, ToolSearch, MCP 도구 | [[tool-definition-cost-and-on-demand-loading]] |
| Skills & MCP | SKILL.md(frontmatter, listing 예산), MCP 서버, MCP 제공 스킬(beta) | [[skills]] · [[mcp]] |
| Permissions | settings.json 권한 규칙, auto mode, sandbox, PreToolUse·PermissionRequest hook | [[hooks]] |
| Memory & State | auto memory(로드 한도 있음, v2.1.348부터 강제 지시 아님), CLAUDE.md, rules | [[memory]] · [[rules]] |
| Task Runners & Orchestration | 서브에이전트(fork·non-fork, 중첩·동시 실행 한도), agent teams(experimental), 세션 간 메시징 | [[subagent-context-inheritance]] |
| Verification & CI | Stop hook, 별도 세션 리뷰, `claude plugin eval` | [[generator-evaluator-separation]] |
| Observability | statusline, hook 로그, `/context`, `/usage` | |
| Debugging & DevEx | `/doctor`, `/doctor prompt-audit`, `/skill-doctor`, `--safe-mode`, `--restricted` | |
| Human-in-the-Loop | permissions ask, Plan mode 승인, auto mode 차단 시 사용자 전환 | |

2026-05 분류에 없던 칸: rules(path-scoped), output style, 세션 간 메시징, dynamic workflows, mods(플러그인 안 JS/TS 이벤트 핸들러, R2:D20). 2026-05의 hook "약 29개"는 현행이 아니다. 현행 이벤트 수는 [[claude-code]].

## 적용하지 말아야 할 조건
- 12개 칸을 모두 채우는 것이 목표가 아니다. 칸이 비어 있어도 모델·런타임이 그 일을 하면 정상이다.
- 커뮤니티 큐레이션의 분류를 "업계 수렴"의 증거로 쓰지 않는다.

## 관련 자료
- [[harness-concept]] — 하네스 4계층 정의
- [[claude-code-7-components]] — 이 문서로 통합된 2026-05 분류(superseded)
- [[claude-code]] — 런타임 사실의 canonical
- [[harness-lightening-and-removal]] — 과잉 칸을 빼는 절차
- [[../99-sources/awesome-harness-categories-github-2026-05-26]] — 2026-05-26 카테고리 백업

## 출처
- ai-boost/awesome-harness-engineering README — https://github.com/ai-boost/awesome-harness-engineering (2026-12-27, raw README 원문, 섹션 구조)
- Claude Code docs: skills, hooks, sub-agents, memory (2026-12-27, 원문 .md)
- 연구 claim: R1a:C12, R2:B1·B3·B4·D1·D16·D20·F1·F3, R4:C-07·C-08
