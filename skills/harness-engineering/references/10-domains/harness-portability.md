---
name: harness-portability
topic: 런타임 독립 원리와 런타임별 구현을 나누고, 공유 스킬 원천·어댑터·AGENTS.md 와 CLAUDE.md·교차 로더의 이중 로드와 공급망 위험을 다루는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: R3:C2·C5·C7·X3·X5·X9·X10·X11·X13·X14·X15·X16·X18·X19, V-R3, 로컬 관찰(~/.agents/skills 구성, 2026-12-27) (evidence/harness-engineering-20261227/research/)
tags: [portability, cross-runtime, agents-md, claude-md, shared-skills, adapter, codex, antigravity, grok-build, copilot, opencode]
status: active
verification_note: 런타임 사실은 R3 연구 파일과 V-R3 독립 검증에서 가져왔다. 이 hub 작성자가 각 런타임 문서를 다시 열지는 않았다. 사용자 셋업의 스킬 디렉터리 구성은 2026-12-27 로컬에서 직접 확인했다(사용자 하네스 기능이며 런타임 사실이 아니다).
---

# 하네스 이식성

## 핵심 한 줄
옮겨지는 것은 원리이고 구현은 런타임마다 다시 붙인다. 교차 로더가 보편화되면서 문제는 "어떻게 닿게 하나"에서 "의도치 않게 두 번 읽히거나 남의 설정이 실행되는가"로 옮겨 갔다.

## 언제 이 hub 를 여나
- "Claude Code 와 Codex·Antigravity·Grok Build 에서 같은 스킬을 쓰고 싶다"
- "AGENTS.md 와 CLAUDE.md 를 둘 다 둬야 하나, 심링크로 묶어도 되나"
- "Codex 에서는 스킬이 왜 description 으로 안 걸리나"
- "다른 런타임이 내 `.claude` hook 을 실행한다는데 무엇을 확인해야 하나"
- "런타임별 기능 차이를 한눈에 보고 싶다"

## 핵심 원칙
1. **원리와 구현을 분리한다.** 결정론적 검증, 점진 공개, 상태를 대화 밖에 두기 같은 원리는 런타임과 무관하다 [[harness-design-principles]]. 경로, 이벤트 이름, 로딩 방식, 한도는 런타임 구현이고 자주 바뀐다. 원리는 hub 와 패턴에, 구현은 [[claude-code]], [[codex]], [[antigravity]], [[other-runtimes]], [[capability-matrix]] 에 둔다.
2. **`~/.agents/skills` 는 사실상의 공유 진입점이다. Claude Code 는 예외다.** Codex, Antigravity(CLI 1.5.16 이상), Grok Build, Copilot, OpenCode 가 이 경로를 전역 스킬 위치로 읽는다 [R3:X5·X10·X14·X18]. Claude Code 공식 memory 문서는 "Not read: ... anything under a `.agents/` directory"라고 쓴다 [R3:X19, V-R3]. 그래서 Claude Code 에는 심링크나 어댑터가 필요하다. 이 사용자 셋업은 `~/.claude/skills` 를 정본으로 두고 `~/.agents/skills` 에 심링크를 두는 방식이다(로컬 관찰, 사용자 하네스 기능). 정본을 반대로 옮기면 Claude Code 쪽 심링크가 필요하다. 어느 쪽이든 정본은 한 곳이다.
3. **같은 이름의 파일도 런타임마다 다르게 해석된다.** Claude Code 는 v2.1.277 이상에서 현재 디렉터리와 상위에 CLAUDE.md·CLAUDE.local.md 가 없을 때만 AGENTS.md 를 읽는다(기본값. 설정으로 둘 다 읽게 할 수 있다) [R3:X19]. Codex 는 루트에서 현재 디렉터리까지 디렉터리당 1개씩 이어붙이고 가까운 파일이 뒤에 와서 우선하며 32 KiB 에서 멈춘다 [R3:C2]. Copilot 은 가장 가까운 AGENTS.md 가 우선한다 [R3:X13]. OpenCode 는 AGENTS.md 가 없으면 CLAUDE.md 로 대체하고 같은 디렉터리에서는 AGENTS.md 를 우선해 심링크를 한 번만 읽는다 [R3:X18]. 기존 코퍼스의 "Codex 는 nearest-wins 단일 적용"은 틀렸다 [R3:C2].
4. **트리거 신호가 런타임마다 다르다.** Codex CLI 0.176.0 부터 초기 스킬 목록에서 description 을 빼고 이름과 위치만 넣는다. 목적은 짧은 초기 프롬프트와 무관한 description 의 오발동 방지다. 작업 내용이 description 에만 있으면 이름을 작업형으로 바꾸라고 권한다(`release` 를 `write-release-notes` 로) [R3:C5]. description 튜닝은 Claude Code 고유 최적화가 됐다. 교차 스킬은 이름 자체를 트리거 신호로 설계한다.
5. **교차 로더가 이중 로드와 공급망 노출을 만든다.** Grok Build 는 `.claude/skills`, `~/.claude/skills`, `.codex/skills` 와 Claude Code hooks, `.claude/agents` 를 기본으로 읽는다 [R3:X10·X11]. 같은 스킬이 여러 경로로 중복 노출될 수 있고, Claude 용 hook 이 다른 도구 이름과 페이로드로 실행되거나 두 번 실행될 수 있다. trust step 적용 여부는 문서상 갈린다 [V-R3]. 보안 판단은 [[trust-security]].
6. **같은 벤더 안에서도 표면마다 다르다.** Copilot 은 "Do not assume that the same events, input, or output work unchanged across surfaces"라고 쓰고, 이벤트 이름은 camelCase 다 [R3:X15]. Grok Build 는 Agents Window 가 camelCase, TUI 가 PascalCase 다 [V-R3]. Copilot CLI 의 커스텀 서브에이전트는 저장소 지시를 기본으로 받지 않는다. Claude Code non-fork 서브에이전트가 CLAUDE.md 를 상속하는 것과 반대 기본값이다 [R3:X16].
7. **조용한 실패는 형식 차이에서 난다.** Grok Build 규칙은 `.mdc` 만 읽고 `.md` 는 무시한다 [R3:X9]. Antigravity 의 legacy Markdown workflows 는 deprecated 지만 계속 동작한다. 2026-10-19 강제 종료는 확인되지 않았다 [R3:X3]. 이식 후에는 "로드됐다"를 런타임 안에서 직접 확인한다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 스킬을 여러 런타임에서 공유 | 정본 한 곳 + 다른 경로는 심링크. Claude Code 경로를 반드시 포함 | [[cross-harness-portability-and-steering]] |
| 런타임별로 실행 계약이 다름(fork, 크기 한도, sidecar) | portable 대신 dual-adapter. 어댑터 파일만 런타임별로 둔다 | [[cross-harness-portability-and-steering]] |
| AGENTS.md 와 CLAUDE.md 공존 | 내용이 같으면 한쪽을 정본으로 하고 다른 쪽은 심링크나 짧은 포인터. 런타임별 병합 규칙을 표로 확인 | [[capability-matrix]] |
| Codex 에서 스킬이 안 걸림 | 이름을 작업형으로 바꾸거나 명시 호출. description 만 고치지 않는다 | [[codex]] |
| Grok Build·Codex 가 같은 저장소를 씀 | Claude 전용 hook 은 런타임을 판별해 조기 종료. 중복 스킬 노출을 목록으로 확인 | [[trust-security]] |
| 런타임 기능 차이 확인 | 매트릭스를 먼저 보고, 값이 중요하면 런타임 문서를 다시 연다 | [[capability-matrix]] |

## 적용하지 말아야 할 조건
- 한 런타임에서 잰 트리거 성능을 다른 런타임으로 옮기지 않는다. 트리거 신호가 다르다(원칙 4).
- "AGENTS.md 하나면 모든 런타임이 같게 읽는다"고 가정하지 않는다. 병합·우선 규칙이 다르다(원칙 3).
- 교차 로더가 읽는다는 이유로 hook 을 이식 대상으로 보지 않는다. hook 은 이벤트 이름·페이로드·차단 의미가 달라 대개 dual-adapter 다.
- 런타임 경로·버전을 이 hub 에 복사하지 않는다. 바뀌면 hub 가 낡는다. 프로파일과 매트릭스로 링크한다.

## 측정 지표
- 런타임별 스킬 발견 여부(로드 목록에 실제로 나오는가)와 중복 노출 건수
- 런타임별 같은 과업의 스킬 발동률
- 교차 실행된 hook 건수와 실패 건수
- 이식 후 첫 주의 조용한 실패(무시된 규칙 파일, 미로드 스킬) 발견 건수

## 관련 자료
- [[capability-matrix]] — 런타임별 기능·경로·한도 비교 정본
- [[claude-code]], [[codex]], [[antigravity]], [[other-runtimes]] — 런타임 프로파일
- [[cross-harness-portability-and-steering]] — portable·dual-adapter·native 판정 트리
- [[cross-harness-confusion-anti-patterns]] — 멀티 하네스 혼동과 침묵 실패
- [[trust-security]] — 교차 로더의 보안 측면
- [[skill-description-tuning]] — Claude Code 의 description 트리거 튜닝
- [[harness-design-principles]] — 런타임 독립 원리

## 출처
- Codex: Custom instructions with AGENTS.md https://learn.chatgpt.com/docs/agent-configuration/agents-md.md · Build skills https://learn.chatgpt.com/docs/build-skills.md · Hooks https://learn.chatgpt.com/docs/hooks.md (R3:C2·C5·C7)
- Antigravity: Agent skills https://antigravity.google/docs/skills/ · Workflows to skills https://antigravity.google/docs/migration/workflows-to-skills/ (R3:X3·X5)
- Grok Build: https://docs.grok.com/build/agents-window/ rules·skills·third-party-hooks (R3:X9·X10·X11)
- GitHub Copilot: repository instructions, agent skills, hooks, custom agents https://docs.github.com/en/copilot/ (R3:X13·X14·X15·X16)
- OpenCode Rules·Skills: https://opencode.ai/docs/rules/ , https://opencode.ai/docs/skills/ (R3:X18)
- Claude Code Memory·Skills: https://code.claude.com/docs/en/memory.md , https://code.claude.com/docs/en/skills.md (R3:X19)
- 연구 파일: evidence/harness-engineering-20261227/research/R3-openai-cross.md, V-R3.md
