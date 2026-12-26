---
name: fable-5-2-harness-review-anthropic-2026-12-27
topic: Prompting Claude Fable 5.2 가이드 발췌 — 이전 모델용 하네스 재검토 7종과 effort 보정 문구 원문
category: 99-sources
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (연구 단계에서 .md 원문을 내려받은 사본으로 대조, 확인일 2026-12-27)
tags: [primary-source, fable-5-2, migration, effort, harness-review, anthropic]
status: active
verification_note: 문서 자체에 게시일 표기가 없다. Fable 5.2 출시일은 2026-11-09(release notes, V-R2 확인)이다. 모든 처방의 근거는 "In Anthropic's testing"이며 대상 모델은 Fable 5.2 다. 다른 모델로 넓히는 것은 가설이다.
---

# Prompting Claude Fable 5.2 발췌 (확인일 2026-12-27)

## 핵심 한 줄
Anthropic 이 "이전 모델용 지시와 개입이 비용을 올리거나 부작용을 내거나 효과가 없어졌다"고 공식 문서에 적고 재검토 대상 7종을 나열한 원문 스냅샷이다.

## 원문 발췌

### Review prompts and harnesses designed for earlier models
> "As you migrate to Claude Fable 5.2, review your prompts and harnesses. In Anthropic's testing, some instructions and interventions designed for earlier models raised cost, caused side effects, or no longer had an effect."

재검토 대상 7항목(원문 굵은 제목 그대로):
1. "Standing instructions to delegate"
2. "A token budget shown to the model" — "removing a large budget lowered cost, with equivalent performance."
3. "Harness code that edits earlier turns" — "Apart from compaction and context editing, keep the history append-only. That keeps the cache hit rate high, and no thinking is dropped."
4. "The "treat that answer as done" lines" — "The model also became far less likely to point out mistakes in its earlier answers."
5. "Instructions to think less" — "On Claude Fable 5.2, this addition doesn't stop the model from thinking at `medium` and above."
6. "Style rules for writing" — "Claude Fable 5.2 follows them closely, so a hard limit … can make its prose choppy."
7. "Rules, notes, and memories that have built up" — "Memory files, notes, and instruction files collect cautions over time, and the model might have written some of them itself. Before you migrate, delete cautions whose reason no longer holds, and rewrite absolute rules with their scope and reason."

### Calibrate effort
> "Effort levels rank the same way across Claude models, but the amount of thinking at each level can differ. So, rerun your effort sweep rather than carrying over a setting you tuned on Claude Fable 5.1 or Claude Opus 5.5."

> "You get most of the capability gain when using `high` effort. … Above `high`, gains are uneven and task-dependent."

## 읽을 때 주의
- 4번 "treat that answer as done"은 Opus 5.5 가이드에도 같은 방향의 경고가 있다. 두 모델에서 정반대 효과라는 서술은 틀렸다(V-R2 #9). Fable 5.2 에서 정도가 훨씬 크다.
- 7항목이다. 일부 연구 메모의 "6종"은 개수 오기다(V-R2 #5).

## 관련 자료
- [[model-adaptive-harness]] — 이 7항목을 모델 교체 재평가에 쓰는 법
- [[harness-lifecycle]] — 모델 마이그레이션 절차
- [[cost-performance]] — effort 와 캐시 문구의 비용 측면
- [[claude-fable-5-2]] — 모델 프로파일

## 출처
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (§Review prompts and harnesses designed for earlier models, §Calibrate effort)
- 검증: evidence/harness-engineering-20261227/research/V-R2.md #5·#9
