---
name: harness-engineering-codex-openai-2026-12-27
topic: OpenAI "Harness engineering: leveraging Codex in an agent-first world"(2026-02-11) 발췌 — 지도형 AGENTS.md, 린트 오류 메시지의 수정 지시, doc-gardening
category: 99-sources
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: https://openai.com/index/harness-engineering/ (연구 단계에서 HTML 원문을 내려받아 텍스트로 바꾼 사본으로 대조, 확인일 2026-12-27)
tags: [primary-source, openai, codex, agents-md, linter, doc-gardening, harness-engineering]
status: active
verification_note: 작성자 Ryan Lopopolo, 게시일 2026-02-11 (V-R3 #5 확인). 벤더 자사 사례이며 통제 비교 수치는 없다. "executable docs"라는 표현은 원문에 없고 "executable plans"가 한 번 나온다(V-R3 #8). 초기 scaffold 는 "Codex CLI using GPT-5"로 생성됐다고 적혀 있다(V-R5).
---

# OpenAI Harness engineering 발췌 (확인일 2026-12-27)

## 핵심 한 줄
수동 코드 0줄로 제품을 만든 OpenAI 팀이 "저장소가 기록 시스템, AGENTS.md 는 약 100줄짜리 목차, 린트 오류 메시지가 수정 지시를 주입, 정리는 백그라운드 에이전트"로 하네스를 설명한 원문 스냅샷이다.

## 원문 발췌
> "Over the past five months, our team has been running an experiment: building and shipping an internal beta of a software product with 0 lines of manually-written code."

> "Humans steer. Agents execute."

> "One of the earliest lessons we learned was simple: give Codex a map, not a 1,000-page instruction manual. We tried the "one big AGENTS.md" approach. It failed in predictable ways"

> "A short AGENTS.md (roughly 100 lines) is injected into context and serves primarily as a map, with pointers to deeper sources of truth elsewhere."

> "Because the lints are custom, we write the error messages to inject remediation instructions into agent context."

> "A recurring "doc-gardening" agent scans for stale or obsolete documentation that does not reflect the real code behavior and opens fix-up pull requests."

> "In a system where agent throughput far exceeds human attention, corrections are cheap, and waiting is expensive. This would be irresponsible in a low-throughput environment."

> "This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet."

## 읽을 때 주의
- 저자 스스로 일반화를 경계한다(마지막 인용). 처리량이 낮은 환경에서는 같은 병합 정책이 무책임하다고 쓴다.
- 수치(약 100만 줄, PR 약 1,500건, 엔지니어당 하루 3.5 PR)는 자사 보고이고 비교군이 없다.

## 관련 자료
- [[harness-lifecycle]] — doc-gardening 과 기술부채 관리
- [[environment-engineering]] — 린트·CI 를 에이전트용 피드백으로 쓰는 설계
- [[context-engineering]] — 지도형 지시 파일
- [[codex]] — 런타임 프로파일

## 출처
- https://openai.com/index/harness-engineering/ (2026-02-11, Ryan Lopopolo)
- 검증: evidence/harness-engineering-20261227/research/V-R3.md #5·#6·#7·#8, V-R5.md R5-12
