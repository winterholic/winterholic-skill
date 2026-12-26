---
name: claude-code-whats-new-w23-w26-2026-07-07
topic: Claude Code 공식 whats-new 페이지 Week 23–26 원문 발췌
category: 99-sources
added: 2026-07-07
source: https://code.claude.com/docs/en/whats-new (WebFetch 직접, 확인일 2026-07-07)
tags: [primary-source, whats-new, 2026-06]
status: active
---

# Claude Code What's New — Week 23–26 원문 발췌 (2026-07-07 확인)

← [[../01-fundamentals/2026-06-claude-code-updates]]의 1차 자료.

## Week 26 (June 22–26, 2026, v2.1.185–v2.1.193)
> **`claude mcp login`**: authenticate a configured MCP server from your shell instead of the interactive `/mcp` menu, and clear its stored credentials later with `claude mcp logout`.
> Also this week: **shell mode responds to command output** (`! npm test` gets an explanation without a second prompt); **`/rewind`** can resume a conversation from before `/clear` was run; and **background subagents** now surface permission prompts in the main session instead of auto-denying.

## Week 25 (June 15–19, 2026, v2.1.178–v2.1.183)
> **Artifacts**: turn a session's output into a live, shareable page on claude.ai that updates in place as the session works, now in beta on Team and Enterprise plans.
> Also this week: **deny and ask rules match tool parameters** with `Tool(param:value)`, for example `Agent(model:opus)`; **`/config key=value`** sets any setting from the prompt, in `-p` mode, and from Remote Control; and **auto mode blocks destructive git commands** when you didn't ask to discard local work.

## Week 24 (June 8–12, 2026, v2.1.166–v2.1.176)
> **`/cd`**: move the current session to a new working directory mid-conversation without rebuilding the prompt cache.
> Also this week: **sub-agents can spawn their own sub-agents** (background chains are capped at five levels deep); **`--safe-mode`** starts Claude Code with all customizations disabled for troubleshooting; and **`fallbackModel`** configures up to three fallback models tried in order.

## Week 23 (June 1–5, 2026, v2.1.158–v2.1.165)
> **Auto mode on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry**: auto mode is now available on third-party providers for Opus 4.7 and Opus 4.8, replacing permission prompts with background safety checks.
> Also this week: **safer automatic edits** prompt before writing files that can run code in `acceptEdits` mode; **`/plugin list`** prints your installed plugins inline; and **version requirements** let managed deployments require an approved Claude Code version range.

## Sonnet 5 (검색 확인, 원문 직접 fetch 미수행)
검색 결과 요약 (platform.claude.com/docs 다수 페이지 일치):
> "Claude Sonnet 5 supports the 1M token context window by default (1M tokens is both the default and the maximum; there is no smaller context variant)." — 128k max output, adaptive thinking.
> 프로모션 가격 $2/$10 per MTok through 2026-08-31, 이후 $3/$15.
> "Claude Sonnet 5 uses a new tokenizer that produces approximately 30% more tokens for the same text" (확인 필요 — 원문 미확인)

출처 URL: https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5 · https://code.claude.com/docs/en/model-config
