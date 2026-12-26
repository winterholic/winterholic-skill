---
name: context-engineering-claude5-anthropic-2026-07-24
topic: "The new rules of context engineering for Claude 5 generation models" (2026-07-24) 원문 발췌
category: 99-sources
added: 2026-08-25
source: https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (WebFetch 직접, 확인일 2026-08-25)
tags: [primary-source, scaffolding, context-engineering, 2026-07]
status: active
---

# 원문 발췌 — 2026-07-24, Thariq Shihipar (MTS, Anthropic)

← [[../04-anti-patterns/vendor-narrative-provenance]]의 1차 자료.

## verbatim 인용

> **"We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations."**

> **"We rolled out a new command called `claude doctor,` which will help you do this automatically."**

과잉 제약에 대해 (수집 에이전트 인용, 메인 재확인 필요):
> *"Avoid making them overconstrained, **except in highly important areas**"*

시스템 프롬프트에 대해:
> *"this is where you should spend a lot of time"*

## 권고 6가지 (본문 확인)

1. 경직된 규칙 대신 Claude의 **판단**에 맡겨라
2. 사용 **예시**를 주지 말고 **툴 인터페이스를 잘 설계**하라
3. **progressive disclosure** — 미리 넣지 말고 필요할 때 로드하라
4. 툴 설명을 단순화하고 **여러 곳에 같은 지시를 반복하지 마라**
5. 수동 CLAUDE.md 대신 **자동 메모리**에 의존하라
6. 단순 명세보다 **코드·HTML 아티팩트·테스트 스위트** 같은 풍부한 형식을 참조하라

## 문서가 스스로 밝힌 배경

구세대 모델은 판단력이 없어 가드레일이 필요했다(예: *"never write multi-paragraph docstrings"*). 그 제약이 신세대에서 불필요해졌으나 **이전 Claude 버전에는 여전히 적용될 수 있다**.
자기 진단 사례로 *"leave documentation as appropriate"* vs *"DO NOT add comments"* 같은 **자사 CLAUDE.md 내부의 상충 지시**를 든다.

## ⚠️ 이 문서를 인용할 때의 주의

- **본문에 eval 이름·태스크 수·샘플 수·신뢰구간이 없다.** "80%"와 "no measurable loss"라는 두 표현뿐이고 재현 경로가 없다
- 단어 수(2,686 → 약 514, memory 비활성 기준)는 **본문이 아니라 2차 보도** 수치다 — 원문에서 확인되지 않았다
- 게재 위치가 `anthropic.com/engineering`이 아니라 제품 도메인 `claude.com/blog`
- **이 글은 "하네스를 걷어내라"가 아니다.** progressive disclosure를 강하게 쓰라 하고, verification skill을 만들어 CLAUDE.md에서 참조하라 하며, 시스템 프롬프트에 시간을 많이 쓰라고 한다. 실제 권고는 **과잉 제약 제거**다
