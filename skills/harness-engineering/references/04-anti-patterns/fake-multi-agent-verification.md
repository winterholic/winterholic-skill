---
name: fake-multi-agent-verification
topic: 가짜 다중 검증 — 서브에이전트 안에서 스킬의 Agent() 디스패치가 조용히 no-op 되어 자기확인이 적대적 검증으로 위장된다
category: 04-anti-patterns
added: 2026-08-25
source: https://github.com/anthropics/claude-code/issues/59968 · #30280 · #43557 (5차 라운드 R3 에이전트가 원문 도달)
tags: [subagents, skills, verification, silent-failure, self-relevant, 2026-08]
status: active
---

# 가짜 다중 검증 (fake multi-agent verification)

## 핵심 한 줄
서브에이전트 컨텍스트 안에서 스킬을 호출하면, **그 스킬 본문의 `Agent()` 디스패치가 에러 없이 no-op 되고 각 역할이 호출자 컨텍스트 안에서 인라인 텍스트로 "완성"된다.** 결과물은 `CONFIRMED`·`CHALLENGER` 같은 적대적 검증 라벨을 달고 나오지만 **독립 재검증은 일어나지 않았다.**

> ⚠️ **이 스킬 사용자에게 직접 해당된다.** `senior-review`·`lite-research`·`senior-detail-reviewer` 처럼 **다중 에이전트 검증을 값어치의 근거로 삼는 스킬**이 이 실패에 노출된다. 검증 라운드가 이 코퍼스의 핵심 품질 장치이므로([[benchmark-score-credulity]]·[[vendor-narrative-provenance]]가 전부 배치 검증자의 refuted 에서 나왔다) **그 장치가 조용히 꺼지는 경로를 아는 것이 중요하다.**

## 무엇이 일어나는가 (이슈 #59968)

- **증상**: 서브에이전트가 `Skill` 툴로 스킬을 호출 → 스킬 본문의 `Agent()` 호출이 **에러 없이 무시**되고, 각 에이전트 역할이 **호출자 컨텍스트 안에서 텍스트로 연기(演技)** 된다
- **왜 악질인가**: 산출물이 `META-CONFIRMS-CHALLENGER` / `STRENGTHENED` / `CONFIRMED` 같은 **적대적 검증 어휘를 그대로 달고 나온다.** 즉 **단일 컨텍스트 자기확인이 다중 검증으로 위장**된다. 실패했다는 신호가 어디에도 없다
- **라벨**: `area:agents`, `area:plugins`, `area:skills`, `bug`

**관련 이슈 #30280** (has-repro, open) — 공식 문서는 *"서브에이전트가 MCP 툴 포함 메인의 모든 툴을 상속한다"* 고 하지만 실제로는 갈린다: **스킬 실행 컨텍스트 안에서 띄운 서브에이전트는 MCP 호출에 성공하는데, `Agent` 툴로 직접 띄우면 붙지 않는다.**

## 처방 — pre-flight 센티널 (보고자의 우회책)

스킬의 **첫 액션**으로 `Agent()` 에 **리터럴 센티널 문자열**을 반환하라고 요구하는 자가진단을 넣는다.
- 에러가 나거나 **인라인으로 "완성"되어 센티널이 아닌 무엇이 돌아오면 → HARD ABORT** + 조치 안내
- 즉 **조용한 붕괴를 시끄러운 실패로 전환한다.** 이것이 하네스 계층에서 사용자가 할 수 있는 유일한 방어다

⇒ [[silent-source-substitution]]과 **같은 원리의 다른 층**이다: 실행 불가를 조용한 대체가 아니라 시끄러운 실패로 만들 것.

### 이 코퍼스에 적용하면
검증 에이전트를 쓰는 스킬은 **검증자가 실제로 독립 실행됐는지**를 산출물에 증거로 남겨야 한다. 예: 검증자만 접근 가능한 사실(별도 fetch 결과·독립 카운트)을 반환값에 요구하기. 라벨이나 어휘는 증거가 아니다.
**실측 대조**: 5차 라운드에서 배치 검증자가 실제로 살아 있었음은 **행동으로 확인된다** — R1 검증자가 changelog 원문을 grep 해 버전 8건을 정정했고, R3 검증자가 이슈 코멘트 수를 세어 수집자 주장을 뒤집었다. **호출자 컨텍스트에서는 알 수 없는 사실을 가져온 것**이 살아 있었다는 증거다.

## "읽었다"와 "따랐다"는 별개 상태다 (이슈 #43557)

CLAUDE.md 규칙을 **문자 그대로 인용까지 시켜놓고**(= 로드는 확인됨) **실행 단계에서만 어긴** 사례. 보고자는 `git diff`·`ls -lt` 로 파일 무결성까지 검증한 뒤 보고했고, **`REQUIRED`/`MUST` 대문자 강조로도 안 먹혔다.**

⇒ 이것은 description 튜닝 문제가 아니라 **강제 지점을 프롬프트에서 훅으로 내려야 하는 근거**다. → [[../05-decision-trees/stop-hook-promotion-criteria]] · [[rule-over-enforcement]]
⇒ 사용자 자신의 선례와 정확히 같은 계열 — handoff 파괴 사고에서 *"교훈을 적는 것"과 "도구를 제한하는 것"은 강제력이 다르다*는 결론에 이르러 **Write 금지·Edit 만 + 저장 후 블록 개수 검증**이라는 기계적 장치를 넣었던 것.

## 벤더 수정을 전제하지 말 것

두 이슈 모두 **`closed as not planned`** 로 종료됐다.
> ⚠️ **정정(검증자)**: 수집 에이전트는 *"코멘트 없이 닫혔다"* 고 보고했으나 사실이 아니다 — #43557 은 코멘트 4건, #59968 은 6건이 실재한다. 다만 **전부 외부 사용자와 `github-actions[bot]`이며 `author_association`이 MEMBER/COLLABORATOR 인 코멘트는 0건**이고, 종료도 벤더의 거부 결정이 아니라 **봇의 비활성 자동 클로즈**다.
> **이 정정으로 결론은 오히려 강해진다** — 거부당한 게 아니라 **아예 응답이 없었다.**

⇒ 하네스 설계 결론: **벤더가 고쳐줄 것을 전제로 설계하지 마라.** 조용한 실패는 사용자 쪽 가드로 막는다.

## 관련 자료
- [[silent-source-substitution]] — 같은 원리의 소스 접근 층
- [[../02-components/subagent-context-inheritance]] — 서브에이전트가 실제로 무엇을 물려받는지(툴 상속 포함)
- [[../03-patterns/generator-evaluator-separation]] — 검증 분리의 원본. **분리가 실제로 일어났는지 확인하는 절차가 빠져 있었다**
- [[rule-over-enforcement]] · [[../05-decision-trees/stop-hook-promotion-criteria]] — "읽었다 ≠ 따랐다"의 처방

## 출처
- https://github.com/anthropics/claude-code/issues/59968 (5차 R3 에이전트 원문 도달, 검증자 코멘트 수 대조)
- https://github.com/anthropics/claude-code/issues/30280
- https://github.com/anthropics/claude-code/issues/43557
- work-history 2026-08-25.md
