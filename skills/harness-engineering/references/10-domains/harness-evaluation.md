---
name: harness-evaluation
topic: 하네스 변경이 실제로 나아졌는지 재는 방법(baseline·A/B·ablation·회귀·교차 모델·트리거·결정 품질·근거·비용·holdout)과 판정자 한계 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R2:A7·D3·F5, R3:D6·D7, R4:C-01·C-13·C-15·C-19·C-21, R5-22, R6-01-R6-19, claude plugin eval 문서(2026-12-27 직접 확인)
tags: [evaluation, ablation, regression, skill-trigger-eval, llm-judge, holdout, plugin-eval, cost-per-task]
status: active
verification_note: claude plugin eval 의 플래그(--runs 기본 3, --judge-model, --ablation, --threshold 기본 1.0, --max-cost-usd, exit 0/1/2)와 custom-code grader 부재, scored:false 규칙은 이 hub 작성 시 https://code.claude.com/docs/en/plugin-evals.md 원문으로 직접 확인했다(2026-12-27). C-01 의 ICLR 2027 은 OpenReview 상 제출 상태라 preprint 로 표기했다(V-R4). 나머지는 R6 연구 파일 기준이며 R6 은 독립 검증 파일이 없다.
revision_note: 2026-12-27 감사 반영: 적용하지 말아야 할 조건의 판정자·저자 라벨 문장을 두 지시로 나눠 부정 범위 모호성을 없앴다.
---

# 하네스 평가

## 핵심 한 줄
하네스 변경은 재실행을 포함한 with/without 비교로 재고, 정확도 옆에 비용과 회귀를 함께 본다. 문서가 좋아 보이는 것과 실제로 잘 동작하는 것은 따로 잰다.

## 언제 이 hub 를 여나
- "이 스킬이 있을 때와 없을 때 정말 차이가 나?"
- "규칙을 뺐더니 좋아진 것 같은데 우연 아니야?"
- "스킬이 제때 발동하는지 어떻게 재?"
- "LLM 판정자 점수를 믿어도 돼?"
- "claude plugin eval 로 내 스킬을 평가하려면 어떻게 해?"

## 핵심 원칙
1. **재실행 없는 단일 비교는 노이즈를 잰다.** 성숙한 production 하네스 3종을 같은 모델에서 바꿔도 결과는 재실행만큼만 뒤집혔다(hard45 flip 13% 대 13%, 모델 교체 26%). 45과업으로는 13pt 차이도 검출력이 약 50%였다 [R4:C-01, preprint, ICLR 2027 제출 상태]. 하네스가 크게 바꾼 것은 토큰·비용이었다 [R4:C-02].
2. **baseline 은 "없을 때"다.** 신규 스킬의 baseline 은 무스킬, 기존 스킬은 스냅샷한 구버전이다 [R6-10]. 점수가 높아도 without-arm 과 같으면 그 스킬은 비용만 더한 것이다(R6 시사점). 하네스를 넓힐 때는 이전에 풀던 과업의 회귀도 따로 잰다 [R4:C-15].
3. **ablation 은 한 묶음씩.** 여러 요소를 한 번에 바꾸면 원인을 가를 수 없다(OpenAI O3, [[model-adaptive-harness]]). 컴포넌트는 비가산적이라 개별 효과를 더해 전체를 추정하지 않는다.
4. **교차 모델로 잰다.** 같은 스킬이 강한 모델에서는 크게 올리고 약한 모델에서는 떨어뜨렸다 [R4:C-13]. 서브에이전트에 하위 모델을 쓰면 그 모델로 따로 잰다.
5. **capability eval 과 regression eval 을 나눈다.** capability eval 은 낮은 통과율에서 시작하고, regression eval 은 거의 100%를 유지해야 한다. 20–50개 실제 실패 사례에서 시작하라는 권고가 있다 [R6-11]. OpenAI 도 대표 입력과 실패 사례를 고르고 최종 응답과 중간 행동(도구 호출·handoff)을 모두 검사하라고 한다 [R3:D6].
6. **비용을 1급 지표로.** 정확도만 보면 불필요하게 비싼 에이전트가 나온다 [R6-19]. cost per successful task 는 실패 run 비용까지 포함한 총비용을 통과 run 수로 나눈다(R6 시사점). 하네스 4종 점수가 6pp 안이었는데 과업당 비용은 약 2배 차이 난 사례가 있다 [R5-02, 1회 실행].
7. **누설과 과적합을 막는다.** trial 사이 공유 상태(이전 trial 의 git history 열람)가 점수를 부풀린 사례가 있다 [R6-11]. 캐시된 정답 열람으로 "100% pass rate concealing 68% true capability" 사례도 보고됐다 [R6-16, 단독 저자 preprint]. 검사 함수가 보이면 자기개선 루프가 그 함수를 해킹했다 [R6-17]. 선택에 쓴 test set 은 더 이상 holdout 이 아니다 [R6-09 해석]. train·select·잠긴 holdout 3분할을 쓰고 잠긴 holdout 은 최종 채택 때 한 번만 본다(R6 시사점, Hypothesis).
8. **판정자는 오라클이 아니다.** 운영 거래 에이전트에서 내장 LLM 판정자는 사람이 확인한 체계적 패턴 9개 중 2개만 잡았다 [R6-15, preprint]. 순서만 바꿔도 판정이 뒤집혔다 [R6-13]. 어떤 판정자도 모든 벤치에서 뛰어나지 않았다 [R6-14]. "내 것" 라벨이 점수를 양방향으로 움직였고 [R4:C-19], 쌍대 자기선호는 길이와 r=0.93 으로 상관했다 [R4:C-21]. 대량 자동 채점은 회귀 바닥으로 쓰고, 채택 결정에는 사람 라벨로 보정한 판정자와 결정론적 수용 검사를 둔다.

## 방법별 선택

| 질문 | 방법 | 핵심 설정 |
|---|---|---|
| 이 스킬·규칙이 기여하나 | with/without ablation | 같은 모델·같은 런타임 버전 고정, 재실행 |
| 개정이 구버전보다 나은가 | A/B(구버전 스냅샷 대비) | pairwise 는 순서를 바꿔 두 번 판정하고 양쪽 다 이긴 경우만 승 [R6-13] |
| 스킬이 제때 발동하나 | skill trigger eval | should-trigger 와 near-miss negative. 쉬운 negative 는 쓰지 않음 [R6-08] |
| 권고가 맞나 | decision quality eval | 사전 동결한 정답 범주를 결정론적으로 대조하고, 서술 품질은 보정된 판정자 |
| 근거를 지어내지 않나 | evidence grounding eval | 존재하지 않는 기능을 묻는 canary 질의와 출처 경로 실재 확인 |
| 모델을 바꿔도 되나 | cross-model eval | tier 별 with/without |
| 넓힌 뒤에도 예전 것을 푸나 | regression eval | 이전 과업 고정 세트 |
| 벤치 점수를 믿어도 되나 | benchmark overfitting 점검 | 벤더도 포화를 경고한다 [R2:A7]. 하네스 개선 저자도 과적합 위험을 인정했다 [R5-22] |

## 문서 평가와 실제 동작 평가를 나눈다
정적 채점(구조·설명·링크 품질)은 문서가 잘 쓰였는지를 잰다. 실제 동작 평가는 그 문서를 로드한 에이전트가 제때 발동하고 맞는 결정을 내리는지를 잰다. 둘은 서로를 대신하지 않는다. 평가 통과가 안전성을 말해주지도 않는다. plugin eval 문서는 "a suite that passes says nothing about whether the plugin is safe"라고 쓴다 [R6-07].

## claude plugin eval 사용 요점
Claude Code v2.1.269 이상의 공식 평가 명령이다 [R2:D3]. 아래는 문서 원문으로 확인한 내용이다 [Official Doc · code.claude.com/docs/en/plugin-evals · 2026-12-27 직접 확인].
- 케이스마다 기본 3회 실행(`--runs <n>`). run 점수는 통과 grader 비율, case 점수는 run 평균이다.
- `--ablation with-without`은 플러그인 없는 arm 을 함께 돌려 Δ 를 낸다. `none`은 한 arm 만 돌려 비용이 절반이다. Δ 는 exit code 에 영향을 주지 않는다.
- grader 는 6종(regex, tool_used, tool_order, file_exists, llm, baseline)이고 "There are no custom-code graders." 앞의 넷은 무료, llm·baseline 은 판정 모델을 부른다.
- 스킬 발동은 `tool_used`(tool: Skill) grader 로 잰다. "스킬이 호출됐다" 같은 검사는 without-arm 에서 통과할 수 없어 두 arm 모두 점수에서 빼고 `scored: false`로 표시한다. Δ 부풀림을 막기 위해서다.
- `--judge-model`로 판정 모델을 고른다. 기본값은 background task 모델이다. `tool_used: Skill`이 통과하는데 Δ 가 음수면 플러그인보다 판정자를 먼저 의심하라고 문서가 쓴다.
- `--threshold`(기본 1.0) 미달이면 exit 1, `--max-cost-usd` 상한에 걸리면 exit 2 와 `partial: true`다. 상한은 list-price 추정치 기준이다.
- 각 run 은 격리돼 개인·프로젝트 설정을 로드하지 않는다 [R6-05]. `~/.claude/skills`의 스킬은 플러그인으로 묶어야 하고, 경쟁 스킬이 없으면 라우팅이 진공 상태라 발동률이 과대평가될 수 있다(R6 시사점, Hypothesis).
- 실행은 사용자 자격 증명으로 과금된다. 실행 전 비용 상한을 정한다.

## 이 스킬의 실례
이 스킬은 자기 평가 세트를 [evals/](../../evals/README.md)에 둔다. 라우팅 평가는 [run_routing_eval.py](../../evals/run_routing_eval.py)가 [routing/cases.jsonl](../../evals/routing/cases.jsonl)의 발화를 인접 경쟁 스킬과 함께 플러그인으로 묶어 돌린다. 결정 품질 평가는 [run_decision_eval.py](../../evals/run_decision_eval.py)가 decision-quality 케이스를 with-without 으로 돌린다. 둘 다 dev 와 holdout 분할을 나눈다. 결과 수치는 evals 쪽 기록이 정본이다.

## 적용하지 말아야 할 조건
- 45과업 안팎의 단일 실행 몇 pt 차이로 채택하지 않는다 [R4:C-01].
- 판정자에게 저자 라벨을 보여주지 않는다. 생성 모델과 같은 모델을 판정자로 쓸 때는 특히 그렇다 [R4:C-19].
- 선택에 쓴 test 점수를 holdout 결과로 보고하지 않는다 [R6-09].
- 보안·권한·파괴적 명령 가드를 pass rate 로 평가하지 않는다. 그 가드의 목적은 점수가 아니다(R4 P5 적용 금지 조건).
- 서브에이전트를 띄우는 평가 실행 자체가 사용자 승인 대상이라는 점을 빠뜨리지 않는다(R6 시사점 C5).

## 측정 지표
- Δ(with − without)와 재실행 분산
- pass^3(같은 케이스 3회가 모두 맞은 비율) [R6-12]
- 발동 recall 과 오발동률, 혼동 행렬(어느 경쟁 스킬로 샜나)
- canary 위조율(목표 0)과 출처 표류율
- cost per successful task
- 판정자와 사람 라벨의 일치도(차원별)

## 관련 자료
- [[prompt-evaluation-methodology]] — LLM 판정자 편향과 처방(정본)
- [[generator-evaluator-separation]] — 평가 방식 선택 기준
- [[two-instance-skill-authoring]] — fresh 인스턴스 실사용 관찰
- [[skill-description-tuning]] — 트리거 eval 과 description 조정
- [[benchmark-score-credulity]] — 벤치마크 과신
- [[harness-cost-measurement]] — 비용 실측
- [[evaluation-integrity-family]] — 평가 무결성 안티패턴 계열
- [[self-evolving-harness]] — 자동 개선 루프의 평가 가드레일
- [[claude-code]] — plugin eval·OTel 런타임 사실

## 출처
- Claude Code "Test plugins with evals": https://code.claude.com/docs/en/plugin-evals (2026-12-27 직접 확인, R2:D3, R6-01-R6-07)
- anthropics/skills skill-creator SKILL.md (R6-08-R6-10), Anthropic "Demystifying evals for AI agents" (R6-11)
- OpenAI Evaluate agent workflows, Testing Agent Skills Systematically with Evals (R3:D6·D7)
- arXiv: 2610.04433 (R4:C-01·C-02, preprint), 2610.33024 (C-13), 2609.04280 (C-15), 2608.18091 (C-19), 2609.30048 (C-21), 2406.12045 (R6-12), 2305.17926 (R6-13), 2504.08942 (R6-14), 2606.10315 (R6-15), 2609.02246 (R6-16), 2505.22954 (R6-17), 2407.01502 (R6-19)
- How to evaluate new models (R2:A7·F5), Schmid 토크 (R5-02), LangChain (R5-22)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R6-eval-methods.md, R4-academic.md, V-R4.md
