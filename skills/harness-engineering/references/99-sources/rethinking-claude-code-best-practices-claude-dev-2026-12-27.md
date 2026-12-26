---
name: rethinking-claude-code-best-practices-claude-dev-2026-12-27
topic: Claude Code 블로그 "Rethinking Claude Code best practices"(2026-12-16) 발췌 — 프롬프트에서 셋업으로, never·always 의 한계, deny rule 과 분류기 순서
category: 99-sources
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: https://claude.dev/blog/rethinking-claude-code-best-practices/ (연구 단계에서 HTML 원문을 내려받아 텍스트로 바꾼 사본으로 대조, 확인일 2026-12-27)
tags: [primary-source, claude-code, best-practices, deny-rule, auto-mode, claude-md, model-migration]
status: active
verification_note: 작성자 Lydia Hallie, 게시일 2026-12-16. 일부 연구 메모가 "A never or always in your CLAUDE.md [is read as absolute]"로 보충했으나 원문은 "is still up to the model"이다(V-R2 #8). auto mode 의 14%·89% 수치는 사람이 위험 명령을 심어 둔 실험이며 실제 빈도가 아니다(원문 스스로 명시, R2:D17).
---

# Rethinking Claude Code best practices 발췌 (2026-12-16 게시, 2026-12-27 확인)

## 핵심 한 줄
Claude Code 팀이 모범사례가 "프롬프트에서 셋업으로" 옮겨 갔다고 쓰고, 깨지면 안 되는 규칙은 산문이 아니라 deny rule·hook·CI 로 두라고 한 원문 스냅샷이다.

## 원문 발췌
> "Our best practices moved from the prompt to your setup."

> "Older models often needed that, but newer models like Opus 5.5 are a lot better at understanding what you mean."

> "You can start by running /doctor prompt-audit and going through the edits it proposes. It's worth doing this again whenever you move to a new model, since that's when your instructions get outdated."

> "A never or always in your CLAUDE.md is still up to the model. So if it really can't be broken, it should be a deny rule, a hook or a CI check."

> "Now it essentially comes down to one question: if Claude gets this wrong once, can you take it back?"

> "If you have a deny rule for a specific tool call in your project, Claude Code looks at this rule before the auto mode classifier even looks at it. In fact, if a tool call matches a deny rule, the classifier never even sees it."

## 읽을 때 주의
- Fable 5.2 가이드는 never 를 모델이 "절대로 받아들인다"고 쓰고, 이 블로그는 "결국 모델 재량"이라고 쓴다. 이유는 다르지만 결론(구조로 옮겨라)은 같다. 두 주장을 한 출처로 묶지 않는다.
- 일부 기능(auto mode 기본화, Projects, Code Review 등)은 플랜·beta 조건이 있다.

## 관련 자료
- [[trust-security]] — deny rule 과 되돌릴 수 없는 행동
- [[enforcement-placement-and-promotion]] — 산문 규칙을 구조로 옮기는 기준
- [[model-adaptive-harness]] — 모델 교체 시 지시 재점검
- [[claude-code]] — 런타임 프로파일

## 출처
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, Lydia Hallie)
- 검증: evidence/harness-engineering-20261227/research/V-R2.md #8
