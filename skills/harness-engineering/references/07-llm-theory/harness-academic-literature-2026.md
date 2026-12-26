---
name: harness-academic-literature-2026
topic: 하네스 설계에 직결되는 2026년 학술 문헌 지도 — 상반기 6편(초록)과 하반기 주요 12편(본문 요약), 근거 강도와 적용 금지 조건
category: 07-llm-theory
added: 2026-07-07
last_verified: 2026-12-27
volatility: experiment
source: arXiv 공식 API·abs·html (2026-07-07 초록 6편, 2026-12-27 R4 연구 12편 본문, V-R4 독립 검증) · evidence/harness-engineering-20261227/research/R4-academic.md
tags: [arxiv, academic, harness-ablation, skills, compaction, self-improvement, evaluation, 2026]
status: revised-2026-12-27
revision_note: 2026-12-27 R4 연구의 주요 논문 12편을 16항목 분석의 요약판으로 추가하고 문서를 "근거 강도 지도"로 재구성했다. V-R4 정정 2건(2610.04433 의 ICLR 2027 은 OpenReview 상 제출 상태, AHE 수정·회귀 예측 수치는 v1 부터 존재)과 과잉 일반화 4건의 한정어를 반영했다. 상반기 6편의 날짜 캐비앳 2건은 arXiv API 로 해소했다.
verification_note: 상반기 6편은 초록 수준이다. 하반기 12편은 R4 가 arXiv HTML 본문을 읽었고 V-R4 가 수치 15건을 원문 대조했다(confirmed 13, partially 2). HTML 변환에서 일부 표 수치가 빠졌다. 전부 preprint 로 다룬다. 학회 표기는 저자 comment 뿐이다.
---

# 하네스 학술 문헌 2026

## 핵심 한 줄
2026년 하반기 문헌의 공통 결론은 "하네스 컴포넌트의 이득은 모델·과업·예산 조건부이고 서로 더해지지 않으며, 성숙한 하네스끼리는 정확도보다 토큰 차이가 크다"이다. 반드시 지켜야 할 행동은 산문보다 구조(게이트·강제 정지·권한)가 전이된다는 신호도 3건으로 늘었다. 모두 preprint 이다.

## 읽는 법
- 근거 등급: 이 문서의 모든 논문은 preprint 다. 2610.04433 은 arXiv comment 에 "Accepted at ICLR 2027"이 있지만 OpenReview 공개 기록은 "ICLR 2027 Conference Submission"이다. 채택으로 인용하지 않는다 [V-R4 #2]. 2608.18091 의 EMNLP Findings 2026 도 comment 표기뿐이다.
- 결정 근거로는 2편 이상이 같은 방향을 가리키는 결론만 쓴다. 단일 실행 연구의 몇 pt 차이는 재실행 노이즈 범위일 수 있다(2610.04433 기준 45과업에서 13pt 차이도 검출력 약 50%).
- 벤치마크 결과를 실사용 성능으로 옮기지 않는다. 각 논문의 적용 금지 조건을 함께 본다.

## 하반기 주요 12편 요약 (R4 16항목 분석의 요약판)

| ID | 제목(약칭) | 무엇을 했나 | 핵심 결과 | 한계 | 적용 | 적용 금지 |
|---|---|---|---|---|---|---|
| 2610.04433 | What Does a Harness Buy? Tokens, Mostly | production 하네스 3종(Claude Code·mini-SWE-agent·OpenCode) × 7모델, 재실행·검출력·다중비교 보정 | 하네스 교체 flip 13% = 재실행 13%, 모델 교체 26%. 비용 차 10% 미만부터 3–4배, preamble 16.6k/7.0k/0.8k | SWE-bench 중심. "상한 2–5pt"는 12쌍 중 8쌍만 | 하네스 A/B 는 재실행 포함으로, 선택 기준은 토큰과 특정 실패 경로 | "하네스는 무의미"로 확대 금지. 쌍별 14pt 차와 비용 차는 실재. 보안 가드는 pass rate 평가 대상 아님 |
| 2609.20804 | Empirical Study of Harness Design | 자체 하네스로 planning·action space·context 관리를 176설정 독립 변경 | planning 은 30B 에서 생존 장치(끄면 40→5턴), 550B 에서 비용 절감. 규칙 기반 elision 후 LLM 요약이 최저비용. 되돌리기 recall 은 거의 미사용 | 과업당 1회, 프런티어 폐쇄모델 없음 | elision 을 요약보다 앞에. 모델 교체 시 planning·typed tool 재측정 | 1M 창 모델에서 "context 관리가 정확도를 올린다"로 일반화 금지 |
| 2609.32459 | Beyond the Model | NanoHarness 로 5개 컴포넌트 점진 추가, 10모델 | tool registry·과업 특화 서브에이전트가 안정적 이득, compression·범용 서브에이전트는 하락. 비가산적 | 반복 실행 미보고. 수치는 ProgramBench·2모델 한정 | 범용보다 좁은 역할의 서브에이전트 | 강한 모델의 SWE 수리에 복잡한 하네스를 더하는 근거로 금지 |
| 2610.33024 | Evolving to Match Capabilities | 같은 스킬을 역량 tier 별로 비교, meta-skill 재작성 | 강한 모델 +31.1pt, 약한 모델 −8.8pt. 약한 모델 실패 86%가 스킬에 적힌 요구 위반. 외부 재작성 +5.1–14.1, 자기진화 루프 +2.0–5.1 | skill-sensitive 쌍만 선별(선택편향), 1회 실행, progressive disclosure 미평가 | 하위 모델 실행 스킬은 작업·범위·산출 경로를 앞에, 독립 검증을 끝에 | 프런티어 단독 환경에서 스킬을 장황하게 만드는 근거로 금지 |
| 2608.01964 | LongHorizon-Harness | Manage-Execute-Audit, fresh-context executor + read-only auditor | Qwen 3.7-Plus WeaveBench 51.8→80.7%, Opus 4.7 OSWorld 부분집합 20.0→34.3% | 반복 실행 없음, root 권한 비대칭, auditor 가 토큰 19–38% | 장기 작업 상태를 외부 파일로, 완료는 read-only 검증 후 반영 | 짧은 분석형 작업(회귀 관찰), 빠듯한 토큰 예산 |
| 2609.04280 | EvoHarnessBench | 도구·스킬·에이전트 풀을 단계 확장하는 17개 스트림 | 넓히기만 해도 이전 과업 손실(harness-induced forgetting). 도구 확장은 pass 상승과 큰 비용 상승. 에이전트 확장 시 기존 에이전트를 안 부르는 것이 주원인 | 스킬-과업 연결은 키워드 휴리스틱, 수치 다수 미추출 | 부품 추가 시 이전 과업 회귀 테스트 | "도구를 줄이면 정확도가 오른다"의 근거로 금지 |
| 2612.41450 | RSIBench | 에이전트가 자기 하네스를 5라운드 개선, held-out 평가 | 전이된 편집은 재시도·테스트 재실행 강제 같은 control-flow guard. 열린 검증 프롬프트는 미전이. Opus 5 +8.33pp, GPT-5.5 +0.55pp(일부 도메인 −8.33) | 제출 직후 v1, held-out 50, 각 셀 1회 궤적 | "검증해라" 문장보다 게이트 | held-out 없는 자기 수정 하네스 운영 금지 |
| 2604.25850 | Agentic Harness Engineering (AHE) | 하네스 자동 진화, 컴포넌트별 교체 ablation | 자기 예측이 수정은 맞히고(precision 33.7%) 회귀는 못 봄(precision 11.8%). 이 수치는 v1(2026-04-28)부터 있다 [V-R4 #9] | k=2, CI 없음, 저자 스스로 고분산 | 회귀는 외부 평가로 | 세부는 [[harness-structure-vs-prose]] |
| 2610.31778 | Benchmarks Are Surprisingly Compaction-Friendly | OpenCode 고정, 5개 compaction 전략, 1M·400K 모델 | 1M 모델은 임계값에 둔감. 대신 금지·절차 지시가 기능 명세보다 약 6배 자주 탈락(보존률 81%는 판정자 의존) | 조건당 2회 | 금지·절차 규칙은 매 턴 재주입 경로에 | "1M 모델은 compaction 을 신경 쓸 필요 없다"로 확대 금지 |
| 2611.03223 | ARCBench | compaction 후 규칙 위반 출처 분해 | 규칙이 요약에 남아도 위반 21.1% 대 전체 컨텍스트 8.1%(2.6배). FIFO 류 압축은 규칙 손실 84.1% | 오픈·Flash 급 모델, LLM 판정 | 진짜 금지는 hook·권한으로 | 모든 규칙을 hook 으로 올리는 근거로 금지(정책 채널은 위반 0) |
| 2610.06191 | Judged Useless, Queried Anyway | 소스 실패를 통제한 검색 에이전트, 사전등록 재현 | 무용 판단 97–100%에도 정지하지 않음. 하네스가 강제한 "연속 5회" 규칙만 정지가 증거를 따름. Claude Sonnet 5 는 일부 조건에서 부분 예외 [V-R4 #12] | 시뮬레이션 실패, 임계 5는 튜닝값 | 정지 조건을 hook·루프 코드로 | 회복이 늦는 소스에 고정 임계 적용 금지 |
| 2610.34679 | AT-AT | trace 로 도구 설명과 구현을 함께 최적화 | 구현(오류 메시지) 편집이 설명 편집보다 대부분 나음. τ²-bench Telecom +7.25pp(유의) | 다수 도메인 비유의, 운영 표본 작음 | 도구는 실패 반환 메시지부터 고친다 | held-out 없이 소수 trace 로 공유 도구 수정 금지 |

자기선호·judge 관련 2608.18091·2606.20093·2609.30048 은 [[prompt-evaluation-methodology]], context rot 관련 2611.04169·2607.17937·2606.29718 은 [[context-rot-length-vs-performance]] 에 둔다.

## 기존 원칙과의 긴장
1. **Binding Constraint Thesis(아래 2605.23950) 대 2610.04433.** 앞의 것은 "하네스 구성이 모델 선택보다 성능 분산을 좌우한다"고 주장했고, 뒤의 것은 성숙한 production 하네스끼리는 교체 효과가 재실행 노이즈 수준이고 모델 교체가 2배 더 결과를 뒤집었다고 보고했다. 비교 대상이 다르다(미성숙 또는 진화 하네스 대 성숙 하네스, 단일 실행 리더보드 대 재실행 통제). 앞의 주장은 "미성숙 하네스나 특정 모델-하네스 쌍에서"로 범위를 좁혀 인용한다.
2. **"도구·스킬이 많으면 정확도가 떨어진다" 대 2609.04280.** 도구 풀 확장은 pass 를 올렸고 비용과 회귀를 키웠다. 근거를 정확도가 아니라 비용과 회귀로 다시 쓴다.
3. **compaction 방향.** 2609.32459 는 compression 이 해롭다고, 2609.20804 는 창이 빠듯할 때 이득이라고 보고했다. 조건이 다르므로 단정적 원칙을 두지 않는다.

## 상반기 6편 (초록 수준, 2026-07-07 확인)
1. **SkillsBench (2602.12670)** — 87과업, curated Skills 가 평균 통과율을 33.9%에서 50.5%로 올렸고(+16.6pp), "Focused Skills with at most three modules outperform larger or exhaustive bundles". 작은 스킬이 낫다는 벤치 근거. 2610.33024 는 여기에 실행 모델 역량이라는 축을 더한다.
2. **Stop Comparing LLM Agents Without Disclosing the Harness (2605.23950, 2026-05-07)** — Binding Constraint Thesis. "performance variance is governed more by harness configuration than by model choice". 위 긴장 1의 범위 한정을 붙여 쓴다.
3. **Bayesian-Agent (2606.08348, 2026-06-06)** — 스킬을 "frozen 모델이 특정 조건에서 성공할지에 대한 가설"로 보고 검증된 궤적으로 patch, split, compress, retire, explore 를 고른다. 결론은 "uncalibrated prompt accumulation"이 아니라 증거 기반 최적화. [[self-evolving-harness]] 의 스킬 정리 프레임.
4. **RL for LLM-based MAS through Orchestration Traces (2605.02801, 단독 저자)** — 오케스트레이션 하위 결정 5종(언제 spawn, 누구에게 위임, 어떻게 소통, 어떻게 집계, 언제 멈출지). "no explicit RL training method for the stopping decision". 2610.06191 이 정지 결정의 실증을 보강한다.
5. **Harnessing Agent Skills: Reference Architecture (2606.20631, 2026-05-29)** — skill-in-use 10개 패턴과 4계층(Supply Chain, Mediation, Execution Control, Evidence & Feedback). 스킬 공급망·트리거·권한·로깅의 공용 어휘.
6. **The Last Harness You'll Ever Build (2604.21003)** — Worker·Evaluator·Evolution 3자 루프로 하네스 자동 최적화. 방향 감각용.

날짜 캐비앳 해소: 2605.23950 과 2606.20631 은 ID 의 연월과 제출일이 어긋나 보였으나 arXiv API 의 published 값(각각 2026-05-07, 2026-05-29)이 정본이다(2026-12-27 API 조회).

## 적용하지 말아야 할 조건
- preprint 수치를 확정 사실이나 임계값 법칙으로 인용하지 않는다.
- 2610.04433 을 "ICLR 2027 채택 논문"으로 인용하지 않는다.
- 3B 이하 모델·합성 과업 결과를 프런티어 모델 결론으로 쓰지 않는다.
- 단일 실행 연구(2609.20804, 2608.01964, 2609.32459)의 수치를 쓸 때는 그 한계를 함께 적는다.

## 관련 자료
- [[harness-structure-vs-prose]] — 구조 대 산문 근거와 AHE ablation 세부
- [[prompt-evaluation-methodology]] — judge 편향과 자기선호 재검토
- [[context-rot-length-vs-performance]] — 길이 대 경쟁, compaction 과 규칙 손실
- [[self-evolving-harness]] — RSIBench·AHE·Bayesian-Agent 를 쓰는 결정 hub
- [[cost-performance]] — 2610.04433 의 비용 측면
- [[harness-lightening-and-removal]] — 컴포넌트 조건부성을 경량화 판단에
- [[benchmark-score-credulity]] — 벤치 수치를 읽는 법
- [[research-methodology]] — 근거 분류와 상충 결과 다루기

## 출처
- arXiv 2610.04433, 2609.20804, 2609.32459, 2610.33024, 2608.01964, 2609.04280, 2612.41450, 2604.25850, 2610.31778, 2611.03223, 2610.06191, 2610.34679 (https://arxiv.org/abs/<id>, 2026-12-27 확인)
- arXiv 2602.12670, 2605.23950, 2606.08348, 2605.02801, 2606.20631, 2604.21003 (초록, 2026-07-07 확인. 날짜는 2026-12-27 API 재조회)
- OpenReview 공개 검색 API (2610.04433 venue 확인, V-R4)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R4-academic.md, V-R4.md
