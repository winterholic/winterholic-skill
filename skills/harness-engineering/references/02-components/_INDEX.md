# 02-components — 구성요소

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [antigravity-rules-and-hooks](antigravity-rules-and-hooks.md) — trigger 없는 rule은 조용히 버려지고 hook은 command 핸들러·camelCase 계약(현행 수치는 antigravity) 키워드: Antigravity rules 안 먹어, .agents/rules, agy hooks, Claude rules 이식; Antigravity rules, .agents/rules, AGENTS.md vs GEMINI.md, Antigravity hooks, hooks.json, camelCase 훅, 조용한 규칙 폐기
- [antigravity-skills-and-workflows-migration](antigravity-skills-and-workflows-migration.md) — 레거시 workflows는 deprecated지만 동작, 대체는 스킬과 Dynamic Workflows 키워드: Antigravity workflows 종료?, ~/.agents/skills, migrate-workflows, Dynamic Workflows; Antigravity 스킬, workflows 마이그레이션, 10월 19일 workflows 종료, /migrate-workflows, skills.json
- [antigravity-subagents-mcp-permissions](antigravity-subagents-mcp-permissions.md) — clean slate·깊은 중첩·Deny>Ask>Allow·exact-match 폴백(현행 한도는 antigravity) 키워드: Antigravity 서브에이전트, agy 권한, mcp_config, exact-match; Antigravity 서브에이전트, invoke_subagent, clean slate, Antigravity MCP, serverUrl vs url, 터미널 샌드박스, action(target), prefix 매칭 풀림
- [claude-md](claude-md.md) — 매 세션 로드되지만 강제가 아니다. 200줄은 권장, 실제 절단은 on-demand 파일에서 키워드: CLAUDE.md 몇 줄, 너무 길어, AGENTS.md 같이 쓰기, 규칙 충돌, 정리 도구
- [hook-handler-types](hook-handler-types.md) — 핸들러 5종의 비용·신뢰성 차이와 `if` 필터·허용목록 키워드: prompt hook, agent hook, if 필터, http hook, mcp_tool hook; hook 종류, http hook, mcp_tool hook, prompt hook, agent hook, hook if 필드, allowedHttpHookUrls, SessionStart에서 MCP hook 안 돎
- [hooks](hooks.md) — 모델 재량이 아니라 하네스가 실행하는 코드. 되돌릴 수 없는 규칙의 자리, 이벤트 묶음·위치·병합(현행 이벤트 수는 claude-code) 키워드: hook 이벤트 목록, 강제하고 싶어, Stop hook 루프, hook 어디 둬
- [mcp](mcp.md) — 2026-07-28 이후 연결 상태 전제 금지, 상태는 서버 발급 handle로 키워드: MCP 서버 만들기, stateless 개정, MCP vs 스킬, tool search, MCP 보안; MCP 세션, sampling, roots, MCP 스펙 바뀌었대, stateless
- [memory](memory.md) — 메모리는 회상 층이지 규칙 층이 아니다. 200줄/25KB, 2.1.348부터 지시로 제시 안 함 키워드: MEMORY.md 잘림, 메모리에 규칙 넣어도 돼?, auto memory 정리, 메모리 vs CLAUDE.md
- [plugins](plugins.md) — 설치하면 안 쓰는 세션에서도 컨텍스트를 쓰고 샌드박스 밖에서 돈다 키워드: 플러그인 설치해도 돼?, 플러그인 비용, 마켓플레이스 신뢰, plugin eval
- [rules](rules.md) — paths 없으면 CLAUDE.md와 같고, 있으면 매칭 파일을 읽을 때만. 절약은 paths에서만 키워드: path-scoped rule, 특정 폴더만 규칙, rules vs 스킬, user vs project rules
- [skills-api-hosted](skills-api-hosted.md) — 호스팅 스킬은 코드 실행 샌드박스에서 돌고 워크스페이스 전체에 공개된다 키워드: Skills API, 스킬 업로드, 워크스페이스 공유, claude.ai 스킬 동기화; Skills API, 스킬 업로드, 팀에 스킬 배포, 스킬 버전, 스킬이 워크스페이스에 공개돼?
- [skills](skills.md) — 이름·설명만 상시 노출, 본문은 호출 때 한 번. listing 예산·항목당 절단·compaction 재첨부(현행 값은 claude-code) 키워드: 스킬 description 잘림, frontmatter 필드, 스킬 너무 많아, compaction 뒤 스킬, 스킬 측정
- [subagent-context-inheritance](subagent-context-inheritance.md) — non-fork도 CLAUDE.md 전 계층을 받고 fork는 대화 전체를 받는다. 중첩·동시 한도의 동작(현행 값은 claude-code) 키워드: 서브에이전트가 CLAUDE.md 받아?, fork 차이, 동시 몇 개, 중첩 깊이, omitClaudeMd; 서브에이전트가 뭘 물려받아, fork, /subtask, 서브에이전트도 CLAUDE.md 읽어?, 동시 20개, 중첩 depth
- [subagents](subagents.md) — 기본은 메인 루프 하나. 나누는 이득은 버려도 되는 대량 탐색과 통합 비용 낮은 독립 작업에서만 키워드: 서브에이전트 써야 해?, 병렬로 돌릴까, 멀티에이전트, 워크플로 vs 팀, 위임 비용
