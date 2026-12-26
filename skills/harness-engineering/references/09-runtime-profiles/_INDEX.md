# 09-runtime-profiles — 런타임 프로파일(실행 환경 기능·제약)

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [_README](_README.md) — Claude Code·Codex·Antigravity 같은 실행 런타임의 기능과 제약(지시 파일 로딩, 스킬 노출, hook 이벤트, 서브에이전트 한도, 메모리, compaction, 권한, 진단 도구)만 버전과 확인일을 붙여 모은다. 모델 행동은 [../08-model-profiles/_README.md](../08-model-profiles/_README.md)로, "그래서 어디에 둘까"
- [antigravity](antigravity.md) — Antigravity 현행 값 정본 요약표(rules 24KB·20k 토큰, hook 6종, 중첩 10단계, 스킬 경로, 확인일). workflows는 deprecated지만 동작, 신형 Dynamic Workflows, CLI 1.5.16부터 ~/.agents/skills 키워드: Antigravity 한도, rules 몇 KB, Antigravity hook 이벤트, Antigravity, workflows 종료, Dynamic Workflows, ~/.agents/skills, Gemini CLI 이전
- [capability-matrix](capability-matrix.md) — AGENTS.md 해석·스킬 트리거 신호·hook 이름·서브에이전트 상속 기본값이 런타임마다 갈린다 키워드: 런타임 비교, 이식, 어떤 도구가 뭘 지원, AGENTS.md 해석 차이
- [claude-code](claude-code.md) — v2.1.352 기준 listing 1%·1,536자, hook 35종, 중첩 3층·동시 64·fork 기본, MEMORY.md 강제 지시 아님 키워드: 스킬 description 잘림, hook 이벤트 목록, 서브에이전트 한도, fork, MEMORY.md, prompt-audit
- [codex](codex.md) — AGENTS.md 루트→CWD 누적 연결, 0.176.0부터 description 미노출, hook 14개 기본 on 키워드: Codex, AGENTS.md 우선순위, Codex hooks, Codex 스킬 안 켜짐, /import
- [other-runtimes](other-runtimes.md) — 다른 런타임이 .claude 경로와 Claude Code hooks를 기본 로드해 이중 로드·교차 실행 위험 키워드: Cursor, Grok Build, Copilot, OpenCode, Claude hook이 다른 도구에서 실행
