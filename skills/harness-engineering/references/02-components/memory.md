---
name: memory
topic: 메모리 — 세션을 넘어 남는 정보의 자리, Claude Code auto memory 현행 규칙과 런타임별 지위
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/memory §Auto memory (원문 .md 직접 수신, 2026-12-27) · Claude Code CHANGELOG 2.1.348/2.1.354 · https://www.anthropic.com/research/components-of-agent-memory · Codex Memories 문서(R3:C13)
tags: [memory, auto-memory, MEMORY.md, persistence, recall-layer, caution-buildup]
status: revised-2026-12-27
revision_note: 전면 개정. 사용자 구 경로 하드코딩과 "Sonnet 4.5 reset 필수" 서술을 삭제했다. MEMORY.md 200줄/25KB 절단, v2.1.348 지시 지위 변경, 4종 type, 서브에이전트 memory 필드, 메모리가 쌓인 주의 문구의 원천이라는 공식 경고, Codex의 recall 층 지위를 추가했다.
verification_note: Claude Code memory 문서와 CHANGELOG는 2026-12-27 원문 대조. components-of-agent-memory 인용은 V-R2 추가 관찰(HTML 원문 대조)을 따른다. Codex memories는 R3 표기 범위만 쓴다.
---

# Memory: 메모리 컴포넌트

## 핵심 한 줄
메모리는 회상 층이지 규칙 층이 아니다. Claude Code는 v2.1.348부터 MEMORY.md를 "그대로 따라야 할 지시"로 제시하지 않고, 엄격한 규칙은 CLAUDE.md에 두라고 한다. Codex도 메모리를 "회상 층"으로 규정한다.

## 1. 자리 구분
같은 "메모리"라는 이름 아래 다른 층이 섞인다. 섞으면 규칙이 회상 층에 들어가 지켜지지 않는다.

| 층 | 누가 쓰나 | 지위 | 예 |
|---|---|---|---|
| CLAUDE.md, AGENTS.md | 사람 | 매 세션 로드되는 지시. 그래도 강제는 아니다 | 응답 언어, 금지 행동 |
| Claude Code auto memory | Claude | 회상용 노트. v2.1.348부터 지시로 제시되지 않음 | 사용자 선호, 교정 피드백, 진행 중 결정 |
| 서브에이전트 `memory` 필드 | 그 서브에이전트 | 서브에이전트별 영속 메모리(`user`/`project`/`local`) | 리뷰어가 쌓는 코드베이스 관찰 |
| API memory tool, managed agents | 개발자 하네스 | 샌드박스 파일. 하네스가 정한 규칙을 따름 | 사용자 자체 에이전트의 장기 기억 |
| Codex memories | Codex | "helpful recall layer". 항상 적용돼야 하는 규칙의 유일한 출처로 쓰지 말라고 명시 | R3:C13 |

공식 문서는 CLAUDE.md와 auto memory 모두 "강제 설정이 아니라 컨텍스트"라고 적는다. 행동을 확실히 막아야 하면 PreToolUse hook을 쓰라고 한다 [Official Doc · memory · 2026-12-27].

## 2. Claude Code auto memory의 현행 규칙
[Official Doc · memory §Auto memory · 2026-12-27]
- **위치**: `~/.claude/projects/<project>/memory/`. `<project>`는 git 저장소 기준이라 같은 저장소의 worktree와 하위 디렉터리가 하나를 공유한다. `autoMemoryDirectory`로 옮길 수 있다.
- **구조**: `MEMORY.md` 인덱스(한 줄에 한 메모리)와 주제 파일. 주제 파일은 시작 시 로드하지 않고 필요할 때 읽는다.
- **절단**: 세션 시작 시 `MEMORY.md`의 앞 200줄 또는 25KB 중 먼저 닿는 쪽까지만 로드한다. 한도 근처면 줄이라는 리마인더, 넘으면 쓰기는 되지만 인덱스를 다시 쓰라는 에러가 나온다. 넘는 부분은 다음 로드에서 버려진다. v2.1.354부터 시작 경고와 `/status` 줄도 나온다(CHANGELOG).
- **type 4종**: `user`, `feedback`, `project`, `reference`. 코드나 git 이력에서 도출 가능한 것, CLAUDE.md에 이미 있는 것은 저장하지 않는다.
- **신선도**: frontmatter가 있는 메모리 파일에는 쓰기 시각이 `modified`로 기록된다.
- **지위 변경**: CHANGELOG 2.1.348 "MEMORY.md is no longer presented to Claude as instructions it must follow exactly; put strict rules in CLAUDE.md" [R2:D12, V-R2 #14 confirmed].
- **보존**: 세션 트랜스크립트 정리 대상에서 빠진다. 사람이나 Claude가 지우기 전까지 남는다.
- **확인**: `/memory`로 목록을 보고 열고 끈다. 환경변수 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`로도 끈다.

설계 함의: 반드시 지켜야 하는 규칙이 MEMORY.md에만 있다면 v2.1.348 이후로는 지위가 약해졌다. 규칙은 CLAUDE.md로, 매번 예외 없이 지켜야 하는 것은 hook이나 deny rule로 옮긴다. 인덱스는 200줄 안에서 한 줄 요약과 링크만 둔다.

## 3. 메모리는 비용원이기도 하다
- **쌓인 주의 문구.** Fable 5.2 가이드는 이전 모델용 하네스의 재검토 대상에 "쌓인 규칙·노트·메모리"를 넣고, 이유가 사라진 주의 문구는 지우고 절대 규칙은 범위와 이유를 붙여 다시 쓰라고 한다. 쌓인 주의 문구는 불필요한 승인 요청을 낳는다 [R2:B1, B3, V-R2 #5, #7]. 대상은 Fable 5.2이고 다른 모델로의 일반화는 가설이다.
- **틀린 노트의 전파.** Anthropic 연구 글은 "잘못된 노트 하나가 모든 세션으로 옮겨질 수 있다"고 쓴다 [R2:F2, V-R2 추가 관찰].
- **방법보다 목적.** 같은 글의 실험에서 강한 모델(Opus 4.7, Opus 5)은 "메모리가 무엇을 위한 것인지만 알려 주고 방법은 지시하지 않을 때" 더 나았고, "실패만 기록하라" 같은 고정 규칙은 이득을 잃었다. 약한 모델(Sonnet 4.6)은 지시를 보강하면 점수가 거의 두 배가 됐다 [R2:F2]. 메모리 운용 규칙도 모델 프로파일에 따라 달라진다. 자사 실험이라 외부 재현은 없다.

정리 규칙: 메모리는 주기적으로 대조하고 정리한다. 이유가 사라진 항목, 코드에서 도출 가능해진 항목, CLAUDE.md와 중복되는 항목을 지운다. 과적재 증상과 정리 기준은 [[memory-overuse]]가 정본이다.

## 4. 무엇을 넣고 무엇을 빼나

| 넣는다 | 빼고 다른 자리로 |
|---|---|
| 반복된 교정 피드백, 확인된 선호 | 반드시 지켜야 할 규칙 → CLAUDE.md 또는 hook |
| 코드로 알 수 없는 진행 중 결정과 마감 | 코드·git에서 도출 가능한 구조와 경로 → 저장하지 않음 |
| 외부 자료 위치(트래커, 대시보드) | 절차와 도메인 지식 → 스킬 |
| 한 줄 인덱스와 주제 파일 링크 | 일회성 작업 결과, 긴 스니펫 |

배치 판단의 상세는 [[memory-vs-claude-md-vs-skill]]과 [[harness-decision-framework]]를 본다. 세션 경계에서의 상태 인계는 메모리가 아니라 [[context-reset-vs-compaction]]과 [[state-engineering]]이 다룬다.

## 언제 이 컴포넌트를 쓰지 않는가
- 매번 지켜야 하는 규칙. 회상 층이라 지켜진다는 보장이 없다. CLAUDE.md나 [[enforcement-placement-and-promotion]]의 강제 수단으로 간다.
- 팀과 공유해야 하는 지침. auto memory는 개인 로컬이다. 저장소의 CLAUDE.md, AGENTS.md, 문서에 둔다. Codex 문서도 같은 권고를 한다.
- 현재 작업의 인계. 다음 세션이 읽을 상태는 진행 파일이나 핸드오프 문서가 맞다. 메모리 인덱스를 작업 로그로 쓰면 200줄 한도에 금방 닿는다.
- 이유를 적을 수 없는 주의 문구. 이유 없는 "조심하라"는 쌓여서 승인 정체만 만든다.
- 사용자 자체 API 하네스. Claude Code auto memory 규칙이 아니라 그 하네스의 memory tool 설계를 따른다.

## 관련 자료
- [[memory-overuse]] · [[memory-vs-claude-md-vs-skill]] · [[instruction-file-decay]]
- [[claude-md]] · [[skills]] · [[hooks]] · [[subagent-context-inheritance]]
- [[context-reset-vs-compaction]] · [[state-engineering]] · [[capability-matrix]]

## 출처
- How Claude remembers your project, https://code.claude.com/docs/en/memory (원문 .md, 2026-12-27 확인): auto memory 위치, 200줄/25KB, type 4종, modified, 컨텍스트 지위
- Claude Code CHANGELOG 2.1.348(지시 지위 변경), 2.1.354(한도 초과 시작 경고), https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2026-12-27 확인)
- Create custom subagents §Enable persistent memory, https://code.claude.com/docs/en/sub-agents
- The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory (2026-11-06) [R2:F2]
- Prompting Claude Fable 5.2 §Review prompts and harnesses / §Keep caution from piling up [R2:B1, B3]
- Codex Memories, https://learn.chatgpt.com/docs/customization/memories.md [R3:C13]
- 연구 기록: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/R2-anthropic.md, V-R2.md, R3-openai-cross.md
