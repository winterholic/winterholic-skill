---
name: two-instance-skill-authoring
topic: 스킬 품질은 저자 인스턴스의 자기평가가 아니라 fresh 인스턴스의 실사용 관찰로 검증한다
category: 03-patterns
added: 2026-06-05
source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (deep-research 2026-06-05 경유 — 원문 직접 재확인 권장)
tags: [skill-authoring, eval, generator-evaluator, learning-loop, description-tuning]
status: revised-2026-12-27
last_verified: 2026-12-27
volatility: runtime
revision_note: fresh 인스턴스 관찰을 정량화하는 공식 경로 두 가지(claude plugin eval의 tool_used Skill grader, skill-creator trigger eval 루프)와 그 한계(격리 환경, test 재사용 오염)를 추가했다.
verification_note: Anthropic best-practices doc의 "Develop Skills iteratively with Claude" 절을 deep-research(2026-06-05, 3-0 검증)에서 verbatim 확보. 단 본 reference 작성 시 원문 직접 fetch는 미수행 → 인용은 신뢰하되 best-practices doc 원문 대조 권장.
---

# 이중 인스턴스 저작 루프 (Claude A / Claude B)

## 핵심 한 줄
스킬을 만든 인스턴스(A)는 자기 의도를 알아 트리거·해석에 편향된다. **fresh 인스턴스(B)가 description·본문만으로 실제 태스크에서 써보게 하고, 거기서 드러난 gap을 A에 되먹여야** "가정이 아니라 관찰된 행동"에 근거해 스킬이 개선된다.

## 본문

### Anthropic 공식 권장
best-practices doc "Develop Skills iteratively with Claude" (verbatim):
> "Work with one instance (Claude A) to create a Skill used by other instances (Claude B)... Claude B (a fresh instance)... If Claude B struggles, return to Claude A with specifics... improves Skills based on observed behavior rather than assumptions."

### 왜 이게 중요한가
- **저자의 저주**: 스킬을 작성한 세션은 그 의도·맥락을 이미 컨텍스트에 갖고 있어, description이 부실해도 "알아서" 트리거하고 본문 모호성을 메워 읽는다. 실사용 환경과 다름.
- **fresh 인스턴스는 description/SKILL.md만으로 동작** → 트리거가 실제로 걸리는지, 본문 지시가 오해 없이 실행되는지를 *행동으로* 노출한다. skill triggering이 name/description preload에만 의존한다는 사실([[skill-description-tuning]])과 정확히 맞물림.

### 본 사용자 셋업과의 접점
- 학습 루프(weekly-review → harness-engineering 굳히기 → 갱신)에서 **"굳히기 전 fresh 세션 dry-run"** 단계를 끼우면, description 트리거 실패·본문 모호성을 *사전*에 발견. 현재는 사후(skills-estimate 점수화).
- **skills-estimate와 상보**: estimate는 정적 rubric 채점(91.4/A+ 등), two-instance는 동적 행동 관찰. 점수는 높은데 fresh 세션에서 안 걸리는 스킬을 estimate만으론 못 잡음.
- [[generator-evaluator-separation]]의 한 구현형: A=generator, B=관찰 기반 evaluator. 단 B는 점수 매기는 게 아니라 *실제로 써보다 막히는* 방식의 평가.

### 트레이드오프
- 비용: fresh 세션 1회 추가 (컨텍스트 리셋·재기동). 작은 스킬·자명한 트리거엔 과함.
- 이득이 큰 경우: **description 트리거가 생명인 스킬**(caveman·handoff처럼 자동 발동 의존), 본문이 길어 오독 위험이 있는 스킬. 이득>비용일 때만 적용(굳히기 일반 원칙과 동일).

### 관찰을 숫자로 바꾸는 경로 (2026-12 추가)
fresh 인스턴스 dry-run은 정성 관찰이다. 같은 원리를 반복 측정으로 바꾸는 공식 경로가 두 가지 있다.

| 경로 | 무엇을 재나 | 주의 |
|---|---|---|
| `claude plugin eval`(v2.1.269+) | 케이스당 기본 3회 × with/without arm. `tool_used: Skill` grader로 트리거율, 결과 grader로 효과 Δ | 각 run이 임시 HOME에서 돌아 개인 설정과 경쟁 스킬이 없다. 인접 스킬 스텁을 동봉해야 실사용에 가깝다 [Official Doc · R2:D3, R6:R6-01·05] |
| skill-creator trigger eval | should/should-not 쿼리 20개, 60/40 분할, 쿼리당 3회, 최대 5회 반복 | test 점수로 고르면 test가 validation이 된다. 잠긴 holdout을 따로 둔다 [OSS Implementation(vendor) · R6:R6-08·09] |

두 도구는 파일 형식이 호환되지 않는다 [R2:D3]. 측정 설계와 이 스킬 자신의 실측 사례는 [[skill-description-tuning]] §4·§5. 저자 인스턴스(A)가 eval 세트까지 만들면 같은 편향이 세트에 들어가므로, holdout 질의는 A가 보지 못하게 둔다.

## 관련 자료
- [[harness-evaluation]] — 평가 방법 hub
- [[skill-description-tuning]] — fresh 인스턴스가 트리거에 실패하는 1차 원인은 name/description
- [[generator-evaluator-separation]] — 생성자/평가자 분리의 인스턴스 분리형 구현
- [[../06-case-studies/verification-evolution]] — 사용자 스킬 진화 사례 (사후 점수화 흐름)

## 출처
- Anthropic best-practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (deep-research 2026-06-05 경유, 3-0 검증)
- 관련 종합: `wiki/engineering/harness/harness-eng-bp-comparison-2026-06-05.md` (Obsidian)
