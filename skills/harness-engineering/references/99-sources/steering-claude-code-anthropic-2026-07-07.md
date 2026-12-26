---
name: steering-claude-code-anthropic-2026-07-07
topic: Anthropic 공식 "Steering Claude Code" (2026-06-18) 핵심 발췌
category: 99-sources
added: 2026-07-07
source: https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more (WebFetch 직접, 확인일 2026-07-07)
tags: [primary-source, steering, 2026-06]
status: active
---

# Steering Claude Code — 원문 핵심 발췌 (2026-07-07 확인)

← [[../05-decision-trees/steering-mechanisms-official]]의 1차 자료.

## verbatim 인용

- CLAUDE.md: "Keep CLAUDE.md under 200 lines, give it an owner, and review changes to it like code."
- Rules: "Path-scoped rules allow you to load rule instructions only when relevant by adding a paths field."
- Skills: "Instructions that are procedural, like deploy workflows, release checklists, or review processes, belong in a skill."
- Subagents: "Use a subagent when a side task would clutter your main conversation with intermediate results you won't reference again."
- Hooks: "Use hooks for anything that should happen deterministically."
- Append system prompt (다량 지시 경고): "adherence diminishes with volume, particularly when instructions contradict"

## when-NOT 요지 (WebFetch 요약 기반)

- CLAUDE.md에 절차적 워크플로 ❌ (→skill), 절대 제약 ❌ (→hook/permission)
- unscoped rule로 다지점 관심사 ❌ (→path-scoped)
- 매 단계 조종이 필요한 절차에 subagent ❌
- output styles 가벼운 커스텀 ❌ — 기본 보안·검증 지시를 대체함
- managed settings = 로컬 오버라이드 불가한 조직 가드레일
