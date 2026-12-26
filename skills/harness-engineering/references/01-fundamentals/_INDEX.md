# 01-fundamentals — 기초 개념과 원리

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [12-standard-components](12-standard-components.md) — 12개 Design Primitives로 빈 칸과 과잉 칸을 함께 점검 키워드: 하네스 구성 요소, 빈 칸 점검, 과잉 칸, Claude Code 매핑; 하네스 컴포넌트 뭐뭐 있어
- [antigravity-harness-architecture](antigravity-harness-architecture.md) — Google Antigravity는 4개 실행 표면(App 2.0, CLI agy, IDE, Python SDK)에 걸쳐 5단계 로딩 우선순위와 파일 경로 기반 중복 제거를 적용하며, `/context` 패널과 전용 슬래시 명령으로 컨텍스트를 관측·관리하는 에이전틱 실행 하네스다. 키워드: Antigravity 아키텍처, 4개 표면, 로딩 우선순위, CLI /context, Gemini 제품군 차이
- [harness-concept](harness-concept.md) — 모델·런타임·SDK·사용자 4계층. 성숙한 하네스 간 교체 효과는 주로 토큰·비용(preprint) 키워드: 하네스란, 하네스 계층, 하네스가 모델보다 중요한가, commodity; 하네스가 뭐야, harness 개념
- [harness-design-principles](harness-design-principles.md) — 하네스는 모델 능력에 대한 가정의 묶음이다. 가정을 명시하고, 가장 좁고 결정론적인 수단으로 구현하고, 모델·런타임이 바뀌면 다시 재서 뺀다 키워드: 하네스 원칙, 설계 철학, 왜 줄여야 해, 구조 vs 산문, 모델 바뀌면
- [mcp-spec-2026-07-28](mcp-spec-2026-07-28.md) — MCP가 **stateless 코어로 전환**되면서, 기존 코퍼스의 MCP 설계 조언 중 **세 가지 전제가 스펙 차원에서 무효화**됐다. 키워드: MCP 세션, sampling, roots, MCP 스펙 바뀌었대, stateless
- [prompt-vs-context-vs-harness](prompt-vs-context-vs-harness.md) — 범위 축과 소유 축을 겹쳐 고칠 층을 고른다 키워드: 프롬프트 문제인가 하네스 문제인가, 어디서 고치나, 진단; prompt vs context vs harness 차이

## 역사 자료·대체됨

현재 판단에는 위 활성 문서를 쓴다. 아래는 시점 기록이나 대체된 문서다.

- [2026-06-claude-code-updates](2026-06-claude-code-updates.md) `[historical]` — 6월 한 달(Week 23–26)에 하네스 결정에 영향 주는 변화 4묶음: **서브에이전트 중첩 스폰(당시 기록 5단계, 현행 기본 3층)** · **권한 룰의 파라미터 매칭 `Tool(param:value)`** · **MCP 헤드리스 인증(`claude mcp login`)** · **Sonnet 5 기본 모델 + 1M 컨텍스트**. 키워드: 6월에 뭐 바뀌었어, 중첩 서브에이전트, Sonnet 5 1M 컨텍스트, safe-mode, Tool(param:value) 권한 룰, mcp login
- [2026-07-08-claude-code-updates](2026-07-08-claude-code-updates.md) `[historical]` — 7~8월 변경은 **단일 방향이 아니다** — 안전·자원 가드레일은 강화되고 위임(서브에이전트) 제약은 완화됐으며, 그 사이에 **컨텍스트 격리 전제를 흔드는 신규 프리미티브(subagent forking)** 가 들어왔다. 키워드: 7·8월에 뭐 바뀌었어, subagent fork, /subtask, /goal, cross-session 메시지, self-hosted runner, Todo 툴 없어졌어, DirectoryAdded
- [2026-11-claude-code-updates](2026-11-claude-code-updates.md) `[historical]` — 7월 다이제스트 이후(Week 30~37) 하네스 설계에 영향이 큰 변화는 ①**스킬이 compaction 뒤 어떻게 살아남는지의 정량 규칙**, ②**플러그인·스킬을 측정하는 `claude plugin eval`·`/skill-doctor`**, ③평가용 `--restricted`, ④MCP 의 Skills 확장이다. 키워드: 11월에 뭐 바뀌었어, plugin eval, /skill-doctor, --restricted, 스킬이 compaction 뒤에 남나, 스킬 5,000 토큰, skillOverrides, user-invocable, Skills over MCP, maxEffortLevel
- [2026-trends](2026-trends.md) `[historical]` — 2026년 하네스 흐름 6개: ① Skills/progressive disclosure ② Plugin Marketplace 공식 출범 ③ MCP 확산 ④ Generator/Evaluator 분리 ⑤ Context Reset + Handoff Artifact ⑥ "모델 commodity, 하네스 IP". 키워드: 2026년 트렌드, 최근 Anthropic 동향
- [claude-code-7-components](claude-code-7-components.md) `[superseded → 12-standard-components]` — awesome-harness-engineering의 11개 Design Primitives를 Claude Code 환경에 매핑하면 사용자 셋업 기준 7개 — 시스템 프롬프트, 도구, 메모리, 훅, 스킬, 서브에이전트, 플랜·태스크. **Anthropic 공식 "Claude Code 7대 컴포넌트" 분류는 아님** — 본 references의 정리 도구. 키워드: 하네스 컴포넌트 뭐뭐 있어
- [fable-5-harness-implications](fable-5-harness-implications.md) `[historical]` — Fable 5에서 병목은 모델 능력이 아니라 **사용자가 모델의 unknown을 드러내고 해소해주는 능력**으로 이동 — 그리고 **과잉 명세가 이제 명시적 위험**: "If you are too specific, Claude will follow your instructions even when a pivot may be more appropriate." 키워드: Fable 5 어떻게 달라, 과잉 명세, unknown unknowns, 필드 가이드
