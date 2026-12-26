---
name: getting-started-with-loops-anthropic-2026-07-07
topic: Anthropic 공식 "Getting started with loops" (2026-06-30) 핵심 발췌
category: 99-sources
added: 2026-07-07
source: https://claude.com/blog/getting-started-with-loops (WebFetch 직접, 확인일 2026-07-07)
tags: [primary-source, loops, goal, schedule, 2026-06]
status: active
---

# Getting started with loops — 원문 핵심 발췌 (2026-07-07 확인)

← [[../03-patterns/loop-engineering]]의 1차 자료 (공식 측 입장).

## 정의·유형

- 정의: "loops as agents repeating cycles of work until a stop condition is met"
- 4유형: turn-based(수동) / goal-based(`/goal`, "Tasks that have verifiable exit criteria") / time-based(`/loop` 로컬, `/schedule` 클라우드) / proactive("Recurring streams of well-defined work: bug reports, issue triage, migrations, dependency upgrades")

## 절제·검증 요구 (verbatim)

- "Not all tasks require complex loops; start with the simplest solution and use these patterns selectively."
- "The quality of a loop's output depends on the system around it"
- "The more quantitative the checks are, the easier it is for Claude to self-verify"
- "A reviewer with fresh context is less biased"
- "Define clear success and stop criteria" (과잉 반복 방지)
- 토큰 관리: 대규모 실행 전 소규모 데이터셋으로 파일럿

## 주목점
공식 글은 'loop engineering'이라는 커뮤니티 용어를 정면 채택하지 않음 — "designing loops" 프레임으로 절제된 수용.
