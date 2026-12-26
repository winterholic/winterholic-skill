---
name: prompt-evaluation-methodology
topic: 프롬프트/에이전트 평가 방법론 — LLM-as-judge 편향과 처방, 자기선호의 블라인드 약화와 "내 것" 라벨 효과 (학술 + Anthropic 공식)
category: 07-llm-theory
added: 2026-07-07
last_verified: 2026-12-27
volatility: experiment
source: arXiv:2306.05685 (Zheng et al., 초록 직접) · arXiv:2410.21819 (초록 직접) · https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (직접) · https://platform.claude.com/docs/en/docs/test-and-evaluate/develop-tests (raw 직접 — 가장 확실) · 2026-12 추가: arXiv 2608.18091 · 2606.20093 · 2609.30048 (R4, V-R4) · arXiv 2305.17926 · 2606.10315 · 2609.02246 (R6)
tags: [evals, llm-as-judge, position-bias, verbosity-bias, self-preference, author-label, grading, blind-evaluation]
status: revised-2026-12-27
revision_note: 2026-12-27 "자기선호 재검토" 절을 추가했다. 블라인드 조건에서 자기선호가 약하거나 사라지고 "self/other" 라벨이 점수를 양방향으로 움직인다는 결과(R4:C-19~C-21), 위치 편향 완화(R6-13), 운영 judge 의 낮은 포착률(R6-15·R6-16)과 "volume over quality" 원칙의 긴장을 반영했다. 기존 처방은 유지하되 분리의 근거 비중을 조정했다.
verification_note: 4개 기존 출처는 2026-07-07 직접 확인. 2026-12 추가분은 모두 preprint 초록 수준이다(2608.18091 의 EMNLP Findings 2026 은 arXiv comment 표기뿐, ACL Anthology 미대조). Zheng의 편향별 세부 수치는 본문에만 있어 미채록.
---

# 프롬프트/에이전트 평가 방법론

## 핵심 한 줄
LLM-as-judge는 인간 선호와 80%+ 일치하는 확장 가능한 평가법이지만 position·verbosity·self-enhancement 편향이 문서화돼 있다(Zheng 2023). 2026 preprint 들은 블라인드 조건에서 자기선호가 약하거나 사라지고 "내 것" 라벨 자체가 점수를 움직인다고 보고했다. 처방은 결정론적 채점 우선, LLM 은 필요할 때만, 저자 라벨을 숨기고 순서를 바꿔 두 번 판정, 사람이 보정한다.

## 학술 앵커

1. **Zheng et al. 2023 (arXiv:2306.05685, NeurIPS)** — LLM-as-judge 기초 문헌. 편향 3종 + 한계 명시: "position, verbosity, and self-enhancement biases, as well as limited reasoning ability". 그럼에도 "strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well, achieving over 80% agreement, the same level of agreement between humans."
2. **Self-Preference Bias (arXiv:2410.21819)** — 기제 규명: "LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators, **regardless of whether the outputs were self-generated**" — 자기 출력이라서가 아니라 자기에게 친숙한 텍스트라서 선호. 같은 모델로 생성·평가하면 편향 필연.
3. 인접(제목만 확인): "A Systematic Study of Position Bias in LLM-as-a-Judge"(ACL) · "Judging the Judges: ... Bias Mitigation Strategies"(arXiv:2604.23178) — 원문 미독.

## Anthropic 공식 처방 (verbatim)

**Grader 위계** (develop-tests docs, raw 확인):
> "**Code-based grading:** Fastest and most reliable... **Human grading:** Most flexible and high quality, but slow and expensive. Avoid if possible. **LLM-based grading:** Fast and flexible... Test to ensure reliability first then scale."

**LLM-grader 운용 규칙**:
- "Generally best practice to use a different model to evaluate than the model used to generate the evaluated output" — self-preference(위 2번)의 직접 처방
- 상세 루브릭 + 출력 강제("output only 'correct' or 'incorrect'") + "Encourage reasoning: Ask the LLM to think first ... and then discard the reasoning"
- "To avoid hallucinations, give the LLM a way out, like providing an instruction to return 'Unknown'." (demystifying-evals)

**eval 설계** (demystifying-evals + develop-tests):
- "A good task is one where two domain experts would independently reach the same pass/fail verdict." / "Ambiguity in task specifications becomes noise in metrics."
- "We recommend choosing deterministic graders where possible, LLM graders where necessary."
- "**Prioritize volume over quality:** More questions with slightly lower signal automated grading is better than fewer questions with high-quality human hand-graded evals."
- "Converting user-reported failures into test cases ensures your suite reflects actual usage."
- 신뢰도 지표: "pass@k measures the likelihood that an agent gets at least one correct solution in k attempts" vs "pass^k measures the probability that all k trials succeed" — 에이전트 안정성엔 pass^k가 정직.

## 자기선호 재검토 (2026-12-27)
2026 하반기 preprint 3편은 "같은 모델이 평가하면 자기 출력을 편애한다"는 전제를 약화한다. 대신 저자 라벨이 변수로 드러났다.

- **블라인드에서는 자기선호가 사라졌고, 라벨이 점수를 움직였다.** 10개 LLM 에서 블라인드 평가 시 자기선호가 나타나지 않았다. 반면 "self"·"other" 라벨만 붙여도 점수가 양방향으로 움직였다(자기 라벨은 부풀리고 타인 라벨은 깎음) [arXiv 2608.18091, 초록, 서사 제약 선택 과제, EMNLP Findings 2026 은 comment 표기].
- **검증 가능한 과제에서는 효과가 작거나 없다.** 검증기 기반 수정 수락 과제에서 저자 모델과 새 모델의 거절률 차이는 −5.1pp(95% CI −12.9–+2.7)였다. 13pp 미만 효과는 배제하지 못한다 [arXiv 2606.20093, 초록, 85비교].
- **코드에서는 "자기 것"을 알아보지도 못했다.** 코드 저자 판별은 우연 수준(balanced accuracy 49–58%)이었고, 쌍대 "자기 것 고르기"는 길이와 r=0.93 으로 상관했으며 길이를 정규화하자 Claude Haiku 의 자기선호도 사라졌다 [arXiv 2609.30048, 초록]. 2번 학술 앵커의 "친숙함(낮은 perplexity)" 기제와 같은 방향이다. 문체·길이 같은 표면 특징이 원인이라는 해석이다.

**함의.** 생성자와 평가자를 분리하는 원칙은 유지한다. 다만 근거의 무게가 옮겨 간다. 같은 모델이냐보다 (a) 평가자가 생성 과정의 컨텍스트를 공유하지 않는가 (b) 평가자에게 저자 라벨("네가 쓴 것", "다른 모델이 쓴 것")이 보이지 않는가 (c) 길이 같은 표면 특징이 통제됐는가가 더 직접적인 변수다. 평가 프롬프트에서 저자를 밝히지 않는다. 다른 모델을 쓰라는 공식 처방은 비용이 크지 않으면 계속 따른다.

**위치 편향은 양 순서로 집계한다.** ChatGPT 를 judge 로 쓰면 순서만 바꿔도 80개 중 66개에서 승자가 바뀌었다. 완화책은 양 순서 판정을 집계하는 Balanced Position 이다 [arXiv 2305.17926, 2023 모델, 초록]. pairwise 비교는 A/B 순서를 바꿔 두 번 판정하고 두 번 모두 이긴 경우만 승으로 센다.

**대량 자동 채점과 운영 결함 사이의 긴장.** 아래 공식 처방의 "Prioritize volume over quality"와 달리, 운영 거래 에이전트의 내장 judge 는 사람이 찾은 체계적 패턴의 22%만 잡았다 [arXiv 2606.10315, 단일 배포]. 자기개선 루프에서는 만점이 실제 능력 68%를 가린 사례가 보고됐다 [arXiv 2609.02246, 단독 저자]. 둘 다 preprint 단일 사례라 volume 원칙을 폐기할 근거는 아니다. 대량 자동 채점은 회귀 최저선으로 쓰고, 채택 결정에는 소수의 사람 검토, frozen holdout, canary 를 함께 둔다. 루프 설계는 [[self-evolving-harness]], 평가 설계는 [[harness-evaluation]].

## 하네스 결정에의 매핑

1. **[[../03-patterns/generator-evaluator-separation]]의 학술 바닥**: 분리해야 하는 이유는 self-preference(perplexity 친숙성)와 함께, 위 재검토에 따르면 컨텍스트 비공유와 저자 라벨 차단이 더 직접적이다 — "다른 모델/신선한 컨텍스트로 평가" 공식 처방과 일치. 사용자 셋업의 senior-review 독립 검증자·two-instance authoring([[../03-patterns/two-instance-skill-authoring]])도 같은 원리.
2. **스킬/훅 개선 판단에 적용**: "고쳤더니 좋아진 느낌"은 verbosity·position 편향에 취약 — 가능하면 결정론적 신호(발동 횟수·오탐률 카운트)로, LLM 판정은 루브릭+타모델로.
3. **失敗 사례 → 테스트 케이스 전환**: gotchas 절 운영([[../03-patterns/skills-in-practice-anthropic]])과 동형 — 실패를 휘발시키지 않고 평가 자산화.

## 관련 자료
- [[../03-patterns/generator-evaluator-separation]] · [[../03-patterns/two-instance-skill-authoring]] · [[context-engineering-principles]]
- [[harness-evaluation]] — 평가 설계와 판정자 한계를 묶은 영역 hub
- [[self-evolving-harness]] — judge 를 회귀 최저선으로 쓰는 자동 개정 루프
- [[harness-academic-literature-2026]] — 2026 학술 문헌 지도

## 출처
- Zheng et al. 2023 https://arxiv.org/abs/2306.05685 · Self-Preference Bias https://arxiv.org/abs/2410.21819 (초록 직접, 2026-07-07)
- Demystifying evals for AI agents https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents · develop-tests https://platform.claude.com/docs/en/docs/test-and-evaluate/develop-tests (2026-07-07)
- arXiv 2608.18091 · 2606.20093 · 2609.30048 (preprint 초록, R4:C-19~C-21, V-R4 #13, 2026-12-27)
- arXiv 2305.17926 · 2606.10315 · 2609.02246 (preprint 초록, R6-13·R6-15·R6-16, 2026-12-27)
