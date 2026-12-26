---
name: harness-structure-vs-prose
topic: 하네스의 이득은 산문이 아니라 구조에서 온다 — 근거 3편(AHE·RSIBench·강제 정지)과 반례 조건, 2026 하반기 학술 문헌 선별(기각 목록 포함)
category: 07-llm-theory
added: 2026-08-25
last_verified: 2026-12-27
volatility: experiment
source: arXiv 공식 API(export.arxiv.org) 16편 메타데이터·초록 전수 조회(2026-08-25) + AHE 본문(2026-08-26) + R4 연구의 RSIBench·2610.06191·ARCBench·2609.32459 본문 요약과 V-R4 검증(2026-12-27)
tags: [academic, ablation, tools, memory, scaffolding, control-flow-guard, enforcement, 2026]
status: revised-2026-12-27
revision_note: 2026-12-27 "구조 > 산문"의 근거를 AHE 1칸(k=2)에서 독립 연구 3건으로 확장한 절을 추가했다(RSIBench C-11, 2610.06191 C-18, ARCBench C-25). 비가산성의 독립 재현(2609.32459)과 반례 조건(정책 채널은 전체 컨텍스트 위반 0)도 적었다. 기존 본문은 유지했다.
verification_note: 2026-08 배치 16편은 초록 수준, AHE 는 본문 확인. 2026-12 추가 3건은 R4 가 본문을 읽고 V-R4 가 수치를 원문 대조했다. 전부 preprint 다. C-18 은 Claude Sonnet 5 의 부분 예외가 있다.
---

# 하네스 구조 vs 산문 (structure over prose)

## 핵심 한 줄
"하네스를 개선한다"가 프롬프트·문서를 다듬는 일을 뜻한다면 근거가 약하다. 이득을 분해 측정한 연구는 이득을 툴·미들웨어·장기 메모리에 국소화했고, 자기 개선 하네스에서 held-out 으로 전이된 것도 재시도·재실행·정지를 강제하는 구조였다. 근거는 독립 preprint 3건으로 늘었지만 각각 단일 연구다.

## 2026-12 보강: 근거 3편으로 확장
이전까지 이 문서 제목의 실질 근거는 아래 AHE 의 "system prompt only −2.3pp, k=2, CI 없음" 한 칸이었다. 2026 하반기에 독립 연구 3건이 같은 방향을 가리켰다 [R4 연구, V-R4 대조].

| 연구 | 설정 | 결과 | 한계 |
|---|---|---|---|
| RSIBench, arXiv 2612.41450 | 에이전트가 자기 하네스를 5라운드 고치고 held-out 50과업으로 평가 | held-out 으로 전이된 편집은 "재시도·테스트 재실행을 강제하는 control-flow guard"였다. 열린 검증 프롬프트는 학습 게이트만 통과하고 전이되지 않았다 | 제출 직후 v1, 편집 유형 분석은 정성적, 각 셀은 탐색 궤적 1회 |
| Judged Useless, Queried Anyway, arXiv 2610.06191 | 소스 실패를 통제한 검색 에이전트, 프롬프트 규칙·비용·예산 문구와 하네스 강제 규칙 비교, 300문항 사전등록 재현 | 프롬프트 규칙은 정지 시점만 옮겼다. 결과를 97–100% 무용하다고 판단하면서도 멈추지 않았고, 하네스가 강제한 "연속 5회 무용이면 답하라"에서만 정지가 증거를 따랐다 | 시뮬레이션된 실패, 임계 5는 튜닝값, Claude Sonnet 5 는 일부 조건에서 부분 예외 |
| ARCBench, arXiv 2611.03223 | compaction 뒤 규칙 위반의 출처 분해 | 규칙이 요약에 남아 있어도 위반이 21.1%로 전체 컨텍스트(8.1%)의 2.6배였다. 규칙 문장의 존재가 준수를 보장하지 않는다 | 오픈·Flash 급 모델, LLM 판정 |

보조 근거: 2609.32459 의 NanoHarness 에서도 전체 조합 이득이 개별 이득의 합보다 작았다. AHE 의 비가산성을 독립 연구가 한 번 재현한 셈이다(반복 실행 미보고).

반례 조건: ARCBench 에서 조직 정책 채널(문서 삽입, 정책 도구)은 전체 컨텍스트에서 위반이 0이었다. "모든 규칙을 hook 으로"는 이 문서가 지지하는 결론이 아니다. 지지하는 것은 "되돌릴 수 없거나 반드시 지켜야 할 행동은 게이트·강제 정지·권한으로"까지다. 배치 기준은 [[enforcement-placement-and-promotion]], 경량화는 [[harness-lightening-and-removal]].

> ⚠️ **전제**: 아래 16편 중 **피어리뷰 통과가 시사되는 것은 단 1편**(2509.00072, comments 필드에 `ACL 2026`)이다. 2605.05716은 `under review`, 2608.00009는 저널 `submitted`, **나머지 12편은 venue 정보 없음**(거절의 증거는 아니다). 전부 **초록 수준 확인이며 본문은 읽지 않았다.**

---

## ★ 최우선 — arXiv 2604.25850 "Agentic Harness Engineering"

(2026-04-28, 프리프린트, venue 표기 없음)

관측 기반으로 하네스를 **자동 진화**시킨 연구. 10회 반복으로
- **Terminal-Bench 2 pass@1 69.7% → 77.0%** — 사람이 설계한 Codex-CLI(71.9%)를 상회
- SWE-bench-verified 로 **재진화 없이 전이**
- seed 대비 **토큰 12% 절감**, 타 모델 계열 3종에 **+5.1~+10.1pp**

### 이 문서의 근거가 되는 문장 (초록 verbatim)
> *"Ablations localize the gain to **tools, middleware, and long-term memory rather than the system prompt**, suggesting **factual harness structure transfers while prose-level strategy does not**."*

⇒ **함의 셋**
1. **산문 튜닝(시스템 프롬프트·CLAUDE.md 문구 다듬기)의 기대 이득이 구조 변경보다 낮다.** 이 코퍼스가 [[../04-anti-patterns/description-bloat]]·[[../03-patterns/skill-description-tuning]]에서 다뤄온 축은 여전히 유효하되, **그것만으로는 큰 이득이 안 난다**는 방향 신호다
2. **"사실적 구조는 전이되고 산문 전략은 전이되지 않는다"** — 다른 모델·다른 태스크로 옮겨도 살아남는 것은 툴 정의와 미들웨어다. [[../04-anti-patterns/vendor-narrative-provenance]]의 *"모든 부품은 모델이 못하는 것에 대한 가정을 인코딩한다"* 와 결이 같다: **가정이 구조에 박혀 있으면 이식되고, 문장에 박혀 있으면 안 된다**
3. 벤더의 **"시스템 프롬프트 80% 삭제해도 손실 없음"** 주장과 **모순되지 않는다** — 오히려 같은 방향이다. 단 벤더는 "그러니 줄여라"로, 이 논문은 "그러니 **다른 데(툴·미들웨어·메모리)에 투자하라**"로 간다. **후자가 실행 가능한 처방이다**

### ★ 본문 확인으로 드러난 실제 ablation 수치 (2026-08-26)

Table 3 — `NexAU0` seed 에서 **한 컴포넌트만** 진화본으로 교체하고 나머지는 seed 기본값으로 두는 방식. 89-task Terminal-Bench 2 전체 기준:

| 교체한 컴포넌트 | Δ |
|---|---|
| **long-term memory only** | **+5.6 pp** |
| **tools only** | **+3.3 pp** |
| **middleware only** | **+2.2 pp** |
| **system prompt only** | **−2.3 pp** |
| Full AHE | **+7.3 pp** |

**세 양수 항의 합(+11.1pp)이 Full(+7.3pp)을 초과한다** — 저자들이 *"non-additive"* 상호작용이 총이득을 *"cap"* 한다고 명시. **컴포넌트를 더할수록 이득이 선형으로 쌓이지 않는다**는 뜻이며, 2605.05716의 "더한다고 나아지지 않는다"와 같은 방향이다.

**`middleware` 의 정의**(Appendix B.2) — *"hooks into agent loop pipelining"*, 실행 수준에서 **가로채고 변형**하는 것. 구체적으로 AHE 가 진화시킨 middleware 는 **"finish-hook that forces one evaluator-isomorphic closure check"** 다.
> ⇒ **이건 사용자가 이미 갖고 있는 물건이다.** `verification-before-completion` 룰과 Stop hook 체크리스트가 정확히 **"끝내기 전에 한 번 닫혔는지 확인시키는 finish-hook"** 이다. 논문이 자동 탐색으로 도달한 지점에 이 하네스가 이미 있다는 뜻 — **그 자리를 없애지 말 것**의 근거로 쓸 수 있다.

### ⚠️ 그러나 근거 강도는 약하다 (본문 확인 후 하향)
- **pass@1 이 태스크당 k=2 rollout 평균**이고 **신뢰구간·분산을 보고하지 않는다.** 점추정과 iteration 간 비교뿐이다
- 저자 스스로 *"a promising but **high-variance** setting"* 이라 쓰고, AHE 가 적응 표면을 넓혀 ***"additional opportunities for benchmark-specific tuning"*** 을 만든다고 인정한다 — **벤치마크 과적합 가능성을 저자가 먼저 말한 것**
- 평가가 `terminal-bench-long-time` 중심이라 **다른 환경으로의 일반화가 불확실**하다고 명시. 거버넌스 장치는 *"incomplete"*
- **⇒ "산문은 전이되지 않는다"의 실질 근거는 「system prompt only = −2.3pp, k=2, CI 없음」 한 칸이다.** 방향 신호로는 쓰되 **확정 사실로 인용하지 말 것.** 이 문서의 제목이 주장하는 바를 **이 문단이 스스로 제한한다.** (2026-12-27 추가: 이후 독립 근거 3건이 생겼다. 위 "2026-12 보강" 절을 본다. 각각 단일 preprint 라는 제한은 그대로다.)

---

## 컴포넌트를 더하는 게 항상 낫지 않다 — arXiv 2605.05716
"More Is Not Always Better: Cross-Component Interference in LLM Agent Scaffolding" (2026-05-07, `preprint, under review`, 10쪽, 단독저자)

planning·tools·memory·reflection·retrieval을 **요인설계**로 조합. *"a single-tool agent surpasses All-In by 32%"*. 태스크별 최적 컴포넌트 수가 달라 **"task-specific subset selection"** 이 기본값을 대체해야 한다고 주장.

> **규모 한계가 크다** — HotpotQA·GSM8K **2개 벤치뿐**이고 **코딩 에이전트가 아니며** 장기 태스크도 아니다. 10쪽 단독저자 미심사. **"32%"를 결정 근거로 쓰지 말 것. 방향 감각까지만.**
⇒ 그럼에도 값어치가 있는 이유: [[harness-academic-literature-2026]]의 **SkillsBench "모듈 3개 이하 우세"** 와 **독립적으로 같은 방향**을 가리킨다. 두 개의 약한 신호가 같은 쪽을 가리키는 것은 하나보다 낫다.

## 코딩 에이전트 아키텍처 taxonomy — arXiv 2604.03515
"Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures" (v2, 2026-04-03, 단독저자)

오픈소스 코딩 에이전트 **13개의 소스코드**를 12차원으로 분석. **루프 프리미티브 5종** — ReAct / generate-test-repair / plan-execute / multi-attempt retry / tree search. **툴 개수는 0~37로 편차가 크고**, *"11 of 13 agents compose multiple primitives rather than relying on a single control structure"*.

⇒ **성능 실험이 없는 순수 서술적 taxonomy**다. 그래서 "무엇이 낫다"는 근거로는 못 쓰고, **자기 하네스의 루프가 어느 프리미티브인지 이름 붙이는 용도**로 쓴다. [[../03-patterns/loop-engineering]]·[[../03-patterns/context-compaction-implementations]]와 짝.

## 에이전트 메모리 — 규모 있는 것만

- **arXiv 2606.24775** "Are We Ready For An Agent-Native Memory System?" (2026-06-23) — 메모리를 **표현/저장·추출·검색과 라우팅·유지보수 4모듈**로 분해, **12개 시스템 + 베이스라인 2종 × 5 워크로드 × 11 데이터셋**. *"no single architecture dominates"*, 효과는 **메모리 구조가 워크로드 병목과 맞는지**에 달렸고 **"localized maintenance is more cost-efficient than global reorganization"**. **이번 배치 중 평가 규모 최대.**
- **arXiv 2607.16848** "Beyond Memory Leaderboards" (2026-07-18, 40쪽) — 메모리 벤치 순위가 **프로토콜(ingestion granularity·raw-text 보존·retrieval budget·modality·rubric·judge) 없이는 해석 불가**. 대표 수치: PAIM에서 Graphiti가 압승하지만 **쿼리당 260만 문자**를 검색하며, ***"after controlling for retrieval budget the lead disappears"***.
  ⇒ [[../04-anti-patterns/benchmark-score-credulity]]의 **"조건을 붙이지 않은 순위는 무의미"** 를 메모리 영역에서 재확인한 사례. **단 벤치 표본이 질문 66개·98개로 매우 작고, 저자들이 자기 시스템(Theoria)을 비교군에 함께 넣었다 — 자기선호 가능성으로 confidence 하향.**
- **arXiv 2606.15903** "Control-Plane Placement Shapes Forgetting" (v2, 2026-06-14, 25쪽, 단독저자) — **"운영 실패는 recall 실패가 아니라 forgetting 실패가 다수인데 기존 벤치는 recall만 잰다"**. 제어 평면 위치에 따른 3레짐: 결정적 primitive는 canonicalization 실패(식별자 난독화 5%·교차언어 0%), inscribe-time LLM은 canonicalization 100%지만 **의도 인지 삭제 0%**, **mutation-time hook이 의도 인지 삭제 78~85%·전체 91.7~93.2%**(런당 $0.17, 케이스당 2.3초 vs 결정적 64~191ms).
  > ⚠️ **이해상충 주의** — 벤치(ForgetEval)와 어댑터 모두 **저자 자신이 만들었고 자기 제안 시스템(lethe) 저장소에 공개**돼 있다. [[../04-anti-patterns/vendor-narrative-provenance]] §5에서 **이미 「벤더 자체 벤치」 사례로 기록한 그 계열**이다. 완화 근거로 어노테이터 10인 **Fleiss κ=0.958**, 외부 4인 블라인드 작성 77케이스 서브셋 복제를 제시한다. **수치를 쓰려면 이 조건을 반드시 함께 적을 것.**
  > 규모 표기 불일치 미해결 — 초록 문면은 총 1,385 케이스인데 보고서들이 "385 적대 세트" / "템플릿 1000 + 적대 385"로 갈렸다. **확인 필요.**
- **arXiv 2606.18829** "GateMem" (2026-06-17, 24쪽) — 다중 주체 공유 메모리에서 utility·접근통제·삭제 후 능동적 망각을 함께 평가. ***"no method simultaneously achieves strong utility, robust access control, and reliable forgetting"***.

## 오염 판별 기준 (별도 문서로)
**arXiv 2509.00072 "Test of Time"** — **16편 중 유일하게 `ACL 2026` 표기.** 내용과 함의는 [[../04-anti-patterns/benchmark-score-credulity]] "기준 3의 한계" 절에 기록했다.
> 초록 마지막 문장의 해석 주의 — *"post-cutoff performance decay is a **sensitive** contamination signal"* 의 `sensitive`가 "유효하고 민감한 신호"인지 "구성 방식에 취약한 신호"인지 문면만으로는 모호하다. 앞 문장이 *"highly sensitive to how benchmark questions are constructed"* 이고 결론이 *"motivating more robust contamination probes"* 이므로 **후자로 읽는 것이 정합적**이나, **본문 확인 전까지는 이 해석에 단서를 달 것.**

---

## ⛔ 기각 목록 — 조회했으나 코퍼스에 넣지 않은 것 (기각 사유 포함)

이 라운드의 값어치 절반은 **무엇을 버렸는지**에 있다.

| 논문 | 기각 사유 |
|---|---|
| **2608.00009 AgentMemBench** | 단일 **7B 4bit** 모델·491 문항, **절대 F1 0.156** 으로 신호가 사실상 없음. 저널 `submitted` 상태. 게다가 대표 수치가 보고서(EKV Recall@5 0.573·17배)와 arXiv 초록(0.792·약 5배)에서 **어긋난다** |
| **2606.08151 CICL / Decision-Aware Memory Cards** | SWE-bench Verified **50 인스턴스** — 규모 미달 |
| **2607.01935 A-TMA** | LoCoMo temporal F1 **0.0295 → 0.1705** — **양쪽 다 바닥값**이라 개선 배수가 의미 없음 |
| **2606.13643 Recursive Agent Harnesses** | 단일 **합성** 벤치 **199 샘플** |
| **2606.29788 MemLeak · 2605.18421 EvoMemBench · 2606.12882 HarnessBridge** | "메모리 벤치마크 하나 더" 수준 — 코퍼스의 결정에 쓸 축을 추가하지 못함 |

**기각 원칙**: ⓐ 절대 성능이 바닥이면 **상대 개선 배수는 의미 없다** ⓑ 인스턴스 수십 개짜리 평가는 **방향 감각조차 못 준다** ⓒ 벤치마크를 하나 더 만든 것 자체는 **결정 근거가 아니다**.

## 관련 자료
- [[harness-academic-literature-2026]] — 학술 문헌 지도. SkillsBench "모듈 ≤3"과 2605.05716이 같은 방향, RSIBench 등 12편 요약
- [[enforcement-placement-and-promotion]] — 구조로 옮길 규칙을 고르는 기준
- [[self-evolving-harness]] — 자기 개선 루프에서 구조 편집만 전이된다는 결과의 쓰임
- [[../04-anti-patterns/benchmark-score-credulity]] — 2509.00072·2607.16848의 함의
- [[../03-patterns/harness-cost-measurement]] — "구조에 투자하라"의 비용 측
- [[../03-patterns/context-compaction-implementations]] — 미들웨어 구조의 실제 구현
- [[../04-anti-patterns/vendor-narrative-provenance]] — 자체 벤치 이해상충

## 출처
- `http://export.arxiv.org/api/query?id_list=...` (arXiv 공식 API, 2026-08-25 조회) — 16편 전수
- 초록 verbatim 인용은 2604.25850 · 2509.00072 · 2607.16848 · 2606.18829 · 2604.03515
- arXiv 2612.41450, 2610.06191, 2611.03223, 2609.32459 (R4 연구 본문 요약, V-R4 대조, 2026-12-27)
- work-history 2026-08-25.md
