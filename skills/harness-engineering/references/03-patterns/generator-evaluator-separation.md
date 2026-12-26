---
name: generator-evaluator-separation
topic: 평가 방식 선택 기준 — self-check부터 사람 리뷰까지, 위험·복잡도·검증 가능성으로 고른다
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: experiment
source: https://www.anthropic.com/engineering/harness-design-long-running-apps · https://www.anthropic.com/research/building-effective-agents · https://cognition.com/blog/multi-agents-working · arXiv 2608.18091·2609.30048·2606.20093(preprint) · Claude Code 블로그·plugin-evals 문서
tags: [generator-evaluator, evaluator-optimizer, self-review, independent-evaluator, cross-model, llm-judge, human-review, verification]
status: revised-2026-12-27
revision_note: "분리의 본질은 모델 무관하게 유효"라는 결론을 원문 조건(현재 모델이 혼자 안정적으로 못 하는 작업일 때만 비용 값을 함, 평가는 끝에 1회)으로 교체했다. 평가 방식 7종의 선택 기준, 평가자 자체의 실패 모드, 라벨 효과와 자기선호 근거의 강도를 추가했다. Stripe 절은 결정과 무관해 삭제했다.
verification_note: harness-design 인용은 요약기 경유다. 자기선호·라벨 효과 연구는 abstract 수준 확인이고 preprint다(2608.18091은 arXiv comment에 EMNLP Findings 2026 표기, 학회 기록 미대조).
---

# 평가 방식 선택: Generator와 Evaluator를 언제 나누나

## 핵심 한 줄
평가자를 붙일지는 작업의 **위험, 복잡도, 검증 가능성**으로 정한다. 기계로 검증할 수 있으면 결정론적 검사가 먼저이고, 독립 평가자는 현재 모델이 혼자 안정적으로 못 하는 작업에서만 비용 값을 한다. 독립성의 실질은 역할 이름이 아니라 **컨텍스트 비공유**다.

## 1. 원 글이 실제로 한 말

- "Tuning a standalone evaluator to be skeptical turns out to be far more tractable than making a generator critical of its own work." [Official Eng Research · harness-design · [[generator-evaluator-anthropic-harness-design-2026-05-26]]]
- 같은 글은 evaluator가 **현재 모델이 혼자 안정적으로 못 하는 작업일 때** 비용 값을 한다고 조건을 단다. Opus 4.6에서 sprint를 없애면서 평가를 **끝에 1회**로 옮겼고 planner와 evaluator는 남겼다 [R1a:C1, 요약기 경유].
- 초기 evaluator는 실제 버그를 찾고도 스스로 축소해 승인했다 [Official 발표 · R5:R5-19]. 평가자도 튜닝이 필요하다는 뜻이다.
- 공식 패턴명은 Evaluator-Optimizer다. 쓰지 말 조건: 첫 시도 품질이 이미 충분하다, 평가 기준이 주관적이거나 불명확하다, 시간·비용 제약이 품질 개선보다 크다, 실시간 응답이 필요하다 [Official Eng Research · building-effective-agents].

## 2. 평가 방식 7종과 선택 기준

| 방식 | 맞는 조건 | 한계 |
|---|---|---|
| self-check(작성 중 점검) | 위험 낮음, 되돌리기 쉬움 | 자기 맥락에 갇힘 |
| self-review(같은 컨텍스트 재검토) | 사소한 실수 잡기 | 같은 가정을 공유한다 |
| deterministic verification(테스트·lint·타입·스크립트) | 정답을 기계가 판정할 수 있다 | 검사가 덮는 범위만 본다 |
| independent evaluator(맥락 없는 fresh 인스턴스) | 검증이 판단을 요구하고 오류 비용이 크다 | 토큰 비용, 평가자 오판 |
| cross-model(다른 모델) | 같은 모델 계열의 공유 편향이 걱정된다 | 운영 복잡도 |
| multi-reviewer(차원별 여러 평가자) | 보안·정확성처럼 차원이 갈리고 각각 비싸다 | 비용 곱셈, 중복 제거 필요 |
| human review | 되돌릴 수 없거나 기준이 사람 판단이다 | 느리고 비싸다 |

**고르는 순서.**
1. 기계로 판정할 수 있는가? 그렇다면 deterministic verification을 먼저 둔다. 상세한 외부 체크리스트가 범용 자기점검보다 나았다는 소규모 결과가 있다(10/10 대 5/10, n=10) [Preprint · 2607.17937 · R4:C-28, 근거 약함].
2. 되돌릴 수 있는가? 되돌릴 수 없는 행동은 사람 확인 단계를 유지한다 [Official Doc · Fable 5.2 가이드 · R2:B4]. 판정 질문 "Claude가 한 번 틀리면 되돌릴 수 있나"도 같은 축이다 [R2:B6].
3. 현재 모델이 이 작업을 혼자 안정적으로 하는가? 그렇다면 독립 평가자는 비용만 더한다. 아니라면 끝에 1회 독립 평가를 둔다.
4. 같은 계열 편향이 결과를 좌우할 만큼 위험이 큰가? 그렇다면 cross-model이나 multi-reviewer를 검토한다.

**모델 조건.** Haiku 5.5는 `low`·`medium` effort에서 검사를 돌리지 않고 완료를 보고하는 경향이 있어 검증 문단을 넣으라고 공식이 권한다 [Official Doc · R2:A6, V-R2 #3]. Fable 5.2는 xhigh/max에서 자기 작업 리뷰에 서브에이전트를 쓴다 [R2:E5]. 작은 모델일수록 검증 지시의 가치가 크다.

## 3. 왜 분리하나, 그리고 그 근거는 얼마나 강한가

- **컨텍스트 비공유가 실질이다.** Cognition의 리뷰 에이전트는 리뷰어와 코더가 사전 공유 컨텍스트가 없을 때 최상의 결과를 냈다("no shared context beforehand") [Industry Case · [[multi-agent-what-works]], 벤더 자기보고]. 공유 컨텍스트에서 역할만 바꾼 검증은 이 이득을 잃는다([[fake-multi-agent-verification]]).
- **"내 것" 라벨 효과.** 블라인드 평가에서는 자기선호가 사라졌고, self/other 라벨만으로 점수가 양방향으로 움직였다 [Preprint(EMNLP Findings 2026 표기) · 2608.18091 · R4:C-19, abstract]. 평가자에게 작성자 정보를 주지 않는 쪽이 싸고 확실하다.
- **자기선호 자체는 약할 수 있다.** 검증 가능한 수정 과제에서 자기선호는 약하거나 없었고(13pp 미만 효과는 배제 못 함) [Preprint · 2606.20093 · R4:C-20], 코드 "자기 것 고르기"는 길이와 r=0.93으로 상관했고 정규화하면 사라졌다 [Preprint · 2609.30048 · R4:C-21]. "같은 모델 리뷰어는 무조건 안 된다"는 과장이다. 문제는 모델 동일성보다 **공유 맥락과 라벨**이다.
- **자기예측은 회귀에 약하다.** 진화 에이전트의 자기예측은 수정 정밀도 33.7%에 비해 회귀 정밀도 11.8%였다 [Preprint · AHE 2604.25850(v1 2026-04-28부터) · R4:C-12, V-R4 #9]. 회귀 확인은 외부 검사로 한다.

## 4. 평가자도 틀린다

- **과잉 비판과 끝없는 루프.** 한 PR이 50회 넘게 리뷰 라운드를 돌았다. 대책은 스타일·이름 지적을 Nit으로 묶어 최대 5개만 보고하고, 재리뷰는 변경분만 보는 것이다 [Official Eng/Blog · R2:F4, 일화 1건]. 반복 검토는 수렴을 보장하지 않으니 라운드 상한을 둔다.
- **환각과 기준 오해.** 운영 에이전트에서 내장 judge가 사람이 찾은 체계적 패턴 9개 중 2개만 잡았고, 거친 루브릭 때문에 결함 113건을 엉뚱한 축으로 분류했다 [Preprint · 2606.10315 · R6:R6-15]. 루브릭 축은 실패 분류 축과 맞춘다.
- **판정자 편향.** 순서만 바꿔도 판정이 뒤집혔다 [Preprint · 2305.17926 · R6:R6-13]. 쌍대 비교는 순서를 바꿔 두 번 판정한다. 모든 벤치에서 뛰어난 단일 judge는 없었다 [Preprint · R6:R6-14].
- **사용자 경험과의 불일치.** 평가자가 통과시켜도 사용자가 동의하지 않을 수 있다. judge를 채택 결정에 쓰기 전에 소수 표본을 사람이 라벨링해 일치율을 본다(방법은 [[harness-evaluation]]).
- **비용.** read-only 감사자가 장기 작업 토큰의 19~38%를 썼다 [Preprint · 2608.01964 · R4:C-17]. 서브에이전트 평가는 토큰을 몇 배로 늘린다([[harness-cost-measurement]] §5).

## 5. 구현 메모

- Claude Code 블로그는 작성 에이전트가 자기 작업을 리뷰·승인하지 않도록 별도 세션 PR 리뷰를 권한다 [Official Eng/Blog · R2:F3].
- 평가 전용 서브에이전트는 쓰기 권한을 빼고, 생성자의 대화 맥락을 넘기지 않는다. 넘기는 것은 산출물과 기준뿐이다.
- 사용자 셋업의 "리뷰 받으면 즉답 동의 금지, 검증 후 동의"는 같은 컨텍스트 안의 self-review 규율이다. 독립 평가를 대체하지 않는다.

## 적용하지 말아야 할 조건

- 모든 작업에 평가자를 붙이지 않는다. 위험이 낮고 되돌리기 쉽거나, 기계 검증으로 충분하거나, 현재 모델이 이미 안정적으로 하는 작업에는 비용만 더한다.
- 평가 기준을 글로 못 쓰는 작업에 LLM 평가자를 두지 않는다. 기준 오해가 결과를 지배한다.
- 같은 컨텍스트에서 "이제 리뷰어로서" 역할만 바꾼 검증을 독립 평가로 보고하지 않는다.

## 관련 자료
- [[multi-agent-what-works]] — 컨텍스트 비공유 조건(Cognition)
- [[two-instance-skill-authoring]] — 스킬 저작에서의 fresh 인스턴스 평가
- [[fake-multi-agent-verification]] — 분리가 실제로 일어났는지
- [[evaluation-integrity-family]] — 평가 무결성 실패 계열
- [[completion-verification-family]] — 완료 주장 검증 실패 계열
- [[harness-evaluation]] — 평가 방법 hub
- [[agent-orchestration]] — 멀티에이전트 결정 hub

## 출처
- https://www.anthropic.com/engineering/harness-design-long-running-apps (2026-03-24, 요약기 경유 2026-12-27)
- https://www.anthropic.com/research/building-effective-agents
- https://cognition.com/blog/multi-agents-working (2026-04-22)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, full)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5 (2026-12-27, V-R2 원문 대조)
- arXiv 2608.18091, 2606.20093, 2609.30048 (abstract), 2604.25850, 2608.01964, 2607.17937(abstract), 2606.10315(abstract), 2305.17926(abstract) — 모두 preprint
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1a C1, R2 A6·B4·B6·E5·F3·F4, R4 C-12·17·19·20·21·28, R5 R5-19, R6 R6-13·14·15
