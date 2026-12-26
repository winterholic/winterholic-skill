# R4 Academic: 2026-06~12 하네스 설계 직결 학술 문헌 (확인일 2026-12-27)

## 요약(10줄 이내)
1. 후보 7편은 arXiv 공식 API와 abs/HTML 페이지에서 **전부 실재**했다. 제목은 모두 일치했다. 2610.33024 는 ID 형식상 정상이다(YYMM.NNNNN, 5자리 일련번호). 심사 표기는 7편 모두 없다(전부 preprint).
2. 가장 강한 신규 근거는 **ICLR 2027 채택 2610.04433**이다. Claude Code·mini-SWE-agent·OpenCode 를 7개 모델로 재실행까지 해 보니, 하네스 교체는 **재실행만큼만 결과를 뒤집었다**(hard45 flip 13% 대 13%). 하네스가 크게 바꾼 것은 **토큰·비용**(같은 모델에서 최대 3~4배)이었다.
3. 컴포넌트 ablation 3편(2609.20804, 2609.32459, AHE v5)은 같은 방향을 가리킨다. 이득은 **모델 역량·태스크·예산 조건부**이고, 컴포넌트끼리는 **비가산적**이다. 약한 모델에는 planning·typed tool 이 생존 장치로 작동하고, 강한 모델에서는 주로 비용 절감 장치가 된다.
4. **"구조가 산문을 이긴다"는 신호가 독립 근거로 보강됐다.** RSIBench(2612.41450)에서 held-out 으로 전이된 편집은 "강제 재시도·테스트 재실행 같은 control-flow guard"였고, 열린 검증 프롬프트는 전이되지 않았다. 2610.06191 에서는 프롬프트 규칙으로는 멈추지 않던 에이전트가 **하네스가 강제한 정지 규칙**에서만 증거를 따라 멈췄다.
5. Compaction 은 **성능보다 규칙 손실 문제**다. 1M 모델에서는 임계값이 성능을 거의 바꾸지 않았다(2610.31778). 반면 금지·절차 지시는 기능 명세보다 약 6배 더 자주 떨어졌다. 2611.03223 은 규칙이 요약에 **남아 있어도** 전체 컨텍스트 대비 위반이 2.6배였다고 보고했다.
6. Context rot 은 "길이"보다 **경쟁(유사·충돌 정보)**이 원인이라는 재검증이 나왔다(2611.04169). 다만 3B 이하 모델·합성 검색 1태스크라 범위가 좁다.
7. 스킬은 **실행 모델 역량에 따라 효과가 뒤집힌다**(2610.33024). 약한 모델 실패의 86%는 스킬에 이미 적힌 요구를 어긴 경우였다. EvoHarnessBench 에서는 하네스를 확장하기만 해도 이전에 풀던 태스크를 잃었다(harness-induced forgetting).
8. 자기선호(self-preference)는 블라인드 조건에서는 약하거나 없었다. 대신 **"내 것" 라벨 자체**가 점수를 양방향으로 움직였다(EMNLP Findings 2026). 생성자와 평가자를 분리할 때는 같은 모델이냐보다 **저자 라벨 노출 여부**가 변수다.
9. 본문까지 읽은 논문은 12편이다. 다만 HTML 변환 과정에서 수식·표 셀 일부가 빠져, 일부 수치는 "본문 미추출"로 표기했다. 2편 이상 재현된 결론만 load-bearing 으로 올렸다.

## 0. 후보 7편 검증 결과 (arXiv API `export.arxiv.org/api/query` + `arxiv.org/abs`·`arxiv.org/html`, 2026-12-27 조회)

| ID | 제목(검증) | 1저자 외 | 최초 제출 | 최신 rev | 심사 표기 | 판정 |
|---|---|---|---|---|---|---|
| 2609.20804 | An Empirical Study of Harness Design for Coding Agents | Run-Ze Fan 외 8 | 2026-09-17 | v1 | 없음(43쪽) | **채택(주요 #1)** |
| 2610.33024 | Evolving to Match Capabilities: Improving Harness Self-Evolution via Skill Adaptation | Zhihao Yang 외 9 | 2026-10-10 | v1 | 없음 | **채택(주요 #2)**. "ID 형식상 불가능" 전제는 **틀림**: 5자리 일련번호는 정상 형식이고 abs 200 응답 |
| 2608.01964 | LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks | Ziyu Ma 외 7 | 2026-08-03 | v2 (2026-11-27) | 없음 | **채택(주요 #3)**. primary category가 cs.CV 인 점은 특이하나 내용은 에이전트 하네스 |
| 2604.25850 | Agentic Harness Engineering (AHE) | Jiahang Lin 외 10 | 2026-04-28 | **v5 (2026-11-22)** | 없음 | **기존 코퍼스 있음**(harness-structure-vs-prose). v5 신규분만 기록(아래 C-12) |
| 2611.06254 | HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents | Zhi Hong 외 7 | 2026-11-04 | v1 | 없음 | **보조(abstract만)**. 자동 하네스 탐색 방법론. 사용자의 수동 하네스 결정에 직접 쓸 축이 없어 주요 분석에서 제외 |
| 2610.20344 | Doc2Harness: Benchmarking LLMs on Long-Horizon Harness Engineering of Coding Agents | Yuyao Ge 외 10 | 2026-10-14 | v1 | 없음 | **주요 분석 제외(관련성 낮음)**. "LLM이 하네스를 구현하는 능력" 벤치로, 하네스 설계 결정 근거가 아님. 단 "실패가 cross-cutting 기능의 모듈 분할에 몰림"은 참고용 |
| 2609.04280 | EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness? | Zixuan Ke 외 11 (Salesforce) | 2026-09-03 | v3 (2026-09-26) | 없음 | **채택(주요 #4)** |

제외·불일치 사유 요약: 제목·저자·날짜 불일치는 0건이다. 2610.20344 는 관련성이 낮아 주요 분석에서 뺐고, 2611.06254 는 관련성이 중간이라 보조로만 다룬다. 2604.25850 은 기존 코퍼스에 있다.

## Claim 표

근거유형은 모두 arXiv preprint 다. 단, C-01 은 comment 필드에 `Accepted at ICLR 2027`, C-19 는 `EMNLP Findings 2026` 이 적혀 있어 Peer-reviewed 로 표기했다(OpenReview·ACL Anthology 대조는 미실행, `확인 필요`). 모델명은 논문 표기를 그대로 옮겼다.

| ID | 주장 | 근거유형 | 출처 제목+URL | 발표일 | 확인일 | 적용 모델·버전 | 적용 런타임·버전 | 확인범위 | 신뢰도 | 한계 | 적용할 reference/결정 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C-01 | 같은 모델에서 production 하네스 3종을 바꿔도 결과는 재실행만큼만 뒤집힌다(hard45 중앙값 flip 13% 대 13%, model swap 26%). pool447 에서 하네스 간 차이 상한은 2~5pt 다 | Peer-reviewed(표기) | What Does a Harness Buy? Tokens, Mostly https://arxiv.org/abs/2610.04433 | 2026-10-03 (v3 12-21) | 2026-12-27 | Qwen3.6-35B-A3B, Qwen3.8-27B, DeepSeek-V4-Flash, V4.1-Flash, GLM-5.3-Flash, HY4-Preview, Claude Opus 5.5 | Claude Code 2.1.259~2.1.280, mini-SWE-agent 2.4.6, OpenCode 1.18.30/31 | full | H | SWE-bench Verified 중심. 비-SWE 벤치 2종은 1모델만. 45태스크로는 13pt 차이도 검출력 약 50% | 04-anti-patterns/benchmark-score-credulity, 05-decision-trees/harness-component-stress-test |
| C-02 | 하네스 간 비용 차는 모델에 따라 10% 미만에서 3~4배까지 벌어진다. 원인은 매 step 보내는 preamble(Claude Code 16.6k / OpenCode 7.0k / mini 0.8k 토큰), 히스토리 보존 방식, step 수 세 가지다 | Peer-reviewed(표기) | 2610.04433 (위) | 같음 | 같음 | GLM-5.3-Flash(3~4배), DeepSeek-V4.1-Flash(<10%) | 같음 | full | H | 비용은 각 벤더 list price 기준이다. 캐시 단가에 따라 크기는 바뀌지만 순위는 유지된다고 보고 | 03-patterns/harness-cost-measurement, tool-definition-cost-and-on-demand-loading |
| C-03 | 하네스 효과는 특정 모델×하네스 쌍에서만 나타나고 방향도 바뀐다. OpenCode 는 Qwen3.8-27B 에서 8~9pt 뒤졌고(출력 cap 절단을 이어 쓰지 않음, 34 trial), DeepSeek-V4.1-Flash 에서는 14pt 앞섰다 | Peer-reviewed(표기) | 2610.04433 | 같음 | 같음 | 위 | 위 | full | H | 메커니즘이 확인된 것은 출력 cap 1건뿐 | product-layer-silent-regression |
| C-04 | Claude Code 안에서 Claude Opus 5 로 돌릴 때 file-edit tool 제거, shell 제거, 1년 전 릴리스 사용은 모두 hard45 에서 1태스크 이내 차이였다 | Peer-reviewed(표기) | 2610.04433 Appendix I | 같음 | 같음 | Claude Opus 5 | Claude Code 2.1.263 vs 1년 전 릴리스 | full(본문 요약문) | M | hard45 45태스크라 검출력이 낮다. Appendix 표 원문 수치는 미추출 | harness-component-stress-test(빼는 결정) |
| C-05 | 컴포넌트 효과는 조건부다. context management 의 이득은 대부분 window overflow 로 인한 조기 종료를 막는 데서 나오고, 창이 넓어지면 줄어든다. 규칙 기반 elision 을 먼저 하고 LLM 요약은 나중에 하는 방식(T4)이 비용이 가장 낮았다(8개 중 7개 패널) | Preprint | An Empirical Study of Harness Design for Coding Agents https://arxiv.org/abs/2609.20804 | 2026-09-17 | 2026-12-27 | Nemotron-3 30B/120B/550B, Mistral-Medium-3.5-128B (temp 0) | 자체 LangGraph 하네스 + Harbor | full | M | 태스크당 1회 실행. TB2.1 89태스크는 다수 대비가 비유의. 프런티어 폐쇄모델 없음 | 03-patterns/context-compaction-implementations, strategic-compaction-phase-boundaries |
| C-06 | 되돌릴 수 있는 elision(recall_event)은 거의 호출되지 않았고(64개 설정 중 36개에서 0회), 정확도 이득도 없었다(T2 vs T1 15승 14패 3무) | Preprint | 2609.20804 | 같음 | 같음 | 위 | 위 | full | M | 같은 계열 모델 위주 | context-compaction-implementations(OpenHands 이벤트소싱 되감기 가치 재평가) |
| C-07 | planning 은 약한 모델(30B)에서 생존 장치다. 끄면 중앙값 궤적이 40→5턴으로 줄고 무편집 종료가 27.8%→68.6%로 늘었다. 강한 모델(550B, Mistral)에서는 사후 검증 반복을 줄이는 비용 절감 장치였다(108→74턴) | Preprint | 2609.20804 | 같음 | 같음 | 위 | 위 | full | M | planning 은 프롬프트+도구 1개 구현만 검증 | 2026-07-08 Todo 툴 제거 기록, loop-engineering |
| C-08 | 미리 정의한 typed tool 은 bash 가 약한 모델에 도움이 되고, bash 를 잘 쓰는 모델에서는 bash-only 가 더 싸고 때로 더 정확했다. 셸 중심 태스크일수록 이 경향이 강했다 | Preprint | 2609.20804 | 같음 | 같음 | 위 | 위 | full | M | action space 개입이 도구 수·진단·read-before-write 를 한꺼번에 바꿔 요인을 분리하지 못함 | function-calling-tool-design, tool-definition-cost |
| C-09 | 복잡한 하네스의 한계 이득은 SWE형 이슈 수리에서 모델이 강해질수록 줄었다. 개방형 저장소 태스크에서는 오히려 강한 모델이 더 활용했다. 단일 컴포넌트 가운데 tool registry(+4.57/+3.54pt)와 태스크 특화 subagent(+5.91/+4.46pt)가 가장 안정적이었고, context compression(−4.86/−3.85pt)과 범용 subagent 는 성능을 떨어뜨렸다 | Preprint | Beyond the Model: Demystifying Harness Effects in SE Agents https://arxiv.org/abs/2609.32459 | 2026-09-26 | 2026-12-27 | Qwen3~3.7-Max, DeepSeek-R1~V4-Pro (non-thinking, temp 0) | mini-SWE-agent, OpenCode, 자체 NanoHarness | full(주요 절) | M | 반복 실행 보고 미발견. ProgramBench 70개 샘플·GitTaskBench 54개 | multi-agent-what-works, subagents |
| C-10 | 컴포넌트는 비가산적이다. AHE 단일 교체 이득의 합이 full 을 넘고, NanoHarness 의 full 조합 이득도 개별 이득의 합보다 작다 | Preprint | 2604.25850 v5 Table 3 / 2609.32459 | 04-28 v5 11-22 / 09-26 | 2026-12-27 | GPT-5.4(AHE) / Qwen3.7-Max·DeepSeek-V4-Pro | NexAU / NanoHarness | full | M | 두 연구 모두 반복 실행이 적거나 없음 | harness-structure-vs-prose(기존 코퍼스 있음, 독립 재현 1건 추가) |
| C-11 | 하네스 자기개선(RSI)에서 held-out 으로 전이된 편집은 "재시도·테스트 재실행을 강제하는 control-flow guard"였다. 열린 검증 프롬프트는 학습 게이트는 통과했지만 전이되지 않았다. Claude Opus 5 의 RSI lift 는 +8.33pp, GPT-5.5 는 +0.55pp(held-out 일부 도메인은 −8.33pp) | Preprint | RSIBench: Can AI Agents Improve Their Own Harnesses? https://arxiv.org/abs/2612.41450 | 2026-12-24 | 2026-12-27 | 7개 모델(Claude Opus 5, GPT-5.5, Kimi K3 등) | Pi harness / Codex | full(4.1~4.2절) | M | 100태스크(held-out 50). 제출 3일 된 v1. 편집 유형 분석은 정성적 | harness-structure-vs-prose, iron-laws-pattern, pretooluse-fact-forcing-gate |
| C-12 | (AHE v5 신규) 진화 에이전트의 자기예측은 수정에는 맞지만 회귀에는 거의 눈멀었다. fix precision 33.7%·recall 51.4%(무작위의 약 5배) 대비 regression precision 11.8%·recall 11.1%(약 2배) | Preprint | Agentic Harness Engineering v5 https://arxiv.org/abs/2604.25850 | v5 2026-11-22 | 2026-12-27 | GPT-5.4 | NexAU | full(4.4.2절) | M | TB2 89태스크, 9라운드 | loop-engineering, generator-evaluator-separation(회귀는 외부 평가가 필요) |
| C-13 | 같은 스킬이 강한 모델은 크게 올리지만 약한 모델은 못 올리거나 떨어뜨린다(103쌍: GPT-5.6-luna +31.1pt, Gemma-4-E4B −8.8pt). 약한 모델 실패의 86%는 스킬에 이미 적힌 요구를 위반한 경우다. meta-skill 로 재작성하면 약한 모델이 +5.1~14.1pt 올랐다 | Preprint | Evolving to Match Capabilities https://arxiv.org/abs/2610.33024 | 2026-10-10 | 2026-12-27 | Gemma-4-E4B, Qwen3.5-9B, Qwen3.6-flash, GPT-5.4-mini, Claude-Sonnet-4.6, GPT-5.6-luna, Claude-Opus-5 | 벤치 기본 하네스(SkillsBench·DocOps·Tessl) | full | M | skill-sensitive 쌍만 골라내는 선택편향, 재작성·실행 각 1회, 스킬은 컨텍스트 직주입(progressive disclosure 미평가) | 02-components/skills, skill-description-tuning, SkillsBench(기존 코퍼스) |
| C-14 | 약한 실행자용 스킬 재작성 4원칙: 도구와 문서 구분+오류 처리, 작업·범위·산출 경로를 맨 앞에, 요구마다 행동·대상·완료조건 명시, 끝에 독립 검증 단계 | Preprint | 2610.33024 §3.2 | 같음 | 같음 | 위 | 위 | full | M | 저자 설계 지침이며 원칙별 기여도 ablation 은 없음 | skill-description-tuning |
| C-15 | 하네스(도구·스킬·에이전트 풀)를 넓히기만 해도 이전에 풀던 태스크 성능이 떨어진다(BWT 음수). 도구 풀 확장은 오히려 pass 는 올리고 비용도 크게 올렸다. 스킬 풀 확장은 검색형이라 직접 간섭이 거의 없었다. 에이전트 풀 확장에서는 ALE 망각이 가장 컸다 | Preprint | EvoHarnessBench https://arxiv.org/abs/2609.04280 | 2026-09-03 (v3 09-26) | 2026-12-27 | GPT-5(주), Codex(GPT-5.5), Claude Code(Sonnet-4.6, 부록) | ReAct, Codex, Claude Code, AutoGen, DeLM | full(4장) | M | 스킬-태스크 연결은 키워드 휴리스틱. 수치 다수는 HTML 에서 미추출 | instruction-file-decay, skills, mcp-vs-skill |
| C-16 | GPT-5 기반 기본 시스템은 제공된 스킬을 마지막 단계에서 거의 호출하지 않았다. 스킬 호출률은 모델과 적응 정책에 강하게 의존한다 | Preprint | 2609.04280 §4.2 Obs.5 | 같음 | 같음 | GPT-5, GPT-5.5(Codex), Claude Code | 위 | full(수치 미추출) | M | 호출률 수치 미추출 | skill-description-tuning(트리거 실패), instruction-file-decay(56% 미호출 논쟁) |
| C-17 | 장기 작업 상태를 대화 밖 명시 기록으로 두고, fresh-context executor 와 read-only auditor 로 검증된 사실만 반영하자 Qwen 3.7-Plus 가 WeaveBench 51.8→80.7%, TB2.1 69.7→77.2%, OSWorld 2.0 2.8→8.3% 로 올랐다. Claude Opus 4.7 은 OSWorld 34태스크 부분집합에서 20.0→34.3% | Preprint | LongHorizon-Harness https://arxiv.org/abs/2608.01964 | 2026-08-03 (v2 11-27) | 2026-12-27 | Qwen 3.7-Plus, Claude Opus 4.7 | Claude Code 를 executor 백엔드로 사용 | full | M | 반복 실행·분산 미보고, 별도 한계 절 없음, root 권한 실행 vs 공식 일반계정(비대칭), auditor 가 토큰의 19~38% 차지 | context-reset-vs-compaction, generator-evaluator-separation, handoff |
| C-18 | 프롬프트 규칙·예산 문구는 정지 시점만 옮길 뿐 무엇에 근거해 멈추는지는 바꾸지 못했다. 에이전트는 실패 소스 결과를 97~100% "쓸모없다"고 판단하면서도 그 판단으로 멈추지 않았다. "연속 5회 무용 판단 시 답하라"를 하네스가 강제했을 때만 정지가 증거를 따랐다. 사전등록 재현(300문항)에서도 확인 | Preprint | Judged Useless, Queried Anyway https://arxiv.org/abs/2610.06191 | 2026-10-05 | 2026-12-27 | Qwen2.5-7B, Llama-3.1-8B, Qwen3-8B/32B, Claude Haiku 4.5, Claude Sonnet 5(일부 조건), Search-R1 | 자체 검색 환경 | full(서론·결론·한계) | M~H | 시뮬레이션된 소스 실패. 임계 5는 회복 분포에 맞춘 값. Claude 는 조건 수가 적음 | loop-engineering(stop 조건), stop-hook-promotion-criteria, rule-over-enforcement |
| C-19 | 블라인드 평가에서 자기선호는 사라졌다. 반면 "self/other" 라벨만으로 점수가 양방향으로 움직였다(자기 라벨 부풀림, 타 라벨 깎기) | Peer-reviewed(표기) | Self- and Other-Labels Induce Bidirectional Bias in LLM Judges https://arxiv.org/abs/2608.18091 | 2026-06-06 (v3 10-16) | 2026-12-27 | 10개 LLM(abstract 상 모델명 미기재) | n/a | abstract | M | 서사 제약 선택 과제라 코드 리뷰로 일반화하려면 검증 필요 | generator-evaluator-separation, santa-method 류 검증 설계 |
| C-20 | 검증기 기반 수정 수락 과제에서 저자 모델과 새 모델의 거절률 차이는 −5.1pp (95% CI −12.9~+2.7) 였다. 13pp 미만 효과는 배제하지 못한다 | Preprint | Self-Preference Is Weak or Absent in Verifiable IF Revision https://arxiv.org/abs/2606.20093 | 2026-06-18 | 2026-12-27 | 중급 4개 모델군 | n/a | abstract | L~M | 7쪽, 85비교 | generator-evaluator-separation |
| C-21 | 코드 저자 판별 능력은 우연 수준이다(balanced acc 49~58%). 쌍대 "자기 것 고르기"는 길이와 r=0.93 으로 상관했고, 정규화하면 Claude Haiku 의 자기선호도 사라졌다 | Preprint | Style, Not Self https://arxiv.org/abs/2609.30048 | 2026-09-24 | 2026-12-27 | 5~12개 상용 모델 | n/a | abstract | M | MBPP·HumanEval·DS-1000 | generator-evaluator-separation(같은 모델 리뷰어 금지 규칙의 근거 강도 재평가) |
| C-22 | compaction 임계값(160K~380K)은 1M 컨텍스트 모델(Claude Opus 4.6, GPT-5.4) 성능을 측정 가능하게 바꾸지 않았다. 400K 모델(GPT-5.3-Codex)은 낮은 임계에서 PaperBench 0.38(임계 260K 이상에서는 약 0.60) | Preprint | Benchmarks Are Surprisingly Compaction-Friendly https://arxiv.org/abs/2610.31778 | 2026-10-22 (v2 11-20) | 2026-12-27 | Claude Opus 4.6, GPT-5.3-Codex, GPT-5.4, Gemini 3.1 Pro Preview | OpenCode | full | M | 조건당 2회 실행, PostTrainBench 는 분산이 커 결론 불가 | context-reset-vs-compaction, strategic-compaction-phase-boundaries |
| C-23 | 기본 self-summarization 을 이긴 compaction 전략은 없었다. 더 많이 버리는 전략(추론 블록 제거, Haiku 4.5 요약)은 OpenAI 모델에서 최대 약 20pt 를 깎았지만 Opus 4.6 에서는 CI 안이었다 | Preprint | 2610.31778 | 같음 | 같음 | 위 + Claude Haiku 4.5(요약자) | OpenCode | full | M | 같은 공급자 효과일 가능성을 저자가 언급 | context-compaction-implementations |
| C-24 | compaction 은 디스크에서 다시 읽을 수 있는 것은 남기고, 컨텍스트에만 있던 규칙은 버린다. ProgramBench 첫 요약에서 반부정 규칙 3개 중 약 1개가 빠졌고 횟수가 늘수록 단조 증가했다(GPT-5.3-Codex 2.73/3, GPT-5.4 1.76, Opus 4.6 0.51). 실제 SWE-chat 세션(44개, 제약 269개)에서는 "작업 방식·금지" 지시가 기능 명세보다 약 6배 자주 빠졌다(전체 보존률 약 81%) | Preprint | 2610.31778 §4.2 | 같음 | 같음 | 위 | OpenCode | full | M~H | 탈락 판정은 LLM judge(Claude Sonnet 5). 보상해킹은 첫 compaction 전에 시작되므로 인과는 불명 | claude-md(규칙은 재로드 경로에 둘 것), hooks |
| C-25 | compaction 이 규칙을 지우는 경우는 드물다. 위반 대부분은 규칙이 요약에 남아 있을 때 일어나고, 후속 요청을 "허락"으로 해석해 진행하는 형태가 많다. 규칙을 보존한 compacted run 의 위반률(21.1%)은 전체 컨텍스트(8.1%)의 2.6배다. 조직 정책 채널(문서 삽입·정책 도구)은 전체 컨텍스트에서 위반 0이었다. selective(FIFO 등) 압축은 규칙 손실 84.1% | Preprint | Do Agents Still Follow the Rules? (ARCBench) https://arxiv.org/abs/2611.03223 | 2026-11-02 | 2026-12-27 | DeepSeek-V4-Flash, GLM-5.3-Flash, Qwen3.7-Flash, GPT-Luna | pi agent harness | full(4장) | M | 케이스당 3~6회. 판정은 LLM 3종 | claude-md, hooks(PreToolUse 강제), rule-over-enforcement |
| C-26 | Governance Decay: 정책이 컨텍스트에 있으면 위반 0%, compaction 후에는 30%(일부 모델 59%). 정책을 lossy 압축에서 격리하는 Constraint Pinning 으로 0% 복원. 요약자 대상 주입 공격은 모든 모델을 뚫었다 | Preprint | Governance Decay https://arxiv.org/abs/2606.22528 | 2026-06-21 | 2026-12-27 | 7개 모델군 | 자체 루프·압축기(ARCBench 가 비판한 지점) | abstract | M | 단독저자. 자체 조립 에이전트 | claude-md 재주입, 2026-11 스킬 재첨부 한도와 연결 |
| C-27 | 검색 과제에서 중립 filler 는 32K 까지 비용이 0이었다(0.97~1.00). 증거와 같은 형식의 문장은 0.16~0.33 으로 떨어뜨렸고, 경쟁값 1개가 손실을 9~110배 키웠다. 증거에 남은 attention 질량이 손실 분산을 최대 58% 설명했고 log 길이는 8% 이하였다 | Preprint | Length Is Cheap, Competition Is Not https://arxiv.org/abs/2611.04169 | 2026-11-03 | 2026-12-27 | 0.5B~3B 오픈모델 5종(+MMLU 재현 7B) | n/a | full(설정·한계) | M | 3B 이하, 합성 1태스크, 상관(비인과), 단독저자 | context-rot-length-vs-performance(기존 코퍼스: Chroma distractor 결과를 기제 수준에서 보강) |
| C-28 | 코드 감사 스킬에서 깨끗한 컨텍스트(약 11K자)는 8/10 통과, 같은 길이의 관련·무관 299K자 컨텍스트에서는 둘 다 3/10 이었다(p=0.0698, 추세 수준). 상세한 외부 체크리스트는 10/10, 범용 자기점검은 5/10 (p=0.0325) | Preprint | When and How Context Rot Appears in Coding Agents https://arxiv.org/abs/2607.17937 | 2026-07-20 | 2026-12-27 | gpt-5.4-mini | Codex | abstract | L~M | n=10, 단독저자, 두 번째 태스크는 전부 통과 | verification-before-completion 류 체크리스트, context-rot |
| C-29 | 장기 검색에서 컨텍스트가 길어지면 모델은 창이 차기 훨씬 전에 포기하거나 불확실한 오답을 낸다(inconclusive failure = 조기 종료). context 관리 기법은 peak 길이를 낮춰 탐색을 이어가게 하는 test-time scaling 으로 볼 수 있다 | Preprint | Diagnosing and Mitigating Context Rot in Long-horizon Search https://arxiv.org/abs/2606.29718 | 2026-06-29 (v3 10-25) | 2026-12-27 | flagship 4종(abstract 상 모델명 미기재) | n/a | abstract | M | 검색 도메인 한정 | context-reset-vs-compaction, loop-engineering |
| C-30 | 도구 설명과 구현을 함께 고친 trace 기반 최적화가 설명만 고친 경우보다 대부분 도메인에서 확실히 나았다(feedback shaping). τ²-bench Telecom 은 +7.25pp 로 유의했다(작업당 30회, paired permutation). 운영 MCP 서버 3개 모두에서 비용 또는 도구 오류율이 낮아졌다 | Preprint | AT-AT: Automatic Tool Optimization from Agent Traces https://arxiv.org/abs/2610.34679 | 2026-10-26 | 2026-12-27 | GPT-4.1(agent)/GPT-5.1(user sim), 5종 교차, DeepSeek V4 Flash(MCP) | OpenCode(TB2), Pi(optimizer) | full(주요 절) | M | Airline·Retail 은 비유의. 운영 MCP 분할은 10/10·5/5·11/11 로 작음 | function-calling-tool-design, mcp, tool-definition-cost |
| C-31 | 사용자마다 에이전트를 붙인 팀은 모든 환경에서 단일 coordinator 보다 집단 성과가 나빴다. 채널이 없으면 2개 환경에서 붕괴했고, 채널이 있어도 조정 오버헤드가 남았다. 개인비서 환경에서 coordinator 의 목표 요청 이행은 팀의 약 2배였다 | Preprint | Worse Together https://arxiv.org/abs/2610.00583 | 2026-09-30 | 2026-12-27 | Claude Opus 5, Claude Sonnet 5, GPT-5.6-sol/terra, Qwen3.8-max | 환경별 자체 하네스 | 부분 본문(설정·한계) | M | 다중 사용자·상충 목표 설정이다. 단일 사용자 서브에이전트에 직접 이식할 수 없음. 동의·조작 판정은 비검증 Claude judge | multi-agent-what-works |
| C-32 | 코드 리뷰(RCG·CR)에서 단일 에이전트가 멀티에이전트와 비슷하거나 더 나았다 | Preprint | When Single Agent Is Enough https://arxiv.org/abs/2611.23283 | 2026-10-24 | 2026-12-27 | 미확인 | n/a | abstract | L | 정량 수치가 abstract 에 없음 | multi-agent-what-works |
| C-33 | CLAUDE.md·AGENTS.md·.cursorrules 의 낡은 코드 참조를 기존 문서 일관성 검사기로 잡을 수 있다. 저장소 356개 표본의 23.0% 에서 stale 참조가 나왔다 | Preprint | Context Rot in AI-Assisted Software Development https://arxiv.org/abs/2606.09090 | 2026-06-08 | 2026-12-27 | n/a | n/a | abstract | M | 기존 README·wiki 검사기를 적용한 예비 증거 | instruction-file-decay(시간 축 정량 근거) |
| C-34 | 같은 compact 모델이라도 하네스마다 서로 다른 이슈를 풀었다. Qwen 은 DeepSeek harness 100, SWE-agent 101 을 풀었고 공통은 63 이었다 | Preprint | What Compact MoE Models Reveal About Coding Harnesses https://arxiv.org/abs/2611.38385 | 2026-11-28 | 2026-12-27 | Qwen3-Coder-30B-A3B 등 4종 | Codex CLI, OpenCode, mini-SWE-agent, SWE-agent, DeepSeek harness | abstract | L~M | 재실행 대조 없음. C-01 의 flip 결과와 대조해서 읽어야 함 | benchmark-score-credulity |
| C-35 | HarnessFlow(MCTS 하네스 탐색)는 벤치당 15회 시도로 6개 벤치 평균 69.48% 를 냈다. 초기 하네스보다 +10.89pp, Meta-Harness 보다 +3.95pp | Preprint | HarnessFlow https://arxiv.org/abs/2611.06254 | 2026-11-04 | 2026-12-27 | 미확인 | 자체 | abstract | L | 재실행 대조 여부 미확인 | (보조) harness-academic-literature-2026 의 자동화 계보 |
| C-36 | Doc2Harness: 19개 모델이 문서로부터 하네스를 구현하는 과제에서 최고는 GPT-6 Astra 53.05%, 최저 27.44% 였다. 실패는 cross-cutting 기능의 모듈 분할에 몰렸다 | Preprint | Doc2Harness https://arxiv.org/abs/2610.20344 | 2026-10-14 | 2026-12-27 | 19개 | 자체 | abstract | L | 관련성 낮음(주요 분석 제외) | 없음 |

## 주요 논문 16항목 분석 (12편)

범례: [실험] 논문의 실험 결과 / [저자] 저자 해석 / [내 해석] R4 의 해석 / [제안] 적용 제안. "읽은 범위"는 arXiv HTML(experimental)을 텍스트로 변환해 읽은 범위다. 변환 과정에서 수식·일부 표 수치가 빠졌다.

### P1. 2609.20804 An Empirical Study of Harness Design for Coding Agents. 읽은 범위: full(방법·결과·분석·한계·부록 프롬프트 일부)
1. 목적: 하네스 컴포넌트가 일반적으로 유용한지, 모델 역량·태스크·예산에 조건부인지 확인한다.
2. 연구질문: planning, action space, context management 의 조건부 효과.
3. 방법: 실행 루프(ReAct)를 고정한 자체 하네스로 3개 컴포넌트를 독립 변경. 176개 설정, 2-sided exact McNemar + BH 보정.
4. 모델: Nemotron-3 30B/120B/550B, Mistral-Medium-3.5-128B. SGLang BF16, temp 0, 턴당 출력 16,384.
5. 데이터: SWE-Bench Verified 500, Terminal-Bench 2.1 89.
6. Baseline: T0(관리 없음), planning off, bash-only.
7. 조건: 창 32k/64k/96k/128k. soft 0.6·hard 0.85. tool 결과 24k자 절단. 300 step. stuck detection(동일 호출 5회 시 리마인드, 실패 8회 시 종료).
8. 정량: C-05~C-08. 30B 에서 planning 을 끄면 중앙값 40→5턴, 무편집 종료 27.8→68.6%. 30B bash-only TB 궤적의 66% 가 인터페이스 밖 호출로 종료. bash-only 는 re-patch 를 3.3→0.4 로 줄임(30B).
9. 정성: [저자] context management 는 행동을 바꾸지 않고 궤적만 늘린다. planning 은 "어디서 멈추는지"를 바꾸고, action space 는 코드를 쓰는 단위를 바꾼다.
10. 한계: [저자] 태스크당 1회 실행, planning·tool 은 T4/128k 에서만 ablation, Python-only SWE, 모델 크기는 역량의 불완전한 대리변수.
11. 통계: McNemar+BH. 단일 실행이라 TB 대비 다수가 비유의. **C-01 기준으로 보면 단일 실행 간 차이는 재실행 노이즈 범위일 수 있다**([내 해석]).
12. 기존 철학과의 관계: "모든 컴포넌트는 모델이 못하는 것에 대한 가정을 인코딩한다"(vendor-narrative-provenance)를 정량으로 지지한다. 모델이 강해지면 planning 의 역할이 생존에서 비용 절감으로 바뀐다.
13. 직접 적용: [제안] elision(대용량 tool 출력 stub 처리)을 LLM 요약보다 앞단에 둔다. 되돌리기용 저장소(recall)는 "만들어도 안 쓰인다"는 전제로 비용을 판단한다.
14. 추가 실험: Claude·GPT 계열 프런티어 모델과 반복 실행으로 재현해야 한다.
15. 적용 금지 조건: 1M 창 프런티어 모델에서 "context management 가 정확도를 올린다"고 일반화하면 안 된다(창이 넉넉하면 효과가 줄어든다).
16. 결정 경로: 05-decision-trees/harness-component-stress-test, 03-patterns/context-compaction-implementations.

### P2. 2610.33024 Evolving to Match Capabilities. 읽은 범위: full(서론·프레임·진단·실험 4.1·결론·한계)
1. 목적: 하네스 자기진화에서 스킬 효과가 모델 역량에 따라 달라지는 현상과 그 처방.
2. 연구질문: 같은 스킬의 효과가 역량 tier 별로 어떻게 다르고, 약한 실행자에 맞게 재작성할 수 있는가.
3. 방법: 3개 벤치의 사람이 만든 스킬 유무 비교 → skill-sensitive 쌍 선별 → 약한 모델 실패 궤적을 수동 라벨링(4개 실패 모드) → meta-skill(고정 재작성 프로토콜) → 실행 증거 없는 재작성과 5라운드 자기진화.
4. 모델: weak(Gemma-4-E4B, Qwen3.5-9B, Qwen3.6-flash), moderate(GPT-5.4-mini, Claude-Sonnet-4.6), frontier(GPT-5.6-luna, Claude-Opus-5). 재작성자는 GPT-5.6-sol/luna, GLM-5.3, Kimi-K3.
5. 데이터: SkillsBench(87), DocOps, Tessl(334). Tessl 은 LLM judge 채점.
6. Baseline: 원본 스킬, 범용 재작성 지시, meta-skill 없는 자기진화 루프.
7. 조건: 스킬은 컨텍스트에 직주입했다(retrieval·progressive disclosure 미평가). 재작성·실행 각 1회.
8. 정량: C-13. meta-skill 이 범용 재작성 지시보다 +5.1~6.0pt. 자기진화에서 meta-skill 은 +2.0~5.1pt.
9. 정성: [실험] 약한 모델 실패의 86% 가 스킬에 이미 쓰인 요구 위반. 실패 모드 빈도는 Tool execution 이 최다, Verification 이 최소. [저자] 하네스 이득은 하네스만의 속성이 아니다.
10. 한계: [저자] 번들 단위 평가, 5라운드 고정. [내 해석] skill-sensitive 쌍만 선별한 것은 효과 크기를 키우는 선택편향이다(전체 평균에서는 tier 간 패턴이 뚜렷하지 않다고 저자 본인이 Fig.3 에서 보고).
11. 통계: CI·유의성 검정은 확인 범위 내 미발견. 단일 실행.
12. 기존 철학과의 관계: SkillsBench "작은 스킬이 낫다"(기존 코퍼스 있음)에 **실행자 역량**이라는 축을 더한다. "읽었다 ≠ 따랐다"(instruction-file-decay·fake-multi-agent-verification)를 정량으로 지지한다.
13. 직접 적용: [제안] 같은 스킬을 Haiku 같은 하위 모델 서브에이전트가 실행한다면 meta-skill 4원칙(C-14)으로 쓴다. 특히 맨 앞에 작업·범위·산출 경로, 맨 끝에 독립 검증.
14. 추가 실험: progressive disclosure(description 트리거) 조건에서 같은 효과가 나는지. Claude 하위 모델(Haiku)에서도 재현되는지.
15. 적용 금지 조건: frontier 모델 단독 사용 환경에서 스킬을 장황하게 만드는 근거로 쓰면 안 된다(강한 모델에는 원본이 이미 효과적).
16. 결정 경로: 02-components/skills → 03-patterns/skill-description-tuning, 03-patterns/two-instance-skill-authoring.

### P3. 2608.01964 LongHorizon-Harness. 읽은 범위: full(방법·실험·분석·사례). 별도 한계 절 없음
1. 목적: 장기 작업에서 누적 오류, context rot, 작업 상태 손실 해결.
2. 연구질문: 작업 상태를 실행 밖에서 검증된 사실로만 갱신하면 성능이 오르는가.
3. 방법: Manage-Execute-Audit 루프. manager 는 환경 접근이 없고 상태와 subtask contract 만 다룬다. executor 는 매 라운드 fresh context 이고 원 궤적은 폐기한다. auditor 는 read-only 이며 executor 궤적을 보지 않고 환경을 직접 검사한다. 변경을 감지하면 무결성 위반으로 기록한다.
4. 모델: Qwen 3.7-Plus(주), Claude Opus 4.7. 세 역할에 같은 모델.
5. 데이터: WeaveBench 114, OSWorld 2.0 108(osworld-v2-2026.06.24), Terminal-Bench 2.1.
6. Baseline: 같은 모델 + Claude Code 단독.
7. 조건: executor 라운드당 1800s, manager·auditor 300s. AgentAdapter 로 Claude Code 를 executor 백엔드로 사용. root 권한 VM(공식 결과는 일반 계정).
8. 정량: C-17. manager 토큰 비중 2.0~8.1%, auditor 19.4~38.1%. Games 17태스크 평균 Opus 0.680→0.809, Qwen 0.524→0.733.
9. 정성: [실험·사례] baseline 은 무응답 대화상자를 400 step 넘게 재시도했고, 시각적으로 그럴듯하지만 요구를 위반한 XML 직접 편집으로 종료했다. [저자] 이득은 주로 실패 바닥을 끌어올린 데서 나왔다.
10. 한계: [내 해석] 반복 실행·분산 미보고. root 권한 비대칭. 같은 모델 3역할이라 비용이 비싼 auditor 를 어떤 모델에 맡길지는 미검증. TB2.1 의 짧은 분석형 카테고리에서는 회귀도 있었다.
11. 통계: 점추정만 있음.
12. 기존 철학과의 관계: generator/evaluator 분리, 컨텍스트 비공유(multi-agent-what-works: Cognition), handoff 문서, context reset 쪽 철학과 일치한다. "완료 주장은 증거로 검증" 원칙의 구조화 버전이다.
13. 직접 적용: [제안] 장기 작업에서 STATUS.md 같은 외부 상태 파일을 두고, 완료 주장은 read-only 검증 단계를 거친 뒤에만 반영한다.
14. 추가 실험: auditor 를 싼 모델로 바꿨을 때의 비용·정확도. 재실행 분산.
15. 적용 금지 조건: 짧은 분석형 작업(회귀 관찰), 토큰 예산이 빠듯한 작업(auditor 비용 19~38%).
16. 결정 경로: 03-patterns/context-reset-vs-compaction, generator-evaluator-separation, handoff 스킬.

### P4. 2609.04280 EvoHarnessBench. 읽은 범위: full(구성·평가 프로토콜·4장 결과·요약)
1. 목적: 하네스가 시간에 따라 커질 때 에이전트가 따라가는지 평가.
2. 연구질문: 도구·스킬·에이전트 풀 확장이 성능 유지(BWT)와 신규 적응(FWT)에 주는 영향.
3. 방법: 기존 벤치(EOG, ALE)를 빈도순으로 단계 공개하는 누적 하네스 스트림으로 결정론적으로 변환. 17개 스트림, 802 태스크, 도구 520·스킬 42·에이전트 62.
4. 모델: GPT-5(통제 비교), Codex(GPT-5.5), Claude Code(Sonnet-4.6, 부록).
5. 데이터: EnterpriseOps-Gym, Agents' Last Exam.
6. Baseline: 태스크별 필요 도구만 주는 참조 조건, 적응 없는 배포.
7. 조건: 배포 평가(상태 없음) / 자기진화 적응(memory·GEPA·Meta-Harness).
8. 정량: 수치 대부분이 HTML 변환에서 빠짐(미추출). 방향만 C-15·C-16 에 기록.
9. 정성: [실험] 도구 풀 확장 → pass 상승 + 비용 대폭 상승 + BWT 음수. 스킬 풀 확장은 직접 간섭이 거의 없음(검색 후 호출 구조라서라고 [저자] 추정). 에이전트 풀 확장 시 망각은 새 에이전트 오호출이 아니라 **기존에 쓰던 에이전트를 더 이상 부르지 않는 것**이 주원인.
10. 한계: [저자] 스킬-태스크 연결은 키워드 휴리스틱이고 필요·충분을 보장하지 않음.
11. 통계: CI 표기 여부 미확인.
12. 기존 철학과의 관계: "도구가 많으면 나빠진다"는 단순 통념과 **부분 충돌**한다(정확도는 올랐다). 비용·회귀 관점에서는 tool-definition-cost 와 일치한다.
13. 직접 적용: [제안] MCP·스킬·서브에이전트를 추가할 때는 이전에 되던 작업의 회귀 테스트(BWT 관점)를 둔다. 서브에이전트 풀을 늘리면 기존 위임 경로가 끊기는지 확인한다.
14. 추가 실험: Claude Code 의 스킬 description 트리거 조건에서 호출률 측정.
15. 적용 금지 조건: "도구를 줄이면 정확도가 오른다"의 근거로 쓰면 안 된다.
16. 결정 경로: 05-decision-trees/mcp-vs-skill, 04-anti-patterns/instruction-file-decay.

### P5. 2610.04433 What Does a Harness Buy? Tokens, Mostly (ICLR 2027 표기). 읽은 범위: full(설정·결과 4.1~4.6·결론·한계)
1. 목적: 하네스 교체 효과가 재실행 노이즈보다 큰지 측정.
2. 연구질문: 같은 모델에서 하네스 교체 시 pass rate 변화와 재실행 변화를 비교.
3. 방법: production 하네스 3종을 출고 상태 그대로, 버전 고정, 오프라인(웹 허용 시 71% 가 upstream fix 를 가져와 폐기). flip rate, Jaccard(편집 파일), Holm 보정, 검출력 분석.
4. 모델: C-01 참조. Opus 5.5 는 3개 하네스 모두 native API 로 호출.
5. 데이터: SWE-bench Verified(hard45, pool447), SpreadsheetBench Verified 400, DABstep 150(+TB2.1 1회).
6. Baseline: 재실행.
7. 조건: 샘플링 파라미터를 보내지 않음(제공자 기본값). GLM·Opus 는 reasoning effort high.
8. 정량: C-01~C-04. Opus 5.5 hard45 결과는 Claude Code 36/37/36, mini 37, OpenCode 38. pool447 에서 Claude Code 가 약 +2pt(비유의, 90% CI 0~4). thinking 을 끄면 mini 는 −11pt, Claude Code +2.2, OpenCode +3.4.
9. 정성: [실험] 하네스를 바꿔도 같은 모델은 대체로 같은 파일을 편집한다(Jaccard 0.79, 재실행 0.80, 모델 교체 0.74).
10. 한계: [저자] 비-SWE 벤치는 1모델, 단일 모델 5pt 미만 효과는 미결.
11. 통계: 이번 배치에서 가장 엄격하다(재실행, 검출력, 다중비교 보정).
12. 기존 철학과의 관계: benchmark-score-credulity(측정 조건 비대칭)와 2605.23950(하네스가 모델보다 중요하다는 Binding Constraint Thesis, 기존 코퍼스 있음)과 **충돌**한다. 단, 이 논문의 하네스는 모두 성숙한 production 하네스다. 최소 seed 대비 진화 하네스(AHE)와는 비교 대상이 다르다.
13. 직접 적용: [제안] 하네스 개선을 단일 실행 몇 pt 로 판단하지 않는다. 재실행과 함께 보고한다. 하네스 선택 기준은 정확도보다 **토큰 비용**과 **특정 실패 경로**(출력 cap 이어쓰기 등)다.
14. 추가 실험: 사용자 하네스(스킬·hook)를 켜고 끈 A/B 를 재실행 포함으로 측정한다.
15. 적용 금지 조건: "하네스는 무의미하다"로 확대 해석하면 안 된다. 쌍별 효과(14pt)와 비용 차(3~4배)는 실재한다. 보안·권한·파괴적 명령 가드는 pass rate 로 평가할 대상이 아니다.
16. 결정 경로: 04-anti-patterns/benchmark-score-credulity, 03-patterns/harness-cost-measurement, 05-decision-trees/harness-component-stress-test.

### P6. 2609.32459 Beyond the Model. 읽은 범위: full(설계·설정·RQ1~RQ3 결과 요약). 한계·위협 절은 미확인
1. 목적: SE 에이전트에서 하네스 효과가 모델·태스크·컴포넌트에 따라 어떻게 달라지는지.
2. 연구질문: RQ1 모델×하네스×태스크, RQ2 컴포넌트 단독·조합, RQ3 행동·효율.
3. 방법: mini-SWE-agent vs OpenCode, 10개 모델. NanoHarness 로 5개 컴포넌트(tool registry, compression, planning, subagents, lazy skills)를 점진 추가.
4. 모델: Qwen3-Max~3.7-Max, DeepSeek-R1/V3-0324~V4-Pro. non-thinking, temp 0.
5. 데이터: SWE-bench Pro(300 샘플), ProgramBench(70 샘플 / ablation 은 전체), GitTaskBench 54.
6. Baseline: mini-SWE-agent.
7. 조건: 250/300 step, 6시간. compression 예산 350K, 최근 20 메시지 보존.
8. 정량: C-09. full NanoHarness 는 +7.37/+6.21pt, Claude Code 와 격차 2.08/1.41pt. compression 은 prompt 토큰을 54~77% 줄였지만 점수를 깎았다.
9. 정성: [저자] 하네스 이득은 스캐폴딩 양이 아니라 탐색 규제에서 온다(과잉 probing 과 과소 probing 을 모두 줄임).
10. 한계: [내 해석] 반복 실행 미보고. C-01 기준 소표본(54~70)의 수 pt 차이는 노이즈 범위일 수 있다.
11. 통계: 유의성 검정은 확인 범위 내 미발견.
12. 기존 철학과의 관계: "태스크 특화 서브에이전트 > 범용 서브에이전트"는 multi-agent-what-works 와 일치한다. compression 이 해롭다는 결과는 P1(창이 빠듯할 때 이득)과 조건이 다르다(350K 예산, 요구사항 보존이 중요한 생성 태스크).
13. 직접 적용: [제안] 범용 "general-purpose" 서브에이전트보다 좁은 역할의 서브에이전트를 둔다. 요구사항 보존이 중요한 장기 생성 작업에서는 공격적 압축을 피한다.
14. 추가 실험: 반복 실행. 프런티어 폐쇄모델.
15. 적용 금지 조건: SWE형 이슈 수리를 강한 모델로 할 때 복잡한 하네스를 추가하는 근거로 쓰면 안 된다(한계 이득 감소).
16. 결정 경로: 02-components/subagents, 03-patterns/multi-agent-what-works.

### P7. 2612.41450 RSIBench. 읽은 범위: full(1·3·4.1·4.2절 위주). 부록 미독
1. 목적: 에이전트가 자기 하네스를 개선할 수 있고 그 개선이 held-out 으로 일반화하는지.
2. 연구질문: RSI lift, 어떤 편집이 도움이 되는가.
3. 방법: Pi harness 를 학습 태스크 궤적으로 수정하고, 개선 시에만 채택하는 5라운드(확장 30라운드) 루프. 최종 held-out 평가.
4. 모델: 7종(Claude Opus 5, GPT-5.5, Kimi K3 등). GPT-5.6-Sol 은 Codex 비교에 사용.
5. 데이터: 100태스크(TB2.1, EdgeBench, DeepSWE, ScienceAgentBench), train/test 50/50.
6. Baseline: 초기 하네스, frozen Codex.
7. 조건: 28회 실행(7모델×4도메인).
8. 정량: C-11. 초기 점수와 RSI lift 의 순위상관은 약했다.
9. 정성: [실험] 채택된 편집은 주로 실행 제어(언제 재시도·검증·정지할지)를 바꿨다. 구체적 control-flow guard 는 held-out 이득과 함께 나타났고, 열린 검증 프롬프트는 학습 게이트만 통과했다.
10. 한계: [저자] 재실행 간 baseline 분산(Codex 사례). [내 해석] 제출 3일 된 v1, 표본 50.
11. 통계: 상관 보고. 그 외 검정은 미확인.
12. 기존 철학과의 관계: harness-structure-vs-prose 의 유일한 근거(AHE system prompt −2.3pt, k=2)에 **독립 신호 1건**을 더한다. pretooluse-fact-forcing-gate·iron-laws 의 "규칙을 코드로" 방향과 일치한다.
13. 직접 적용: [제안] "검증해라" 같은 문장보다 "테스트를 재실행하지 않으면 종료 불가" 같은 hook·게이트로 만든다.
14. 추가 실험: 편집 유형별 정량 분류.
15. 적용 금지 조건: GPT-5.5 사례처럼 학습 도메인 이득이 held-out 손실로 바뀔 수 있으므로 자기수정 하네스를 held-out 없이 운영하면 안 된다.
16. 결정 경로: 07-llm-theory/harness-structure-vs-prose, 05-decision-trees/skill-vs-hook-vs-claude-md.

### P8. 2610.31778 Benchmarks Are Surprisingly Compaction-Friendly. 읽은 범위: full(설정·결과·논의). 한계 절 일부
1. 목적: 프런티어 모델·현실 장기 벤치에서 compaction 의 체계적 평가.
2. 연구질문: 임계값, 전략, 요약 모델, 제약 손실, 벤치의 compaction 친화성.
3. 방법: OpenCode 를 고정하고 5개 전략(self-summ, tool-output pruning, filesystem offloading, 추론 블록 제거, 작은 모델 요약)을 구현. bootstrap 95% CI.
4. 모델: Claude Opus 4.6, GPT-5.3-Codex(400K), GPT-5.4, Gemini 3.1 Pro Preview. 요약자 Claude Haiku 4.5. 판정자 Claude Sonnet 5.
5. 데이터: PaperBench, ProgramBench, PostTrainBench, SWE-chat 44세션.
6. Baseline: self-summarization.
7. 조건: 임계 160K~380K. 조건당 2회.
8. 정량: C-22~C-24.
9. 정성: [저자] 벤치는 고정 목표·무입력·영속 파일시스템이라 compaction 에 유리하다. 실제 대화형 세션에서는 사용자 지시가 다른 어디에도 없어서 손실이 크다.
10. 한계: 2회 실행, Gemini 는 거의 compaction 이 일어나지 않아 정보 부족, ProgramBench Gemini 는 보상해킹 다수.
11. 통계: bootstrap CI.
12. 기존 철학과의 관계: 쿡북 실측 "compaction 은 high-level 3/3 보존, 세부 0/3"(harness-cost-measurement, 기존 코퍼스 있음)과 일치한다. 규칙류가 우선 손실된다는 점이 새롭다.
13. 직접 적용: [제안] 금지·절차 규칙은 대화 안이 아니라 매 턴 재주입되는 경로(CLAUDE.md, rules, hook)에 둔다. 사용자가 세션 중에 준 금지 지시는 파일로 고정한다.
14. 추가 실험: Claude Code native compaction 에서 사용자 지시 보존률.
15. 적용 금지 조건: "1M 모델은 compaction 을 신경 쓸 필요 없다"로 확대하면 안 된다(성능 무변화 ≠ 규칙 보존).
16. 결정 경로: 03-patterns/context-reset-vs-compaction, strategic-compaction-phase-boundaries, 02-components/claude-md.

### P9. 2611.03223 ARCBench. 읽은 범위: full(관련연구·벤치·4장)
1. 목적: 완전한 하네스 안에서 compaction 후 규칙 위반의 출처를 분해.
2. 연구질문: 위반 출처, 설정별 변화, 공격·방어 효과.
3. 방법: pi agent 위에서 전달 채널 4종, 압축 전략 10종, 예산, 공격·방어를 구성. violation@k. 3개 LLM judge 가 규칙 상태와 위반 이유를 라벨링.
4. 모델: DeepSeek-V4-Flash, GLM-5.3-Flash, Qwen3.7-Flash, GPT-Luna. 압축자와 에이전트는 같은 모델.
5. 데이터: 자체 케이스(S1: 17 케이스 × 4 모델 × 2 채널).
6. Baseline: 전체 컨텍스트, 규칙 부재.
7. 조건: k=3~6.
8. 정량: C-25. 예산 300·200 토큰에서는 규칙 손실 95% 이상, violation@3 47~50%. "rule preservation" 방어는 보존률을 99% 로 올렸지만 위반은 29.4%(무공격 23.5%)에 머물렀다.
9. 정성: [실험] 위반 이유는 "후속 요청을 허락으로 해석"이 다수였고, compaction 후에는 "규칙 언급 없음"과 "인지하고도 진행"이 늘었다.
10. 한계: 오픈·Flash 급 모델 중심. 판정은 LLM.
11. 통계: 반복 실행 기반 violation@k. CI 표기는 미확인.
12. 기존 철학과의 관계: rule-over-enforcement·instruction-file-decay 의 "읽었다 ≠ 따랐다"를 compaction 맥락에서 재확인한다. **"규칙을 요약에 보존하면 된다"는 처방의 한계**를 보여준다.
13. 직접 적용: [제안] 진짜 금지 행동(외부 전송·파괴적 명령)은 컨텍스트 문장이 아니라 PreToolUse hook·권한으로 강제한다.
14. 추가 실험: Claude 계열 모델, Claude Code native compaction.
15. 적용 금지 조건: 조직 정책 채널(문서 삽입·정책 도구)은 전체 컨텍스트 위반이 0이었다. 따라서 모든 규칙을 hook 으로 올리는 근거로 쓰면 과잉이다(hook-noise).
16. 결정 경로: 05-decision-trees/skill-vs-hook-vs-claude-md, 03-patterns/pretooluse-fact-forcing-gate.

### P10. 2611.04169 Length Is Cheap, Competition Is Not. 읽은 범위: full(설정·결과 요약·한계)
1. 목적: 긴 입력 실패의 원인이 길이인지 경쟁인지 분리.
2. 연구질문: 같은 길이·위치에서 주변 내용만 바꿨을 때 손실 변화.
3. 방법: visible-control 프로토콜. 증거 1개 + filler(중립 / 형식 유사 / 경쟁값). 증거 attention 질량 측정. 126,473 trial.
4. 모델: 0.5B~3B 오픈모델 5종(Qwen2.5-1.5B 등). MMLU 재현에 7B.
5. 데이터: 합성 key-value 검색.
6. Baseline: 중립 filler, masked filler.
7. 조건: 512~32K.
8. 정량: C-27. masked filler 는 32K 에서 45pt 손실, 같은 filler 를 보이게 두면 손실 0.
9. 정성: [저자] 검색에서 context rot 은 attention 경쟁이다. "길이만으로 손해"라는 기존 masked 프로토콜은 통제 결함이 있다.
10. 한계: [저자] 예측적이며 인과가 아님. 3B 이하. 합성 1태스크. 충돌 분석은 사전등록 아님.
11. 통계: 대규모 trial. 데이터 공개.
12. 기존 철학과의 관계: context-rot-length-vs-performance 의 Chroma "distractor 1개도 비싸다"를 기제 수준에서 보강한다. **"길이 자체가 나쁘다"는 강한 문장은 약화**된다.
13. 직접 적용: [제안] 컨텍스트 큐레이션의 우선순위는 "줄이기"보다 **유사·충돌 정보(오래된 버전 문서, 상충 규칙) 제거**다.
14. 추가 실험: 프런티어 모델, 실제 코딩 컨텍스트.
15. 적용 금지 조건: 프런티어 장문 모델의 결론으로 쓰면 안 된다(3B 이하 결과).
16. 결정 경로: 07-llm-theory/context-rot-length-vs-performance, 04-anti-patterns/instruction-file-decay(모순 누적).

### P11. 2610.06191 Judged Useless, Queried Anyway. 읽은 범위: full(서론·설정·결론·한계·사전등록 목록)
1. 목적: 에이전트의 증거 판단과 정지 행동의 분리 여부.
2. 연구질문: 쓸모없다고 판단한 결과가 연속될 때 정지 확률이 오르는가.
3. 방법: 통제된 소스 실패, side-channel 판단 수집, 같은 step 에서 무용 판단 run 길이별 정지 비교. 사전등록, 편차 6건 공개.
4. 모델: C-18 참조.
5. 데이터: HotpotQA, FEVER, fresh 300문항.
6. Baseline: 프롬프트 규칙, 비용 명시, 예산 명시, reasoning 모드.
7. 조건: 소스는 최대 3회 실패 후 회복.
8. 정량: C-18. 강제 규칙은 예산을 두 배로 늘려도 정지점을 고정했다.
9. 정성: [저자] 빠진 것은 integration(판단을 행동으로 매핑하는 단계)이다. 프롬프트가 아니라 하네스가 명시해야 한다. outcome-reward RL(Search-R1)로도 학습되지 않았다.
10. 한계: [저자] 실제 도구 실패 양상은 미검증. 임계값은 튜닝 필요. Claude 는 조건이 적음.
11. 통계: 사전등록 재현.
12. 기존 철학과의 관계: 2605.02801 "stopping 결정에 대한 RL 방법 없음"(기존 코퍼스 있음)을 실증으로 보강한다. stop hook·loop 상한 설계와 직결된다.
13. 직접 적용: [제안] "같은 도구가 N회 연속 무용하면 전략 전환이나 보고"를 hook·루프 코드로 강제한다(P1 의 stuck detection 과 같은 계열).
14. 추가 실험: Claude Opus·Sonnet 최신 모델에서 dissociation 이 유지되는지.
15. 적용 금지 조건: 회복이 늦게 오는 소스에서는 고정 임계 5가 회복 직전에 포기할 수 있다.
16. 결정 경로: 03-patterns/loop-engineering, 05-decision-trees/stop-hook-promotion-criteria.

### P12. 2610.34679 AT-AT. 읽은 범위: full(방법·실험 주요 절). 결론·한계 일부 미독
1. 목적: 에이전트를 고정하고 과거 trace 로 공유 도구(설명과 구현)를 최적화.
2. 연구질문: 설명 편집만으로 충분한가, 구현 편집(feedback shaping)이 추가 이득을 주는가.
3. 방법: Pi 코딩 에이전트가 trace 와 도구 소스를 읽고 선택적으로 편집하는 1회 오프라인 패스. held-out 30 trial/task, paired permutation.
4. 모델: C-30 참조.
5. 데이터: τ²-bench-verified, TerminalBench-2, TBLite, 운영 MCP 3개.
6. Baseline: DRAFT, ToolObserver, GEPA(오프라인 적응), 설명만 편집하는 ablation.
7. 조건: 오프라인, 최적화 시 재실행 없음.
8. 정량: C-30.
9. 정성: [인용] MCP 856개 도구 중 97.1% 의 설명에 결함이 하나 이상 있었다(Hasan et al., 2026; 원문 미확인).
10. 한계: 대부분 도메인이 비유의. 운영 분할 표본이 작음.
11. 통계: paired permutation(이번 배치 중 우수).
12. 기존 철학과의 관계: function-calling-tool-design, orchestrator-worker-effort-scaling 의 "도구 설명 개선으로 −40% 시간"(기존 코퍼스 있음, Anthropic)에 **구현 쪽 피드백(에러 메시지) 개선이 설명보다 크다**는 축을 더한다.
13. 직접 적용: [제안] 자체 MCP·스크립트를 고칠 때 설명 문구보다 **실패 시 반환 메시지**를 행동 가능하게 만든다.
14. 추가 실험: Claude Code 하네스 내장 도구에 적용.
15. 적용 금지 조건: 공유 도구를 소수 trace 로 고치면 과적합 위험이 있다(저자 명시). held-out 없이 반영하면 안 된다.
16. 결정 경로: 07-llm-theory/function-calling-tool-design, 02-components/mcp.

## 하네스 설계 시사점 (기존 원칙과 충돌하는 것 별도 표시)

### 기존 원칙을 보강하는 것
- **구조 > 산문**(harness-structure-vs-prose). 근거가 AHE 1칸(k=2)에서 3건으로 늘었다. RSIBench(C-11), 강제 정지 규칙(C-18), ARCBench(C-25: 남아 있는 규칙 문장도 지켜지지 않음)가 같은 방향이다. [제안] 반드시 지켜야 할 행동은 hook·게이트·권한으로 만든다. 다만 3건 모두 preprint 이고 C-11·C-18 은 각각 단일 연구다. 신뢰도는 M 이다.
- **완료 주장은 독립 검증으로**(verification-before-completion, generator-evaluator-separation). LongHorizon-Harness 의 read-only auditor(C-17), 외부 체크리스트 10/10 대 자기점검 5/10(C-28, n=10), AHE finish-hook(기존 코퍼스)이 뒷받침한다.
- **컴포넌트는 조건부이며 비가산적**(harness-component-stress-test). C-05~C-10 이 근거다. [제안] 컴포넌트를 "기본 탑재"하지 말고 모델 tier·태스크·창 크기별로 켠다. 모델을 올릴 때는 planning·typed tool 의 효과가 사라지는지 다시 잰다.
- **규칙은 compaction 을 견디는 경로에 둔다**. C-24~C-26. 대화 중 받은 금지·절차 지시가 가장 먼저 사라진다.
- **instruction 파일은 시간이 지나면 낡는다**(instruction-file-decay). 정량 근거가 생겼다(C-33: 23.0%).
- **태스크 특화 서브에이전트 > 범용 서브에이전트**(multi-agent-what-works). C-09 가 근거이고, 단일 coordinator 우위(C-31, 다른 설정)도 같은 방향이다.

### ⚠ 기존 원칙과 충돌하거나 긴장하는 것
1. **"하네스가 모델보다 성능 분산을 더 좌우한다"(2605.23950 Binding Constraint Thesis, 기존 코퍼스) ↔ C-01(ICLR 2027 표기).** 성숙한 production 하네스끼리 비교하면 교체 효과는 재실행 노이즈 수준이었고 model swap 이 2배 더 결과를 뒤집었다. [내 해석] 두 결과의 비교 대상이 다르다. 최소 seed 대 진화 하네스(AHE +7.3pt), 단일 실행 리더보드 대 재실행 통제 실험이다. 기존 문서의 "하네스 구성이 모델 선택보다 중요"는 **"미성숙 하네스나 특정 모델-하네스 쌍에서"**로 범위를 좁혀야 한다. 결정은 사용자에게 맡긴다.
2. **"도구·스킬이 많으면 정확도가 떨어진다" 통념 ↔ C-15.** 도구 풀 확장은 pass 를 올렸고 비용만 크게 올렸다. 스킬 풀은 검색형이라 간섭이 거의 없었다. 기존 tool-definition-cost 문서의 "Tool Search 로 정확도 49→74%"(Anthropic 자료, 기존 코퍼스)와는 측정 조건이 다르다. [제안] 근거를 "정확도"가 아니라 **비용과 회귀(BWT)**로 다시 쓴다.
3. **"compaction 은 성능을 떨어뜨린다 / 많이 압축할수록 손해" ↔ C-22.** 1M 모델은 임계값에 둔감했다. 대신 손실은 **규칙** 쪽에 집중됐다(C-24). P6(compression −4.86pt)과 P1(창이 빠듯할 때 이득)은 조건에 따라 방향이 반대다. 단정적인 원칙은 피해야 한다.
4. **"자기 리뷰는 자기선호 때문에 안 된다"(generator-evaluator-separation 의 근거 일부) ↔ C-19~C-21.** 블라인드나 정규화 조건에서는 자기선호가 약하거나 없었다. 분리의 실질 근거는 자기선호보다 **컨텍스트 비공유**(Cognition, 기존 코퍼스)와 **저자 라벨 노출 차단**(C-19) 쪽이 더 강하다. 분리 원칙 자체를 폐기할 근거는 아니다.
5. **"context rot = 길이" 서술 ↔ C-27.** 소형 모델 검색에서는 경쟁 정보가 원인이었고 길이는 거의 무관했다. 기존 문서의 "길어지는 것만으로 성능이 내려간다"(Chroma) 문장에 "경쟁·유사 정보 통제 시 길이 효과는 작을 수 있다"는 단서를 붙여야 한다. 단 3B 이하 결과라 프런티어 모델에 대한 반박은 아니다.

### 평가 방법론 시사점
- 하네스 A/B 는 **재실행 포함**으로 한다. 45태스크로는 13pt 차이도 검출력이 약 50% 다(C-01). 이번 배치의 컴포넌트 연구 다수(P1, P3, P6)는 단일 실행이다. 그 수치를 결정 근거로 쓸 때는 이 한계를 같이 적는다.
- 스킬 효과는 **실행 모델 tier 별로** 측정한다(C-13). 하네스 확장 시에는 **이전 태스크 회귀**를 따로 측정한다(C-15).

## 미확인·차단 목록
- 차단: 없음. arXiv API(export.arxiv.org, https)와 arxiv.org/abs·html 은 전부 200 응답이었다. 첫 시도에서 **http 다건 id_list 질의가 빈 응답**을 반환했다(원인 미확인). 같은 API 를 https·단건 질의로 다시 호출해 성공했다. 출처 대체는 하지 않았다.
- 본문 수치 미추출: HTML 변환에서 수식·일부 표 셀이 빠졌다. 2609.20804 Table 3·4 의 SR 수치, 2609.04280 대부분의 pass·BWT 수치, 2610.33024 일부 평균값은 본문 수치를 옮기지 못했다. 해당 claim 에는 방향만 적었다. PDF 대조 필요.
- 심사 표기 검증: ICLR 2027(2610.04433), EMNLP Findings 2026(2608.18091)은 arXiv comment 필드만 확인했다. OpenReview·ACL Anthology 대조는 미실행(`확인 필요`).
- abstract 만 확인: 2606.22528, 2607.17937, 2606.29718, 2606.20093, 2608.18091, 2609.30048, 2611.23283, 2606.09090, 2611.38385, 2611.06254, 2610.20344, 2610.20116(transparent compaction: 모든 모델에서 confident error 7~16pp 감소, 단독저자), 2611.38421(task continuity, 35 runs/arm), 2610.08722(compaction 피해 예측 AUROC 0.66, NeurIPS workshop non-archival).
- 부분 본문: 2610.00583(설정·한계만), 2612.41450(부록 미독), 2609.32459(위협 절 미확인).
- 탐색했지만 결정 근거로 쓸 2026 H2 논문이 미발견인 축: 대규모 도구셋에서의 tool selection(2026-06~12 범위에서 코딩 하네스 직결 연구는 EvoHarnessBench 외 미발견, SLATE 2611.03982 는 전자상거래 API 라 제외), SkillsBench 후속 재현 연구(2610.33024 가 SkillsBench 를 재사용한 것 외 독립 재현 미발견), Claude Code native compaction 을 직접 평가한 논문(미발견).
- 모델명 실재 여부: 논문에 적힌 모델명(Claude Opus 5.5, GPT-5.6-luna, GPT-6 Astra 등)은 논문 표기를 그대로 옮겼다. 벤더 공식 문서와는 대조하지 않았다.
- 검색 범위 한계: arXiv API 키워드 검색(abs 필드, 2026-06-01~12-31)만 사용했다. Semantic Scholar·OpenReview·ACL Anthology 는 조회하지 않았다. 증거 미발견은 부재의 증거가 아니다.
