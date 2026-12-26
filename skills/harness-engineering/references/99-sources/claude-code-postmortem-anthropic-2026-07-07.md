---
name: claude-code-postmortem-anthropic-2026-07-07
topic: Anthropic 공식 포스트모템 "An update on recent Claude Code quality reports" (2026-04-23) 발췌
category: 99-sources
added: 2026-07-07
source: https://www.anthropic.com/engineering/april-23-postmortem (WebFetch 직접, 확인일 2026-07-07)
tags: [primary-source, postmortem, regression, 2026-04]
status: active
---

# 포스트모템 원문 발췌 (2026-07-07 확인)

← [[../04-anti-patterns/product-layer-silent-regression]]의 1차 자료.

## 3건 verbatim

1. "On March 4, we changed Claude Code's default reasoning effort from `high` to `medium`" ... "We reverted this change on April 7" — "This impacted Sonnet 4.6 and Opus 4.6"
2. "On March 26, we shipped a change to clear Claude's older thinking from sessions" (idle당 1회 의도가 버그로 매 턴 실행) ... "We fixed it on April 10" — Sonnet 4.6·Opus 4.6 영향
3. "On April 16, we added a system prompt instruction to reduce verbosity" ... "was reverted on April 20" — "This impacted Sonnet 4.6, Opus 4.6, and Opus 4.7" / "One of these evaluations showed a 3% drop for both Opus 4.6 and 4.7"

## 종결·감지

- "All three issues have now been resolved as of April 20 (v2.1.116)"
- "While we began investigating reports in early March, they were challenging to distinguish from normal variation in user feedback at first, and neither our internal usage nor evals initially reproduced the issues"

## 원문에 없는 것 (중요 — 인용 시 출처 분리)

- **AMD 세션 분석(read-to-edit 6.6→2.0)·일 비용 $12→$1,504·BridgeBench 수치는 이 문서에 없음** — 전부 3rd-party(buildthisnow 등) 출처.
- "Length limits: keep text between tool calls to ≤25 words" 정확 문구도 3rd-party 스니펫 경유 — 원문 직접 확인 아님.
