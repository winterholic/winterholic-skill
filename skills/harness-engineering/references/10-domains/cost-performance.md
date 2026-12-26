---
name: cost-performance
topic: 해결 과업당 비용·캐시·토큰 효율·effort·라우팅·병렬 효율·지연·재시도와 검증 오버헤드를 성공률과 함께 평가하는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R4:C-01·C-02·C-03·C-17, R5-02·R5-03·R5-06·R5-22·R5-23, R6-06·R6-19, R2:A6·D15·E6, Fable 5.2 가이드 (evidence/harness-engineering-20261227/research/, 99-sources)
tags: [cost, latency, cache, token-efficiency, effort, routing, parallel, cost-per-successful-task]
status: active
verification_note: 사실은 R2·R4·R5·R6 연구 파일과 V-R2·V-R4·V-R5 독립 검증에서 가져왔다. V-R4 정정(2610.04433 은 OpenReview 상 ICLR 2027 제출 상태, 상한 2–5pt 는 12쌍 중 8쌍)과 V-R5 정정(Factory 98% 는 요청 단위 평균, effort sandwich 우위는 약함)을 반영했다. Fable 5.2 가이드 문구는 99-sources 스냅샷으로 재확인했다.
revision_note: 2026-12-27 감사 반영: 원칙 8의 리마인더(시간 -15%, 비용 소폭 증가)와 1시간 캐시(비용 -20~25%)를 분리했다. 원칙 2의 14pt에 hard45 2회·pool447 2pt 미만 조건을 붙였다.
---

# 비용과 성능

## 핵심 한 줄
비용 절감은 성공률과 한 표에서 본다. 기준 지표는 실패 run 비용까지 포함한 해결 과업당 비용이고, 성숙한 하네스끼리의 차이는 정확도보다 토큰에서 크게 난다.

## 언제 이 hub 를 여나
- "하네스를 가볍게 하면 비용이 얼마나 줄고 품질은 괜찮을까"
- "effort 를 어디에 둬야 하나, 모델을 낮춰도 되나"
- "캐시 적중률이 왜 떨어졌나"
- "서브에이전트로 병렬화하면 빨라지나"
- "검증 단계를 붙이면 비용이 얼마나 늘어나나"

## 핵심 원칙
1. **기준 지표는 해결 과업당 비용이다.** 총비용(실패 run 포함)을 통과 run 수로 나눈다 [R6 시사점 A3]. 정확도만 보고 최적화하면 불필요하게 비싼 에이전트가 나온다는 학술 근거가 있다 [R6-19, preprint 2024]. pass rate, pass^k, 해결 과업당 비용을 함께 보고한다. 하나만 보면 다른 쪽의 손실이 숨는다.
2. **성숙한 하네스 사이의 차이는 주로 토큰이다.** 같은 모델에서 production 하네스 3종을 바꿔도 결과는 재실행만큼만 뒤집혔다(hard45 flip 13% 대 13%, 모델 교체는 26%) [R4:C-01]. 반면 비용 차는 모델에 따라 10% 미만부터 3–4배까지 벌어졌고, 원인은 매 step 보내는 preamble(Claude Code 16.6k, OpenCode 7.0k, mini-SWE-agent 0.8k 토큰), 히스토리 보존 방식, step 수였다 [R4:C-02]. 이 논문(arXiv 2610.04433)은 preprint 이고 OpenReview 상 ICLR 2027 제출 상태다. 채택으로 인용하지 않는다 [V-R4]. "상한 2–5pt"는 12쌍 중 8쌍에만 해당한다. hard45 2회 실행에서는 쌍별로 14pt 차이(출력 상한 절단을 이어 쓰지 않는 경우)도 있었지만 pool447 에서는 2pt 미만이었다 [R4:C-03, V-R4].
3. **도구를 줄이는 이득은 모델 역량에 달렸다.** 같은 Bash-only 조건에서 강한 모델은 토큰이 65.3k 에서 28.9k 로 줄었고 약한 모델은 거의 그대로였다 [R5-03, 데모 수준]. 4개 하네스를 한 모델로 돌린 사례에서 점수 차는 6pp 이내, 가장 무거운 하네스가 토큰을 39% 더 쓰고 과업당 비용은 약 2배였다. 과업당 1회 실행이라 작은 정확도 차는 노이즈일 수 있다 [R5-02]. "모두 줄인다"도 법칙이 아니다. Factory 는 도구 정의를 46% 줄였지만 시스템 프롬프트는 33% 늘렸다 [R5-06].
4. **캐시는 구조로 지킨다.** 이력을 append-only 로 두면 캐시 적중이 높게 유지되고, 이전 턴이나 시스템 프롬프트를 바꾸면 캐시와 보존된 thinking 이 깨진다 [Fable 5.2 가이드, [[fable-5-2-harness-review-anthropic-2026-12-27]]]. API 캐시 단가는 5분 쓰기 1.25배, 1시간 쓰기 2배, 읽기 10%(Fable 5.x 2.5%, Opus·Sonnet 5.5·5.6 5%)다 [R2:D15]. Factory 는 입력의 98%를 캐시에서 읽는다고 보고했는데 요청 단위 평균이고 토큰 가중치로는 91.5%다 [R5-06, V-R5]. 런타임 TTL 설정은 [[claude-code]].
5. **사고량은 effort 로 조절하고 모델마다 다시 잰다.** Fable 5.2 는 medium 에서 high 로 갈 때 대부분의 평가 점수가 올랐고, high 위의 이득은 고르지 않다고 쓴다. 이전 모델에서 맞춘 effort 를 그대로 옮기지 말고 다시 sweep 하라고 한다 [Fable 5.2 가이드]. 모델에 보이는 큰 토큰 예산 문구를 없애자 같은 성능에 비용이 낮아졌다(Anthropic 내부 테스트) [같은 가이드]. 단계별 effort 분할(sandwich)이 단일 설정보다 낫다는 업계 사례는 원문이 "분할 간 큰 차이 없음"이라 적어 근거가 약하다 [R5-22, V-R5].
6. **라우팅으로 아낀 비용이 검증 손실로 돌아올 수 있다.** Haiku 5.5 는 low·medium effort 에서 검사를 돌리지 않고 완료를 보고하는 경향이 있다 [R2:A6]. 싼 모델로 라우팅할 때는 완료 게이트를 결정론적으로 둔다. 모델 특성은 [[claude-haiku-5-5]].
7. **병렬은 공짜가 아니다.** 260개 구성 연구에서 SWE-bench Verified 는 모든 멀티에이전트 구성에서 −15%부터 −2%까지 떨어졌다. 병렬화 가능한 과업에서만 큰 이득이 있었다 [R5-23, preprint, V-R5 원문 확인]. 기존 실측도 fan-out 이 벽시계 시간으로 더 빠르지 않았다 [[harness-cost-measurement]]. 구조 선택은 [[agent-orchestration]].
8. **재시도·검증·도구 호출 오버헤드를 따로 센다.** read-only auditor 를 둔 장기 하네스에서 auditor 가 토큰의 19–38%를 썼다 [R4:C-17]. Opus 5.6 벤더 내부 수치로, 긴 명령 작업에서 1시간 캐시는 비용을 약 20–25% 줄였다. 리마인더는 평균 시간을 약 15% 줄였지만 비용은 조금 늘렸다. 두 측정은 별개다 [R2:E6]. `claude plugin eval` 은 대략 케이스 × 실행 횟수 × 2 arm 만큼 agent run 을 쓰고 llm grader 마다 judge 를 3회 부른다 [R6-06]. 평가 자체의 비용도 예산에 넣는다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 하네스 경량화 후보 평가 | 같은 과업 세트를 재실행 포함으로 돌려 pass rate 와 해결 과업당 비용을 같이 본다 | [[harness-lightening-and-removal]] |
| 캐시 적중률 하락 | 시스템 프롬프트·도구 목록·이전 턴을 요청 사이에 바꾸는 코드부터 찾는다 | [[context-engineering]] |
| 모델 교체·하향 | effort sweep 재실행, 완료 게이트 확인, 같은 eval 비교 | [[model-adaptive-harness]] |
| 서브에이전트 병렬화 검토 | 과업이 병렬 분해 가능한지 먼저 본다. 순차 계획형이면 단일 에이전트 | [[agent-orchestration]] |
| 검증 단계 추가 | 검증 비용을 따로 측정하고, 결정론적 검사를 LLM 검증보다 앞에 둔다 | [[harness-evaluation]] |
| 도구 수가 많음 | 정확도보다 토큰과 회귀(이전 과업 손실)를 기준으로 줄일지 정한다 [R4:C-15] | [[tool-engineering]] |

## 적용하지 말아야 할 조건
- 비용만 줄이고 성공률을 같이 재지 않는 변경은 채택하지 않는다. 실패 run 이 늘면 해결 과업당 비용은 오히려 오른다.
- 벤치마크 비용 비율(예: 3–4배)을 자기 작업의 예상 절감액으로 옮기지 않는다. 모델과 캐시 단가에 따라 달라진다.
- 단일 실행의 몇 pt 차이로 하네스를 고르지 않는다. 45과업으로는 13pt 차이도 검출력이 약 50%다 [R4:C-01].
- 보안·권한·파괴적 명령 가드를 비용이나 pass rate 로 평가해 제거하지 않는다 [R4:P5].
- 비용을 줄이려고 캐시를 깨는 방식(매 턴 시스템 프롬프트 재작성)으로 컨텍스트를 줄이지 않는다.

## 측정 지표
- 해결 과업당 비용(실패 run 포함)과 해결 과업당 토큰
- pass rate 와 pass^k(같은 과업 반복 일관성)
- 캐시 적중률(요청 단위와 토큰 가중치를 구분)
- 과업당 벽시계 시간, step 수, 도구 호출 수
- 검증·재시도·평가에 쓴 토큰의 비중
- effort 레벨별 점수와 비용 곡선

## 관련 자료
- [[harness-cost-measurement]] — 컨텍스트 폭증의 주범과 서브에이전트 세금 실측
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의 비용과 지연 로딩
- [[harness-lightening-and-removal]] — 무엇을 빼고 어떻게 재는가
- [[harness-academic-literature-2026]] — 2610.04433 등 근거 논문 요약
- [[claude-fable-5-2]], [[claude-opus-sonnet-5-6]], [[claude-haiku-5-5]] — 모델별 effort 특성
- [[agent-orchestration]] — 병렬 구조의 득실
- [[harness-evaluation]] — 비용과 품질을 함께 재는 평가 설계
- [[benchmark-score-credulity]] — 벤치 수치를 실사용으로 옮기는 오류

## 출처
- What Does a Harness Buy? Tokens, Mostly, arXiv 2610.04433 (preprint, OpenReview ICLR 2027 Conference Submission, R4:C-01·C-02·C-03)
- LongHorizon-Harness, arXiv 2608.01964 (preprint, R4:C-17)
- Prompting Claude Fable 5.2: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (스냅샷 [[fable-5-2-harness-review-anthropic-2026-12-27]])
- Claude Code·API prompt caching, Models overview (R2:D15), Prompting Opus 5.6 (R2:E6), Prompting Haiku 5.5 (R2:A6)
- Philipp Schmid, I deleted 90% of my harness (2026-12-07): https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got (R5-02·R5-03)
- Factory Droid 1.0: https://factory.com/news/frontier-harness (R5-06) · LangChain Improving Deep Agents: https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering (R5-22)
- Towards a Science of Scaling Agent Systems, arXiv 2512.08296 (preprint, R5-23) · AI Agents That Matter, arXiv 2407.01502 (preprint, R6-19)
- Test plugins with evals: https://code.claude.com/docs/en/plugin-evals (R6-06)
