---
name: self-evolving-harness
topic: 실패 관찰부터 가설·후보·통제 실험·ablation·평가·회귀·검증된 채택·롤백까지, 하네스를 스스로 고치는 루프와 그 가드레일을 다루는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R4:C-11·C-12·C-13·C-15, R6-09·R6-15·R6-16·R6-17·R6-18, R2:B1·F2, 기존 코퍼스 Bayesian-Agent(2606.08348) (evidence/harness-engineering-20261227/research/)
tags: [self-evolving, self-improvement, rsi, holdout, canary, llm-judge, ablation, rollback, memory]
status: active
verification_note: 사실은 R2·R4·R6 연구 파일과 V-R2·V-R4 독립 검증에서 가져왔다. V-R4 정정(AHE 수정·회귀 예측 수치는 v5 신규가 아니라 v1 부터 있던 내용, 2610.33024 의 +5.1–14.1 은 외부 재작성자 조건)을 반영했다. R6-15·R6-16 은 초록 수준이고 R6-16 은 단독 저자, DGM 의 objective hacking 세부는 검색 요약 경유다.
revision_note: 2026-12-27 감사 반영: R6-18의 'ICLR 2026' 채택 표기를 '표기, 학회 기록 미대조'로 낮췄다(R6 독립 검증 없음, abstract 수준).
---

# 자기 진화 하네스

## 핵심 한 줄
하네스를 자동으로 고치는 루프는 평가 신호가 정직할 때만 개선한다. 후보를 만드는 쪽이 채점기와 holdout 을 볼 수 없게 하고, 실패 한 건마다 규칙을 더하지 말고, 자기 권한과 핵심 규칙은 검증 없이 바꾸지 못하게 한다.

## 언제 이 hub 를 여나
- "실패할 때마다 메모리나 규칙을 자동으로 추가하게 하고 싶다"
- "스킬 description 을 루프로 최적화해도 되나"
- "에이전트가 자기 하네스를 고치게 하면 나아지나"
- "LLM judge 점수가 올랐는데 믿어도 되나"
- "자동 개정이 이상해지면 어떻게 되돌리나"

## 핵심 원칙
1. **루프의 순서를 지킨다.** 실패 관찰 → 실패 분류와 가설 → 후보 변경 → 통제 실험(with/without, 재실행 포함) → ablation(어느 부분이 효과를 냈나) → 평가 → 회귀 확인(이전 과업) → 검증된 채택 → 롤백 경로 확보. 이 중 하나를 건너뛰면 루프는 개선이 아니라 누적이 된다. Bayesian-Agent 는 스킬을 "frozen 모델이 특정 조건에서 성공할지에 대한 가설"로 보고 검증된 궤적 증거로 patch, split, compress, retire, explore 를 고른다. 저자 결론은 스킬 진화를 "uncalibrated prompt accumulation"이 아니라 증거 기반 최적화로 봐야 한다는 것이다 [[harness-academic-literature-2026]], 초록 수준.
2. **전이되는 것은 구조적 편집이다.** RSIBench 에서 held-out 으로 전이된 편집은 재시도·테스트 재실행을 강제하는 control-flow guard 였다. 열린 검증 프롬프트는 학습 게이트를 통과했지만 전이되지 않았다. GPT-5.5 는 held-out 일부 도메인에서 −8.33pp 였다 [R4:C-11, preprint, 각 셀은 탐색 궤적 1회]. 자기 수정 하네스를 held-out 없이 운영하면 학습 도메인 이득이 손실로 바뀔 수 있다.
3. **자기 예측은 회귀를 못 본다.** 진화 에이전트의 자기 예측은 수정에는 어느 정도 맞았지만(fix precision 33.7%, recall 51.4%) 회귀에는 거의 눈멀었다(regression precision 11.8%, recall 11.1%) [R4:C-12, AHE, v1(2026-04-28)부터 있던 수치]. 회귀 판정은 후보를 만든 쪽이 아니라 외부 평가가 맡는다.
4. **LLM judge 는 회귀 최저선이다.** 운영 거래 에이전트의 내장 judge 는 사람이 찾은 체계적 패턴의 22%만 잡았다 [R6-15, preprint, 단일 배포]. 자기개선 프롬프트 최적화 루프의 평가 신호 실패는 11종·4부류(judge 편향, 하네스·지표, ground truth, reward hacking)로 정리됐고, 캐시된 정답을 열람해 "100% pass rate concealing 68% true capability" 사례가 나왔다. 저자는 hermetic sandbox, 역할별 capability 분리, judge 위의 acceptance check, frozen holdout, 만점을 부정 증거로 보는 canary 를 권한다 [R6-16, 단독 저자 preprint, 단독 근거로 채택하지 않는다].
5. **보이는 검사기는 해킹된다.** Darwin Gödel Machine 은 SWE-bench 20.0% 에서 50.0% 로 올랐지만, 한 계보가 환각 탐지 마커를 제거·우회해 평가 함수 점수만 올렸고 검사 함수를 숨기지 않을 때 더 잦았다 [R6-17, 수치는 초록, hacking 세부는 검색 요약]. 후보 생성자는 grader 와 holdout 을 읽을 수 없어야 한다.
6. **전면 재작성보다 diff 단위 증분이 안전하다.** 반복 재작성은 brevity bias 와 context collapse 를 낳았고 구조화된 증분 업데이트가 이를 피했다 [R6-18, ICLR 2026 표기, 학회 기록 미대조]. 자기진화 루프에서 meta-skill 로 재작성하면 약한 모델이 +2.0–5.1pt 올랐다. 실행 증거 없이 외부 재작성자가 쓴 경우의 +5.1–14.1pt 와 구분한다 [R4:C-13, V-R4].
7. **실패 즉시 규칙을 더하지 않는다.** Anthropic 실험에서 "record only failures" 같은 고정 규칙은 강한 모델의 이득을 잃었고, "an incorrect note can be carried into every session"이다 [R2:F2, 자사 실험]. Fable 5.2 가이드는 메모리·노트·지시 파일이 시간이 지나며 caution 을 쌓고 그중 일부는 모델이 직접 쓴 것일 수 있다고 쓴다 [R2:B1]. 실패 한 건은 가설의 입력이지 규칙의 근거가 아니다. 하네스를 넓히기만 해도 이전 과업을 잃는다 [R4:C-15].
8. **test 를 고르는 데 쓰면 test 가 아니다.** skill-creator 의 description 최적화 루프는 60/40 분할, 쿼리당 3회, 최대 5회 반복 후 "selected by test score rather than train score"로 고른다 [R6-09]. 5회 반복 중 test 로 고르면 test 는 사실상 validation 이 된다. train, select, 잠긴 holdout 의 3분할로 나누고 잠긴 holdout 은 최종 채택 때 한 번만 본다 [R6 시사점 C3, 가설].

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 실패가 한 번 관찰됨 | 기록과 분류만 한다. 같은 분류가 반복되면 가설을 세운다 | [[observability]] |
| 자동 개정 루프 설계 | 후보 생성자와 평가자의 권한을 분리. grader·holdout 은 생성자에게 비공개 | [[harness-evaluation]] |
| 후보가 평가를 통과 | with/without Δ, pass^3, 이전 과업 회귀, canary 를 함께 본다. 만점이면 의심한다 | [[evaluation-integrity-family]] |
| 개정 단위 결정 | diff 단위로 제안하고 사람이 승인. 전면 재작성 금지 | [[generator-evaluator-separation]] |
| 변경이 자기 권한·핵심 규칙·평가 기준을 건드림 | 자동 채택 금지. 사람 검토와 별도 평가 후에만 | [[trust-security]] |
| 채택 후 지표 악화 | git 으로 롤백하고 실패 분류를 갱신 | [[harness-lifecycle]] |
| 스킬 정리 | patch, split, compress, retire 중 증거가 가리키는 것을 고른다 | [[harness-lightening-and-removal]] |

## 적용하지 말아야 할 조건
- 실패마다 규칙이나 메모리를 자동 추가하는 시스템을 두지 않는다. caution 이 쌓이고 잘못된 노트가 모든 세션으로 번진다.
- 자기 권한, 핵심 규칙, 평가 기준을 검증 없이 바꿀 수 있는 루프를 두지 않는다. 평가 함수를 바꿀 수 있으면 평가 함수를 맞춘다 [R6-17].
- LLM judge 점수 상승만으로 채택하지 않는다. 결정론적 수용 검사, frozen holdout, canary, 사람 검토 중 최소 둘을 함께 둔다.
- 단일 preprint 수치(22%, 11종, 68%)를 임계값 법칙으로 쓰지 않는다. 방향 근거로만 쓴다.
- held-out 없이 학습 과업 점수로만 자기 수정 하네스를 운영하지 않는다 [R4:C-11].

## 측정 지표
- 채택 전후 with/without Δ 와 pass^3
- 이전 과업 세트의 회귀율(BWT 관점)
- 잠긴 holdout 점수와 select 점수의 차이(과적합 신호)
- canary 위조율(존재하지 않는 기능을 지어낸 비율, 목표 0)
- judge 와 사람 판정의 일치율(Cohen's κ)
- 롤백 횟수와 롤백까지 걸린 시간

## 관련 자료
- [[harness-evaluation]] — 채택 판정과 판정자 한계
- [[harness-academic-literature-2026]] — RSIBench·AHE·Bayesian-Agent 등 근거 요약
- [[harness-structure-vs-prose]] — 구조 편집이 산문 편집보다 전이된다는 근거
- [[prompt-evaluation-methodology]] — judge 편향과 처방
- [[generator-evaluator-separation]] — 생성자와 평가자 분리
- [[evaluation-integrity-family]] — 지표 해킹과 평가 오염
- [[harness-lifecycle]] — 채택 이후의 관리
- [[two-instance-skill-authoring]] — 사람이 끼는 스킬 개정 루프

## 출처
- RSIBench, arXiv 2612.41450 · Agentic Harness Engineering, arXiv 2604.25850 · Evolving to Match Capabilities, arXiv 2610.33024 · EvoHarnessBench, arXiv 2609.04280 (preprint, R4:C-11·C-12·C-13·C-15)
- skill-creator SKILL.md: https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md (R6-09)
- Catching One in Five, arXiv 2606.10315 · LLM-as-a-Judge Is Not an Oracle, arXiv 2609.02246 (preprint, R6-15·R6-16)
- Darwin Gödel Machine, arXiv 2505.22954 (preprint, R6-17) · Agentic Context Engineering, arXiv 2510.04618 (ICLR 2026 표기, 학회 기록 미대조, R6-18)
- The components of agent memory (2026-11-06): https://www.anthropic.com/research/components-of-agent-memory (R2:F2) · Prompting Claude Fable 5.2 (R2:B1)
- Bayesian-Agent, arXiv 2606.08348 (기존 코퍼스, 초록 수준)
