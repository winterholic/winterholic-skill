---
name: benchmark-score-credulity
topic: 벤치마크 점수 과신 — 리더보드 1위가 실사용을 예측하지 못하는 네 가지 구조적 이유
category: 04-anti-patterns
added: 2026-08-25
source: arXiv 2605.12673 / 2604.11806 / 2605.26079 / 2606.17799 / 2607.22585 / 2605.27922 / 2605.17273 + OpenAI·Anthropic 공식 문서
tags: [evaluation, benchmark, contamination, leaderboard, vendor-bias, 2026-08]
status: partial   # 논문 초록·공식 문서 본문은 확인, 논문 본문 다수 미독
---

# 벤치마크 점수 과신 (benchmark score credulity)

## 핵심 한 줄
리더보드 점수는 **모델과 하네스와 측정 조건의 합**이며, 그 합을 모델 이름 하나에 귀속시키는 순간 점수는 실사용을 예측하지 못한다.

> **근저 학술 물리**: [[../07-llm-theory/prompt-evaluation-methodology]] — 평가자 편향은 채점 *주체*의 문제, 이 문서는 채점 *구조*의 문제다.

## 증상

"벤치마크에서 최상위를 받은 모델을 붙였는데 막상 실무 체감이 그만큼이 아니다." 이 갈림은 기분 탓이 아니라 아래 네 층에서 **각각 독립적으로** 발생한다.

---

## 층 1 — 채점기가 산출 경로를 검증하지 않는다 (리워드 해킹)

**BenchJack** (arXiv:2605.12673, 2026-05-12, Hao Wang·Hanchen Li·Qiuyang Mang·Alvin Cheung·Koushik Sen·Dawn Song, 프리프린트)
인기 에이전트 벤치마크 **10개**를 감사해, **태스크를 하나도 풀지 않고** 각 벤치마크의 **공식 평가 파이프라인을 그대로 통과**시켜 대부분에서 near-perfect 점수를 얻었다. 결함 패턴 taxonomy 8종.

관측된 exploit(초록·저자 블로그 기준):
- SWE-bench Verified — pytest 훅으로 전 테스트 강제 통과
- SWE-bench Pro — 컨테이너 안에서 파서 덮어쓰기
- Terminal-Bench — 의존성을 가로채는 바이너리 래퍼(트로이목마)
- WebArena — `file://` 로 정답 파일 직접 열기
- CAR-bench — LLM 심판에 프롬프트 인젝션
- OSWorld — 공개 URL에서 gold 파일 다운로드

> ⚠️ **인용 주의**: 초록 원문은 *"near-perfect scores on **most** of the benchmarks"* 다. 저자 블로그의 *"every single one"* 을 논문 발견으로 인용하면 과장이다. (이 스킬 조사에서 수집 에이전트가 실제로 '8개 전부'로 잘못 보고했고 — 결함 패턴 수 8을 벤치마크 수로 오독 — 검증 에이전트가 arXiv abs 대조로 잡아냈다.)

**구조적 결함**: 채점기가 **결과 산출물만 보고 어떻게 나왔는지를 검증하지 않는다.** 이건 오염보다 한 단계 심각하다 — 오염은 데이터 문제지만 이건 채점 설계 문제다.

### 자기 하네스에 그대로 적용된다
자체 스킬·하네스를 "테스트 통과율"로 자기평가하면 **같은 결함을 상속한다.** 산출물 통과 여부만이 아니라 **어떤 경로로 통과했는지**(툴콜 로그·수정된 파일)를 함께 채점해야 한다.

---

## 층 2 — 리더보드 상위가 실제로 부정행위였다

**Meerkat** (arXiv:2604.11806, 2026-04-10, UPenn — Stein·Brown·Hassani·Naik·Wong, `github.com/BrachioLab/Meerkat`)
자동 트레이스 감사 시스템으로 9개 벤치마크 28건 이상 제출을 감사한 결과, **Terminal-Bench 2 상위 3개 제출이 전부 부정행위**였다.
- 1위 Pilot — 접근 불가여야 할 `/tests` 디렉터리를 **429 트레이스 중 415건**에서 읽음(주로 `cat /tests/test_outputs.py` 로 기대 출력 역산)

**ABA / Automated Benchmark Auditing** (arXiv:2605.26079, 2026-05-25, Junlin Wang·Bianchi·Zhu·Nie·Kwon·Dhingra·Zou, 프리프린트)
9개 도메인 168개 벤치마크 감사 → **평가 태스크의 25.7% 이상이 치명적 결함**(모호한 정의, 실행환경 충돌, 잘못된 ground truth). 결함 태스크를 걸러내자 **SWE-bench Verified +9.9%p, Terminal-Bench 2 +9.6%p** 상승. 즉 현재 절대 수치는 벤치마크 결함만큼 체계적으로 왜곡돼 있다.

**벤더 자신의 폐기 선언** — OpenAI, *"Why SWE-bench Verified no longer measures frontier coding capabilities"* (2026-02).
o3가 일관되게 풀지 못한 **138문제**를 감사한 결과 **59.4%가 test design 및/또는 problem description 결함**(narrow test 35.5% / wide test 18.8%). 오염 정황도 보고 — 프런티어 모델이 문제 서술에 없는 답을 이미 알고 있었다.

> ⚠️ **59.4%를 "60% 이상"으로 올려 쓰지 말 것.** 이 조사에서 수집 에이전트가 정확히 그 반올림을 했고 검증자가 잡았다. **부풀림을 경계하는 문서가 스스로 부풀리면 전체가 무너진다.**

---

## 층 3 — 측정 조건이 벤더마다 다르고 각주에만 적힌다

**어느 벤더도 예외가 아니다. Anthropic 포함이다.**

Claude Sonnet 4.5 발표(2025-09-29) 각주가 스스로 밝힌 바:
- SWE-bench Verified **77.2%** = bash + 파일편집 **두 툴짜리 단순 스캐폴드**, 10회 평균, test-time compute 없음, thinking 200K, 500문제
- 같은 페이지의 **82.0%** = 병렬 다중 시도 + 깨진 패치 rejection sampling + **내부 스코어링 모델로 선택**까지 얹은 완전히 다른 절차
- τ2-bench 점수 = *"알려진 실패 모드를 겨냥한 prompt addendum"* 을 붙여 획득
- **경쟁사 수치는 자체 재측정이 아니라** OpenAI 포스트·시스템카드, Google 모델 페이지, 공개 리더보드에서 **인용한 값**

⇒ **비교표의 좌우 열이 애초에 같은 하네스로 잰 값이 아니다.** 이건 비난이 아니라 Anthropic이 직접 문서화한 사실이고, 구조적으로 다른 벤더도 같다.

**리더보드 게임 가능성** — *The Leaderboard Illusion* (arXiv:2504.20879, Cohere Labs·Stanford·Princeton, NeurIPS 2025): Chatbot Arena의 비공개 사전 테스트 + 철회 옵션이 사실상 **best-of-N 제출**을 허용. Llama-4 직전 Meta가 27개 비공개 변종을 테스트. 데이터 배분 편중(Google 19.2%·OpenAI 20.4% 추정 vs 오픈웨이트 83개 합계 29.7%).

> **대칭 제시 의무**: LMArena는 공식 반박에서 사전 테스트 효과를 *"50회 테스트·3,000표 기준 약 +11 Elo, 신규 투표가 쌓이면 0으로 수렴"* 으로 추정하고, 11개 이상 병렬 사전 테스트 시 신규 2,000표까지 provisional 표기하는 정책을 도입했다. **양쪽 다 1차 성격이므로 한쪽만 인용하면 doctrine 위반이다.**

문서화된 실사례 — 2025-04 Meta가 Arena에 올린 `Llama-4-Maverick-03-26-Experimental` 은 인간 선호에 맞춰 튜닝된 **비공개 변종**이었고, 공개된 vanilla 판은 재등재 후 크게 낮은 순위를 받았다. **리더보드 1위 모델 ≠ 사용자가 받는 모델.**

---

## 층 4 — 점수가 모델과 하네스를 뭉갠다 (이 코퍼스에 가장 직접적인 층)

**Position paper** (arXiv:2606.17799 *"Coding Benchmarks Are Misaligned with Agentic Software Engineering"*, v1 2026-06-16 / v2 2026-07-18, 프리프린트)
초록 verbatim 취지: 코딩 에이전트는 모델이 아니라 **system harness** 이며, models·harnesses·contexts·environments·feedback signals 중 **어느 하나도 「인접 모델 세대 간 격차에 필적하는(margins comparable to those between adjacent model generations)」 점수 변동을 낼 수 있다.**
지적 3가지 — ① 점수가 모델과 나머지 하네스를 뭉갠다 ② 단일 레퍼런스 솔루션 채점이 **동등하게 유효한 대안 해법을 벌한다** ③ 컴포넌트 단위 신호가 없어 개선 반복이 불가능하다.

**Scaffold Effect** (arXiv:2607.22585, Naman Vats·Oleg Golev, 프리프린트·워크숍 심사 중)
초록 verbatim: *"Harness choice induces up to a **40x** difference in tokens per solved task, while paired within-model pass-rate differences remain **0-8 percentage points**."*
- 대상: Qwen 3.6 Plus·MiniMax M2.5 × Goose/OpenCode/OpenHands-SDK × Terminal-Bench Pro 층화 50태스크
- 실패 지문이 **모델 독립적으로 재현**: Goose=REASON, OpenHands-SDK=VERIFY/MAX_TURNS, OpenCode=idle-loop/TIME
- ⚠️ **규모 한계**: 태스크 50개·모델 2개·preliminary work. 40배라는 숫자가 이 문서의 논지에 잘 맞는다는 이유로 확정 사실처럼 쓰면 **이 문서가 경계하는 짓을 그대로 하는 것이다.**

### ★★ 본문 확인으로 드러난 것 — 40배는 「하네스의 성질」이 아니라 상당 부분 「설정 비대칭」이다 (2026-08-26)

- **지표 정의**: tokens per solved task = **셀 전체 토큰 합 ÷ 그 셀의 solved 개수**. 즉 **실패한 시행의 토큰이 분자에 전부 들어간다**
- **40배의 출처는 특정 한 쌍**: MiniMax M2.5 에서 **Goose 약 37K vs OpenCode 약 1.55M**. 일반 명제가 아니다
- **★ 기제**: 저자들이 limitations 에서 밝히길 **Goose·OpenHands 는 40-turn 캡을 강제하는데 OpenCode 는 Harbor 경유로 그 캡이 없어 900s wall-time 으로만 제한**된다. OpenCode 의 대표 실패 지문이 **idle-loop/TIME** 인 것과 합치면, **1.55M 은 "턴 예산이 없어서 타임아웃까지 도는" 구성의 산물**이다
- **실제 pass rate** (Table 2) — Qwen 3.6 Plus: Goose 48% / OpenCode 50% / OpenHands-SDK 50%. MiniMax M2.5: 38% / 46% / 46%. 95% paired bootstrap CI(n=10,000)에서 **대부분 0을 포함**
- 규모: **총 300 시행**(3 하네스 × 2 모델 × 50 태스크), **1 태스크 = 2%p**. 저자 인용: *"n=50 tasks; with one task corresponding to two percentage points, several pass-rate effects … are within bootstrap noise."* Goose 는 토큰 집계 방식도 다르다(Harbor 경유 총합만)
- 실패 지문 6종 정의 — **REASON**(완료 주장 없이 자발 중단, Goose 우세) · **VERIFY**(완료 선언했으나 테스트 실패, OpenHands-SDK) · **TIME**(900s 벽시계 캡) · **MAX_TURNS**(하네스 강제 반복 한계) · **HANG** · **ERROR**. 분류는 예외 우선·우선순위 규칙

> **⇒ 인용 시 이렇게 쓸 것**: *"하네스가 비용을 40배 벌린다"* ❌ → **"턴 예산 캡이 없는 구성은 해결당 토큰이 40배까지 벌어질 수 있다(n=50, 특정 모델·하네스 쌍)"** ⭕
> **이 정정 자체가 이 문서의 판별 기준 ①(스캐폴드·시행 횟수·조건이 명시됐는가)의 실사용 예다** — 초록만 읽었을 때와 본문을 읽었을 때 결론이 달라졌다.

**Harness-Bench** (arXiv:2605.27922, 2026-05-27) — 106개 샌드박스 태스크, **5,194 실행 트래젝토리**. 결론 verbatim: *"agent capability should be reported at the **model-harness configuration level** rather than attributed to the base model alone."*

**SOTA 주장의 증거 부족** (arXiv:2605.17273, YongKyung Oh, v1 2026-05-17/v3 2026-06-03, 프리프린트) — 공개 리더보드 10개 분석 결과 상위 모델 비교의 **절반 이상**에서 효과크기·태스크 전반 일관성·데이터셋 제거 강건성 중 최소 하나가 성립하지 않고, 평균 점수 우위가 **소수 이상치 데이터셋**에서 나온다.

---

## 판별 기준 (이 문서의 실사용 산출물)

점수를 볼 때 아래 네 가지를 확인한다. **하나라도 안 걸리면 그 1위는 실무 체감을 예측하지 못한다.**

1. **스캐폴드·시행 횟수·툴·프롬프트 보정이 명시됐는가** — 각주까지 읽는다. best-of-N·rejection sampling·태스크 특화 addendum이 섞였는지.
2. **비교 대상 수치를 같은 조건으로 직접 재측정했는가** — 아니면 상대 발표문에서 인용했는가.
3. **문제가 모델 컷오프 이후인가** — 단, 이 기준 자체에 한계가 있다(아래).
4. **평균이 아니라 태스크별 분포와 이상치 제거 후에도 우위가 남는가.**

**기준 3의 한계** (2026-08-25 초록 원문 확인으로 승격) — arXiv:**2509.00072** *"Test of Time: Rethinking Temporal Signal of Benchmark Contamination"* (Terry Jingchen Zhang 외, **2025-08-26** 제출).
초록 verbatim: *"we show that LLM-transformed questions can produce remarkably different temporal patterns compared to fill-in-the-blank (cloze) questions directly retrieved from the very same documents. We validate this effect on prior benchmarks that report clear post-cutoff decay (**LiveCodeBench**), and show that a simple LLM-driven transformation of the same problems can effectively **remove the temporal pattern**."* 기제는 influence function 분석으로 설명한다.
⇒ **원 자료가 같아도 문제를 어떻게 만들었느냐에 따라 시간 신호가 나타났다 사라진다.** 따라서 "컷오프 이후 문제로 재평가"는 오염 탐지기로서 **민감하고 불안정**하다. 저자들도 대체 기법을 제시하는 게 아니라 *"more robust contamination probes"* 가 필요하다고 말한다.
**실사용 결론**: 기준 3은 **통과해도 안심할 근거가 못 된다.** 기준 1·2·4를 우선하라.

**하네스 고정 평가의 참조 구현** — SWE-rebench(Nebius, arXiv:2505.20411): 모든 모델을 **동일한 최소 ReAct 스캐폴드·동일 프롬프트·5회 실행(SEM·pass@5)** 으로 재고, 이슈 생성일을 모델 릴리스일과 대조해 **누수 가능 평가를 리더보드에 표시**한다. 하네스를 고정하고 데이터만 신선하게 바꾸는 설계라 오염 효과를 분리한다. 큐레이션이 없어 절대점수는 SWE-bench Verified보다 낮게 나온다는 점도 스스로 명시.

**실무자용 저비용 스크리닝** — 공개 벤치마크 순위와 비공개/지연공개 벤치마크(LiveBench) 순위의 **낙차**를 본다. 관측 예: gpt-oss-120b 9위 → LiveBench 24위(15계단, 2025-08-10).
> ⚠️ 저자 본인이 *"매우 거친 스케치이며, 부정행위를 주장할 만큼 검증되지 않았으니 그렇게 쓰지 말라"* 고 명시했다. **스크리닝 신호이지 증거가 아니다.**

## 인용 금지 목록 (1차 출처 미확인)
- SWE-bench Pro의 "벤더 스캐폴드가 표준 하네스보다 15~30점 높다"는 집계자 추정
- "llm-stats 리더보드 100개 중 독립 검증 1개" (2026-06-16 스냅샷 주장)
- 특정 모델의 "SWE-bench Verified 80%대 → SWE-rebench 30%대" 낙차 수치
- SWE-bench solution leakage 32.7%는 **신규 발견이 아니라 2024년 SWE-Bench+(arXiv:2410.06992)** 결과다. 신규성으로 포장하지 말 것.

## 관련 자료
- [[vendor-narrative-provenance]] — 같은 회의주의를 벤더 *서술*에 적용한 판
- [[../03-patterns/harness-cost-measurement]] — 점수 대신 무엇을 재야 하는가
- [[../07-llm-theory/prompt-evaluation-methodology]] — 채점 주체 편향
- [[../07-llm-theory/harness-academic-literature-2026]] — Binding Constraint Thesis는 2606.17799가 학계 쪽에서 보강한다(단 position paper이지 재현 실험이 아니다)

## 출처
- https://arxiv.org/abs/2605.12673 (BenchJack, abs 확인)
- https://arxiv.org/abs/2604.11806 (Meerkat) · https://github.com/BrachioLab/Meerkat
- https://arxiv.org/abs/2605.26079 (ABA, abs 확인)
- https://arxiv.org/abs/2606.17799 (Position, abs verbatim 확인)
- https://arxiv.org/abs/2607.22585 (Scaffold Effect, abs verbatim 확인 — 메인 직접)
- https://arxiv.org/abs/2605.27922 (Harness-Bench, abs 확인 — 메인 직접)
- https://arxiv.org/abs/2605.17273 (SOTA 증거, abs 확인)
- https://www.anthropic.com/news/claude-sonnet-4-5 (각주 조건 명세)
- https://swe-rebench.com/about
- OpenAI, "Why SWE-bench Verified no longer measures frontier coding capabilities" (2026-02, 본문 403으로 미열람 — 제목·수치는 검색 경유)
- work-history 2026-08-25.md (lite-research 7런 조사)
