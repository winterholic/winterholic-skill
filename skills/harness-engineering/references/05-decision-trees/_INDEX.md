# 05-decision-trees — 결정 트리

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [cross-harness-portability-and-steering](cross-harness-portability-and-steering.md) — 조향 설계의 0순위는 모델(LLM)이 아니라 **실행 하네스(Claude Code vs Antigravity vs Codex)**를 식별하는 것이며, 컴포넌트별 계약 보존성(portable / dual-adapter / native)과 하네스별 물리적 도달 경로를 분리 설계해야 침묵 실패를 방지한다. 키워드: 하네스 간 이식, Claude Code 스킬을 Antigravity로, Codex 이식, portable vs dual-adapter vs native, 조향 수단 결정 트리, 모델은 Claude인데 Antigravity에서 돌 때
- [enforcement-placement-and-promotion](enforcement-placement-and-promotion.md) — 규칙 자리는 가역성·코드 판정 가능성·발동 빈도·모델 지시 준수로 정하고, 승격·강등은 로그·dry-run·표본 검토로 정한다 키워드: hook으로 올릴까, 이 룰 어디에, 강제해야 해, hook 빼도 돼, FP 많아, CI로
- [harness-component-stress-test](harness-component-stress-test.md) — "하네스를 줄일까 늘릴까"는 잘못된 질문이다. 올바른 질문은 **"이 부품은 모델이 혼자 못하는 무엇을 가정하고 있으며, 그 가정이 아직 참인가"** 다.
- [harness-decision-framework](harness-decision-framework.md) — 입력 변수(실패 비용·가역성·검증 가능성·모델·런타임)를 확인하고 질문 17개의 조건부 규칙으로 방향을 정한 뒤 reference 하나로 간다 키워드: 어떻게 결정해, 멀티에이전트 쓸까, planner 필요해, evaluator 필요해, reset·compaction, goal 써도 돼
- [harness-lightening-and-removal](harness-lightening-and-removal.md) — 구성요소마다 도입 목적·재현 여부·네이티브 대체·유지비를 묻고 한 묶음씩 빼서 재측정해 유지·완화·대체·제거를 정한다. 안전장치는 토큰 비용만으로 빼지 않는다 키워드: 하네스 다이어트, 규칙 정리, 모델 바꿨는데, 뭘 빼, 스킬 너무 많아, prompt-audit
- [mcp-vs-skill](mcp-vs-skill.md) — **MCP = 외부 시스템과의 도구 호출 프로토콜 / Skill = 모델이 읽고 따르는 절차 묶음 / CLI = 이미 있는 셸 도구.** 기본 도구와 기존 CLI로 되면 그쪽이 가장 싸다. MCP는 인증·세션·반복 호출이 필요할 때 쓰고, 도구 정의가 상주 토큰을 먹는다는 비용을 함께 설계한다. 키워드: MCP vs Skill
- [memory-vs-claude-md-vs-skill](memory-vs-claude-md-vs-skill.md) — **메모리 = 사용자에 대한 사실 / CLAUDE.md = 항상 적용할 룰 / rules = 특정 경로에서만 적용할 룰 / Skill = 트리거 기반 워크플로우.** 강제가 필요한 룰은 메모리에 두지 않는다. Claude Code v2.1.348부터 MEMORY.md는 "반드시 따를 지시"로 제시되지 않는다. 키워드: 메모리에 둘까 CLAUDE.md에 둘까
- [skill-vs-hook-vs-claude-md](skill-vs-hook-vs-claude-md.md) — **되돌릴 수 없으면 권한·hook·CI, 매번 지켜야 하는데 판정을 코드로 할 수 있으면 hook, 모든 세션의 짧은 규약이면 CLAUDE.md, 특정 상황의 절차면 Skill.** 더 좁은 도구로 충분하면 그쪽이 정답이다. 조건과 승격·강등 절차는 [[enforcement-placement-and-promotion]], 런타임 공통 질문은 [[harness-decision-framewor 키워드: 스킬로 만들까 hook으로 갈까
- [steering-mechanisms-official](steering-mechanisms-official.md) — Anthropic이 2026-06-18에 CLAUDE.md·rules·skills·subagents·hooks·output styles·append system prompt·managed settings **8종의 when/when-not을 공식화**. 기존 라이브러리의 결정 트리들([[skill-vs-hook-vs-claude-md]] 등)을 공식이 사후 확증한 모양새 + 신규 정보는 ** 키워드: 공식은 뭐라고 해, 조향 수단 전체 비교, rules가 뭐야, path-scoped rule, CLAUDE.md 몇 줄까지

## 역사 자료·대체됨

현재 판단에는 위 활성 문서를 쓴다. 아래는 시점 기록이나 대체된 문서다.

- [stop-hook-promotion-criteria](stop-hook-promotion-criteria.md) `[superseded → enforcement-placement-and-promotion]` — **A급 4주 연속 사용 + 실패 비용이 검증 비용을 능가**할 때만 Stop hook으로 승격. 그 전엔 Skill/CLAUDE.md로 유지. 키워드: Stop hook 승격 기준
