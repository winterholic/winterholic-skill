---
name: harness-cost-measurement
topic: 하네스 비용을 실제로 재기 — 컨텍스트 폭증의 주범, compaction 손실 프로파일, 서브에이전트 세금
category: 03-patterns
added: 2026-08-25
last_verified: 2026-12-27
volatility: experiment
source: Anthropic 공식 쿡북(본문 확인) · Systima "The Subagent Tax" · arXiv 2607.22585 · arXiv 2610.04433(preprint)
tags: [cost, context, compaction, subagents, measurement, 2026-08]
status: revised-2026-12-27
revision_note: §7의 "하네스가 해결 태스크당 토큰을 최대 40배 벌린다"를 2026-08-26 정정대로 "턴 예산 캡이 없는 구성에서 특정 쌍(n=50)"으로 고쳤다. 하네스 간 비용 차의 원인(매 step preamble·히스토리 보존·step 수)과 fan-out 속도에 대한 상충 공식 근거, 측정 도구(claude plugin eval)를 추가했다. 표의 모델(Opus·Fable 5·Sonnet 4.5)은 2026-08 측정 당시 세대임을 명시했다.
verification_note: 쿡북은 본문 확인. Systima 수치는 검증 에이전트가 1차 열람, 메인 미열람. 2610.04433은 arXiv comment에 ICLR 2027 채택 표기가 있으나 OpenReview 공개 기록은 "Conference Submission" 상태라 preprint로 다룬다.
---

# 하네스 비용 실측 (harness cost measurement)

## 핵심 한 줄
하네스 논쟁이 인상비평으로 끝나는 이유는 **아무도 재지 않기 때문**이고, 실제로 재면 컨텍스트 폭증의 주범도 compaction의 손실 지점도 서브에이전트의 대가도 전부 숫자로 나온다.

> **근저 학술 물리**: [[../07-llm-theory/context-engineering-principles]] — attention budget이 왜 유한한지. 이 문서는 그 예산이 실제로 어디로 새는지의 계측판.

---

## 1. 컨텍스트 폭증의 주범은 tool result 본문이다 (공식 A/B)

Anthropic 공식 쿡북 *"Context engineering: memory, compaction, and tool clearing"* — 인상비평이 아니라 **실행 가능한 노트북**이다. 동일 태스크(8개 합성 문서, 총 약 328,955토큰 코퍼스)를 4개 조건으로 돌린다.

**baseline (5턴, peak 335,279토큰)의 구성비**

| 구성 | 토큰 | 비중 |
|---|---|---|
| 파일 읽기 결과 | 약 322,946 | **96.3%** |
| 툴콜 기록 | 약 6,287 | 1.9% |
| 에이전트 추론 텍스트 | 약 5,660 | 1.7% |
| 유저/태스크 프롬프트 | 약 357 | 0.1% |

⇒ **컨텍스트를 잡아먹는 것은 모델의 추론도 툴콜 기록도 아니라 툴이 돌려준 본문이다.** "프롬프트를 줄여라"는 조언이 이 96.3%에 아무 영향이 없다는 뜻이기도 하다.

실행 환경: anthropic SDK 0.84.0 / `claude-sonnet-4-6` / Python 3.11+. 문서는 1M 컨텍스트를 언급하면서도 200K 기준으로 baseline이 **턴 3(168,242토큰)에 한계를 넘는** 사례를 들어 컨텍스트 관리 필요성을 유지한다.

## 2. compaction 손실 프로파일 — 처음으로 숫자가 붙었다

| 조건 | 턴 | peak 토큰 |
|---|---|---|
| baseline | 5 | 335,279 |
| **compaction** | 7 | **169,164** (요약 자체 약 2,783토큰, 턴 4에 발화) |
| tool-result clearing | 7 | 173,137 (4회 발생, 회당 약 163,817/163,811/163,807/162,930 해제. trigger=30,000·keep=4·clear_at_least=10,000) |

**손실 프로파일 (사전에 심어둔 프로브 6문항)**
- high-level fact → **3/3 보존**
- obscure specifics(부록 표의 이질성 통계·효과크기 등) → **0/3 전멸**

⇒ **"compaction은 요약이므로 세부가 죽는다"가 공식 문서에서 수치화된 첫 사례.** 이것이 [[context-reset-vs-compaction]]의 handoff artifact 패턴을 정당화하는 직접 근거다 — **압축기에게 무엇을 버릴지 맡기지 않는다**는 원칙은 취향이 아니라 3/3 vs 0/3이다.

## 3. 메모리 노트 한 장의 값어치 (교차 세션 A/B)

| 2차 세션 조건 | 턴 | peak | 파일 재독 |
|---|---|---|---|
| 메모리 없음 | 9 | 333,977 | 8회 |
| 메모리 노트(약 2,999토큰) | **6** | **172,623** | **4회** |

⇒ 약 3KB짜리 노트 한 장이 재독 4회와 컨텍스트 절반을 산다.

## 4. 신규 API 표면 (기존 코퍼스에 없던 축)

- `compact_20260112` — 서버사이드 compaction 툴. beta header `compact-2026-01-12`. 최소 trigger 50K·기본 150K. `trigger`/`instructions`/`pause_after_compaction` 설정 가능
- `clear_tool_uses_20250919` — 기본 trigger 100K·기본 keep 3 tool uses, `exclude_tools`·`clear_tool_inputs`
- **`clear_thinking_20251015`** — extended thinking 블록만 따로 비운다. **thinking을 tool result와 분리해 버릴 수 있다는 축은 이 코퍼스에 없던 것.**

**대조군 — OpenAI**: `POST /responses`의 `context_management`(`compact_threshold`)와 독립 엔드포인트 `POST /responses/compact`로 compaction을 1급 API로 문서화(지원 모델 `gpt-5.3-codex`·`gpt-5.6`, 반환물은 사람이 읽을 수 없는 암호화 compaction item, `store=false`로 ZDR 호환). **그러나 공식 가이드에 토큰 절감률·정확도 영향 수치가 일절 없다**(본문 확인).
⇒ *"컴팩션은 안전하다"* 는 서사를 OpenAI 문서로는 뒷받침할 수 없다. Anthropic 쪽만 3/3 vs 0/3을 공개했다.

---

## 5. 서브에이전트 세금 (The Subagent Tax)

Systima 실측 — 로컬 프록시로 요청/응답/usage 텔레메트리 로깅, 격리된 fresh workspace, **SHA-256 해시체인 감사 로그**.

| 모델 | 구성 | metered input | 벽시계 |
|---|---|---|---|
| Opus | 순차 | 295,271 | 4m15s |
| Opus | 서브에이전트 2 | **762,226 (2.6×)** | 8m00s |
| Opus | 서브에이전트 5 | 945,187 (3.2×) | 4m45s |
| Fable 5 | 순차 | 166,459 | 2m15s |
| Fable 5 | 서브에이전트 2 | **974,987 (5.9×)** | 7m00s |
| Fable 5 | 서브에이전트 5 | 781,293 (4.7×) | **17m00s** |

**두 가지가 중요하다:**
1. **fan-out이 벽시계로 단 한 번도 더 빠르지 않았다.** 병렬화의 통념이 여기서 깨진다.
2. **완화책이 실측돼 있다 — 서브에이전트를 Haiku로 고정하면 토큰 −37%·벽시계 절반 이하.** 캐시 라이트도 급증한다(4,660 → 135,825).

⇒ [[../07-llm-theory/harness-academic-literature-2026]]의 arXiv 2509.05396(동질 fan-out 비단조)과 방향이 같으나, **이쪽은 토큰·벽시계가 붙어 있다.**

> **상충 근거(조건부).** Opus 5.5 공식 가이드는 멀티에이전트에 경과 시간 신호(`elapsed 340s / 1200s`)를 주면 소규모 팀이 단일 에이전트보다 빨리 끝났다고 쓴다 [Official Doc · R2:E4, Anthropic 내부 테스트·수치 미공개]. 시간 신호 유무와 모델 세대가 달라 모순이라기보다 조건부 결과다. 위 표의 Opus·Fable 5는 2026-08 측정 당시 세대이고 현행 lineup(Fable 5.2·Opus 5.6 등)에서 재측정되지 않았다.

> ⚠️ **인용 금지**: "직접 121,000 → 서브에이전트 2개 513,000(4.2배)"라는 수치가 2차 블로그에 돌지만 **1차 출처에 없다.** 집계 블로그가 별개의 두 연구를 합성한 것이다. → [[../04-anti-patterns/vendor-narrative-provenance]] §5

## 6. 하네스 오버헤드는 모델에 따라 뒤집힌다

같은 계측 계열의 하네스 오버헤드 비교(Claude Code vs OpenCode, 프록시로 API 경계 요청/응답 185쌍 캡처):
- 첫 턴 `Reply: OK` 하나의 바닥 오버헤드 — 약 32,800 vs 약 6,900 토큰(4.7배). 내역은 시스템 프롬프트 27,344자 vs 9,324자, 툴 27개·99,778자 vs 10개·20,856자, 그리고 한쪽에만 있는 7,997자 system-reminder 스캐폴딩.
- **그러나 다단계 작업에서 뒤집힌다 — 그리고 모델에 따라 또 뒤집힌다.** Sonnet 4.5 다단계에서는 배칭 덕에 Claude Code가 유리(요청 3건·약 121k vs 요청 9건·약 132k)한데, **Fable 5에서는 약 298k vs 약 133k로 2배 이상 불리하게 재역전**한다.

⇒ **"무거운 하네스의 손해는 첫 턴 한정이고 다단계에서 만회된다"는 일반화는 성립하지 않는다.** 결론이 **모델 의존적**이다. (이 조사에서 수집 에이전트가 정확히 그 일반화를 했고 검증 에이전트가 같은 1차 출처로 기각했다.)

HN 456점 스레드의 반론 3갈래도 함께 기록: (a) 모델 벤더가 하네스를 만드는 이해상충 (b) 오케스트레이션 플랫폼 vs 얇은 REPL이라 비교 자체가 부당 (c) 캐시 히트·품질 지표 미측정. 연구자도 T1–T2 갭은 인정하고 정성 분석은 후속으로 남겼다.

## 7. 정확도가 아니라 비용과 실패모드가 갈린다

[[benchmark-score-credulity]]의 Scaffold Effect(arXiv 2607.22585)를 비용 관점에서 다시 읽는다. 인용 형태는 2026-08-26 정정을 따른다.
> **턴 예산 캡이 없는 구성은 해결 태스크당 토큰이 40배까지 벌어질 수 있다(n=50, 특정 쌍).** 40배는 MiniMax M2.5에서 Goose 37K 대 OpenCode 1.55M 한 쌍이다. Goose·OpenHands는 40-turn 캡을 강제하고 OpenCode는 캡 없이 900초 벽시계로만 제한됐다. 지표는 실패 시행 토큰을 분자에 넣은 `셀 전체 토큰 ÷ solved 수`다. 동일 모델 내 pass-rate 차이는 0~8%p였고 CI 대부분이 0을 포함했다.

⇒ "하네스가 40배 벌린다"는 하네스의 성질이 아니라 상당 부분 **설정 비대칭**이다. 그래도 결론의 방향은 남는다. 하네스는 정확도보다 비용과 실패모드를 더 많이 움직이고, 턴 캡 같은 정지 조건이 비용 꼬리를 결정한다.
(규모 한계: 태스크 50·모델 2·preliminary work.)

**같은 방향의 별도 연구.** 같은 모델에서 production 하네스 3종을 바꿔도 결과는 재실행만큼만 뒤집혔다(flip 13% 대 13%, model swap 26%). 비용 차는 모델에 따라 10% 미만에서 3~4배까지 벌어졌고 원인은 매 step 보내는 preamble(Claude Code 16.6k / OpenCode 7.0k / mini-SWE-agent 0.8k 토큰), 히스토리 보존 방식, step 수였다 [Preprint · arXiv 2610.04433 · R4:C-01·C-02, V-R4 #1·#3]. "상한 2~5pt"는 12개 쌍 중 8개에만 해당한다.

**측정 도구.** 스킬·플러그인 단위 비용은 `claude plugin eval` 결과 JSON의 `costUsd`로 잴 수 있다. 대략 `cases × runs × 2` agent run에 llm grader마다 judge 3회가 든다 [Official Doc · R6:R6-06]. 실패 run 비용을 포함한 cost per successful task로 보고한다.

---

## 실사용 지침

1. **하네스를 바꿨으면 pass-rate가 아니라 「해결 태스크당 토큰」과 「실패 지문 분포」를 봐라.** 정확도는 잘 안 움직인다.
2. **컨텍스트를 줄이려면 프롬프트가 아니라 tool result를 건드려라.** 96.3% 대 1.7%다.
3. **compaction에 맡길 것과 파일로 뺄 것을 분리하라.** high-level 3/3 · specifics 0/3 — 세부 수치·경로·식별자는 압축기에게 맡기지 않는다.
4. **fan-out은 속도를 위해 쓰는 게 아니다.** Systima 실측(2026-08 세대)에서 벽시계가 한 번도 안 빨랐다. 시간 신호를 준 Opus 5.5 팀은 예외로 보고됐다(§5 상충 근거). 격리가 필요할 때만 쓰고, 쓸 거면 **모델 티어를 낮춰라**(−37%).

## 관련 자료
- [[context-reset-vs-compaction]] — 3/3 vs 0/3이 이 패턴의 정량 근거
- [[../04-anti-patterns/benchmark-score-credulity]] — 40배(턴 캡 없는 특정 쌍) vs 0~8%p의 출처
- [[cost-performance]] — 비용·성능 영역 hub
- [[../04-anti-patterns/vendor-narrative-provenance]] — 2차 블로그 수치 합성 사례
- [[../07-llm-theory/harness-academic-literature-2026]] — 동질 fan-out 비단조

## 출처
- https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools (**본문 확인**)
- https://developers.openai.com/api/docs/guides/compaction (본문 확인 — 수치 부재를 확인)
- systima.ai/blog/subagent-tax (검증 에이전트 1차 열람, 메인 미열람)
- systima.ai/blog/claude-code-vs-opencode-token-overhead (2차 보도 경유 + 검증자 1차 대조)
- https://arxiv.org/abs/2607.22585
- https://arxiv.org/abs/2610.04433 (preprint, v3 2026-12-21, 2026-12-27 full: V-R4 대조)
- https://code.claude.com/docs/en/plugin-evals (2026-12-27, docs-page)
- CHANGELOG.md 2026-08-26 항목(40배 정정)
- work-history 2026-08-25.md
