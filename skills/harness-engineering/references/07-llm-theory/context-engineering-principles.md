---
name: context-engineering-principles
topic: Context Engineering 원리 — attention budget·고신호 최소 토큰·고갈 자원 (Anthropic 공식)
category: 07-llm-theory
added: 2026-07-07
source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (WebFetch 직접 확인 2026-07-07)
tags: [context-engineering, attention-budget, compaction, note-taking, just-in-time]
status: active
verification_note: 본문 직접 fetch, verbatim 확보. 글 자체의 학술 인용(Chroma context rot·working memory·arXiv 1706.03762·2306.15595)도 채록.
---

# Context Engineering 원리

## 핵심 한 줄
**"Good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."** — 컨텍스트는 attention budget을 소모하는 유한 자원이며, 하네스의 모든 컴포넌트 결정(스킬·룰·훅·메모리)은 결국 이 예산의 배분 문제다.

## 공식 원리 (verbatim)

1. **Attention budget**: "LLMs have an 'attention budget' that they draw on when parsing large volumes of context." / "Every new token introduced depletes this budget by some amount."
2. **한계효용 체감**: "Context, therefore, must be treated as a finite resource with diminishing marginal returns." / "Treating context as a precious, finite resource will remain central to building reliable, effective agents."
3. **장기 작업 3전략** (공식 정의):
   - **Compaction**: "taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary."
   - **Structured note-taking (agentic memory)**: "the agent regularly writes notes persisted to memory outside of the context window."
   - **Sub-agents**: "Rather than one agent attempting to maintain state across an entire project, specialized sub-agents can handle focused tasks with clean context windows."
4. **Just-in-time retrieval**: "Agents built with the 'just in time' approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools." — 전부 미리 로드하지 말고 참조만 유지.

## 글 자체의 학술 인용 (근거 사슬)
- Context rot — Chroma Research (research.trychroma.com/context-rot) → 본 라이브러리 [[context-rot-length-vs-performance]]와 동일 출처
- Working memory 용량 유추 — Cowan 계열 (journals.sagepub.com/doi/abs/10.1177/0963721409359277)
- Transformer 구조 — arXiv:1706.03762 · position encoding interpolation — arXiv:2306.15595

## 하네스 결정에의 매핑 (자문용)

| 원리 | 라이브러리 대응물 |
|------|----|
| 고신호 최소 토큰 | [[../04-anti-patterns/description-bloat]] · CLAUDE.md 200줄([[../05-decision-trees/steering-mechanisms-official]]) |
| just-in-time | [[../03-patterns/progressive-disclosure]](스킬) · path-scoped rules([[../02-components/rules]]) |
| compaction/reset | [[../03-patterns/context-reset-vs-compaction]] |
| sub-agent 격리 | [[../02-components/subagents]] |
| note-taking | 메모리·handoff (사용자 셋업의 handoff 스킬이 정확히 이 구현) |

1M 컨텍스트(Sonnet 5) 시대에도 유효 — 예산이 커진 것이지 무한해진 게 아니고, [[context-rot-length-vs-performance]]의 성능 감쇠는 길이에 비례해 여전히 작동.

## 관련 자료
- [[context-rot-length-vs-performance]] · [[../01-fundamentals/prompt-vs-context-vs-harness]]
