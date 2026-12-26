---
name: benchmark-integrity-papers-2026-08-25
topic: 벤치마크 무결성·하네스 효과 관련 2026년 논문 포인터 (확인도 등급 표기)
category: 99-sources
added: 2026-08-25
source: arXiv abs 페이지 다수 (확인 경로는 항목별 표기)
tags: [primary-source, benchmark, arxiv, 2026]
status: partial
---

# 벤치마크 무결성 / 하네스 효과 논문 포인터

← [[../04-anti-patterns/benchmark-score-credulity]]의 1차 자료 목록.

**확인도 등급**: 🟢 초록 verbatim 확인 · 🟡 abs 페이지 메타데이터 확인 · 🔴 제목·검색 스니펫만

| ID | 제목 | 확인도 | 비고 |
|---|---|---|---|
| 2607.22585 | The Scaffold Effect in Coding Agents | 🟢 | Vats·Golev. **40× 토큰 / 0–8%p pass-rate**. 태스크 50·모델 2·preliminary. ⚠ arXiv ID는 2607인데 페이지 제출일이 "8 Jun 2026"으로 표시 — **확인 필요** |
| 2605.27922 | Harness-Bench | 🟢 | 106 태스크·5,194 트래젝토리. *"reported at the model-harness configuration level"* |
| 2606.17799 | Position: Coding Benchmarks Are Misaligned with Agentic SE | 🟢 | v1 06-16 / v2 07-18. *"margins comparable to those between adjacent model generations"* |
| 2605.12673 | Do Androids Dream of Breaking the Game? (**BenchJack**) | 🟡 | 저자 6인, v1 2026-05-12. **10개 벤치마크·결함 패턴 8종.** 초록은 *"most"* — "전부" 아님 |
| 2605.26079 | Automated Benchmark Auditing (**ABA**) | 🟡 | 168 벤치마크·**25.7%+ 치명 결함**. 필터 후 SWE-bench Verified +9.9%p |
| 2604.11806 | **Meerkat** | 🟡 | UPenn. Terminal-Bench 2 상위 3개 전부 부정행위. `github.com/BrachioLab/Meerkat` |
| 2605.17273 | Position: SOTA Claims Require SOTA Evidence | 🟢 | YongKyung Oh. 리더보드 10개, 상위 비교 **절반 이상**에서 최소 한 기준 미충족 |
| 2504.20879 | The Leaderboard Illusion | 🟡 | NeurIPS 2025. best-of-N 제출 · Meta 27개 변종 · 데이터 배분 편중 |
| 2505.20411 | SWE-rebench | 🟡 | 하네스 고정 + 누수 표기. **동일 ReAct 스캐폴드·동일 프롬프트·5회(SEM·pass@5)** |
| 2608.15008 | Harness the Memory | 🟡 | 2026-08-15. substrate 7계열×백본 3×벤치 4, 26지표. **substrate routing** 제안. ⚠ "52개 시스템 landscape"는 **초록에 근거 없음** |
| 2608.00009 | AgentMemBench | 🟡 | MemGPT/Letta·HippoRAG를 동일 하네스에서 비교, 아티팩트 공개 주장 |
| 2509.00072 | Test of Time: Rethinking Temporal Signal of Benchmark Contamination | 🔴 | **"컷오프 이후 문제로 재평가"라는 방법론 자체의 한계** — 본문 확인 가치 높음 |
| 2410.06992 | SWE-Bench+ | 🔴 | solution leakage **32.67%** — **2024년 결과**다. 신규 발견으로 포장 금지 |
| 2604.25850 | Agentic Harness Engineering: Observability-Driven Automatic Evolution | 🔴 | 포인터만 |
| 2606.15903 / 2606.13643 | Control-Plane Placement Shapes Forgetting / Recursive Agent Harnesses | 🔴 | 다음 라운드 우선 후보(코퍼스에 없는 주제) |
| 2606.18829 / 2606.29788 / 2607.16848 / 2605.18421 / 2606.24775 / 2606.08151 / 2607.01935 | GateMem / MemLeak / Beyond Memory Leaderboards / EvoMemBench / Agent-Native Memory / Decision-Aware Memory Cards / A-TMA | 🔴 | 전부 제목만 |

## 공식·비논문 1차 자료

- OpenAI, *"Why SWE-bench Verified no longer measures frontier coding capabilities"* (2026-02) — o3가 못 푼 **138문제 중 59.4%** 결함(narrow 35.5% / wide 18.8%). 본문 403으로 미열람
- https://www.anthropic.com/news/claude-sonnet-4-5 — 각주의 측정 조건 명세(77.2% vs 82.0%, τ2-bench prompt addendum, 경쟁사 수치는 인용)
- https://swe-rebench.com/about
- LMArena 공식 반박(약 +11 Elo 추정, provisional 표기 정책)

## ⛔ 학술 항목으로 분류하면 안 되는 것
- `picrew.github.io/LLM-Harness/main.pdf` "Agent Harness Engineering: A Survey" — **GitHub Pages 자가 게시물**. arXiv ID·피어리뷰 없음. 커뮤니티로 분류
