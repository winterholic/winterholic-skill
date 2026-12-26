---
name: harness-concept
topic: 하네스란 무엇인가, 모델·런타임·SDK·사용자 하네스 4계층과 "하네스가 실제로 사는 것"
category: 01-fundamentals
added: 2026-05-26
last_verified: 2026-12-27
volatility: principle
source: Viv Trivedy "Anatomy of an Agent Harness" · Addy Osmani "Agent Harness Engineering" · awesome-harness-engineering · OpenAI "Harness engineering"(2026-02-11) · arXiv 2610.04433(preprint) · Anthropic 공식 문서·블로그
tags: [harness, fundamentals, layers, model-harness, runtime-harness, sdk-harness, user-harness, commodity]
status: revised-2026-12-27
revision_note: 2026-12-27 하네스 정의를 4계층(모델·런타임·SDK/플랫폼·사용자)으로 확장했다. R2·R3·R4 근거로 "하네스 교체 효과는 주로 토큰·비용"이라는 통제 실험(preprint)과 "모델 쪽으로 흡수되는 하네스" 사례를 추가하고, commodity 명제의 적용 범위를 좁혔다. 2026-05-26 verbatim 인용은 유지.
verification_note: Trivedy·Osmani·awesome 인용은 2026-05-26 확인분을 유지했다(이번 재확인은 awesome README 구조만). arXiv 2610.04433은 OpenReview상 ICLR 2027 'Conference Submission' 상태로, 채택이 아니라 preprint로 취급한다(V-R4#2).
---

# 하네스 엔지니어링 개념

## 핵심 한 줄
하네스는 모델 본체가 아닌 모든 것이다. 실무에서는 네 계층(모델 안으로 흡수된 하네스, 런타임 하네스, SDK·플랫폼 하네스, 사용자 하네스)으로 나눠야 "무엇을 내가 바꿀 수 있고, 무엇은 모델이나 런타임이 이미 하는가"가 보인다.

## 본문

### 정의 (verbatim 인용, 2026-05-26 확인)
- Viv Trivedy, "The Anatomy of an Agent Harness"(2026-03-10): "Agent = Model + Harness. If you're not the model, you're the harness." / "A harness is every piece of code, configuration, and execution logic that isn't the model itself."
- Addy Osmani, "Agent Harness Engineering": "A decent model with a great harness beats a great model with a bad harness." / "The gap between what today's models can do and what you see them doing is largely a harness gap."
- awesome-harness-engineering README: "Harness engineering is the discipline of designing the scaffolding — context delivery, tool interfaces, planning artifacts, verification loops, memory systems, and sandboxes — that surrounds an AI agent and determines whether it succeeds or fails on real tasks." / "Every component here exists because the model can't do it alone — and the best harnesses are designed knowing those components will become unnecessary as models improve."
- OpenAI, "Harness engineering"(2026-02-11): 저장소를 기록 시스템으로 삼고("What Codex can't see doesn't exist."), 약 100줄짜리 AGENTS.md를 목차로 쓰고, 커스텀 린트 오류 메시지에 수정 지시를 넣어 에이전트를 조향했다. 원칙은 "Humans steer. Agents execute." [업계 사례(벤더 자사) · R3:H1-H4, V-R3#5-#7]

### 4계층 모델
"모델이 아닌 모든 것"은 누가 소유하고 바꿀 수 있느냐에 따라 네 층으로 나뉜다. 같은 기능이 시간이 지나며 아래층에서 위층으로, 또는 하네스에서 모델로 옮겨 간다.

| 계층 | 무엇 | 누가 바꾸나 | 예 |
|---|---|---|---|
| 모델 안으로 흡수된 하네스 | 학습으로 모델이 스스로 하게 된 일 | 벤더(모델 출시) | adaptive thinking과 effort, Persistent reasoning(최대 24시간), 서브에이전트 자발 위임, 컨텍스트 압박 반응 |
| 런타임 하네스 | 에이전트 루프, 도구, compaction, 권한, hook 실행기, 스킬 로더 | 런타임 벤더(버전 업데이트) | Claude Code, Codex, Antigravity, Grok Build, Copilot |
| SDK·플랫폼 하네스 | API로 구매하는 관리형 루프·세션·compaction | 플랫폼 벤더, 일부 개발자 설정 | Claude Agent SDK·Managed Agents, OpenAI Agents API("access to the Codex harness through an OpenAI-managed API"), Antigravity Python SDK |
| 사용자 하네스 | 지시 파일, 스킬, hook 스크립트, 메모리, 설정, 평가 | 사용자 | CLAUDE.md·AGENTS.md, SKILL.md, settings.json, 커스텀 Stop hook |

근거: OpenAI Agents API 서술 [공식 문서 · R3:D1], Persistent mode가 "턴 사이 리마인더에 의존하던 원래 /goal 워크플로"를 대체 [공식 문서 · R3:C10], Fable 5.2 위임량이 하네스 프롬프트에 따라 달라짐 [공식 문서 · R2:E5], Claude Code가 Todo 도구를 최신 모델에서 기본 제외 [공식 문서 · R2:D16].

**계층이 왜 중요한가.**
- **흡수 방향.** 런타임이나 모델이 이미 하는 일을 사용자 하네스가 다시 하면 중복 비용과 충돌이 생긴다. Claude Code는 최신 모델에서 Todo 도구를 빼고 복구 스위치를 남겼고 [R2:D16], Anthropic 블로그는 더 발전한 모델용 Claude Code 시스템 프롬프트를 80% 넘게 줄였다고 쓴다(한정어 "for more advanced models", 고객 사례 서술) [공식 블로그 · R2:F1, V-R2#15]. Codex Persistent mode는 Stop hook으로 "계속해"를 재주입하던 사용자 루프를 모델 쪽 모드로 옮긴다 [R3:C10].
- **강화 방향.** 걷어내는 것은 주로 산문 지시이고, deny rule·sandbox·CI·별도 리뷰 세션 같은 결정론 장치는 오히려 늘리라는 것이 공식 권고다 [공식 블로그 · Rethinking Claude Code best practices · R2:F3]. 업계 경량화 사례들도 인지 보조 장치는 지우고 결정론적 게이트는 남기거나 강화했다 [업계 사례 · R5 요약 3].
- **진단 방향.** 증상이 어느 계층에서 오는지 먼저 가른다. 모델 교체 뒤 생긴 문제면 이전 모델용 사용자 하네스가 남은 것일 수 있고 [R2:B1], 런타임 업데이트 뒤면 런타임 기본값 변경일 수 있다([[claude-code]]의 정정 표).

### 하네스가 실제로 사는 것: 통제 실험의 경고
- 같은 모델에서 성숙한 production 하네스 3종(Claude Code, mini-SWE-agent, OpenCode)을 바꿔도 결과는 재실행만큼만 뒤집혔다(hard45 중앙값 flip 13% 대 13%). 모델을 바꾸면 26%가 뒤집혔다 [preprint · arXiv 2610.04433 · R4:C-01, V-R4#1].
- 하네스가 크게 바꾼 것은 토큰·비용이었다. 같은 모델에서 하네스 간 비용 차가 10% 미만에서 3-4배까지 벌어졌고, 원인은 매 step 보내는 preamble(Claude Code 16.6k, OpenCode 7.0k, mini 0.8k 토큰), 히스토리 보존 방식, step 수였다 [preprint · R4:C-02, V-R4#3].
- 단서: "하네스 간 차이 상한 2-5pt"는 12개 쌍 중 8개에만 해당한다 [V-R4#1]. 이 논문의 "ICLR 2027 채택"은 저자 표기일 뿐 OpenReview상 제출 상태다 [V-R4#2]. SWE-bench Verified 중심이다.
- 함의: "하네스가 모델보다 성능을 더 좌우한다"는 명제는 **미성숙 하네스나 특정 모델-하네스 쌍**에서만 성립한다고 범위를 좁힌다. 성숙한 런타임 위에서 사용자 하네스를 고칠 때 기대할 주된 이득은 정확도보다 비용·지연·실패 모드 제어다. 컴포넌트 효과는 모델 역량·과제·예산에 따라 달라지고 서로 더해지지 않는다 [preprint · R4:C-05-C-10].

### 시대 인식 (2026-05 명제의 현재 범위)
| 명제 | 2026-12-27 기준 범위 |
|---|---|
| 모델은 commodity | 교체 가능성을 전제로 설계하라는 뜻으로는 유효. 다만 모델 교체가 하네스 교체보다 결과를 두 배 더 뒤집었다(C-01). 모델 선택은 여전히 큰 변수다 |
| 하네스가 IP | 비용·지연·안전·도메인 지식 인코딩에서는 유효. 같은 성숙도 하네스끼리의 정확도 차이로는 근거가 약하다 |
| first-class artifact | 유효. 버전 관리, 평가, 모델 교체 시 재감사 대상으로 다룬다 [R2:F3, R3:O3] |

"4개 경쟁 팀이 비슷한 하네스 구조에 수렴"(TechTimes 2026-05-21)은 2차 보도이며 1차 자료 미확인이다.

### 좋은 하네스 vs 나쁜 하네스
**좋은 하네스**
- 같은 실수를 두 번 하지 않는다. 다만 교훈은 지시 파일·메모리에 무한히 쌓지 않고, 이유가 사라진 주의 문구는 지운다 [R2:B1 7번 항목].
- 실패를 시끄럽게 한다("Success is silent, failures are verbose", 커뮤니티 격언).
- 되돌릴 수 없는 동작은 산문이 아니라 deny rule·hook·sandbox로 막는다 [R2:B6·F3].
- 모델이 보는 것을 명시적으로 관리하고 기본은 lazy load.
- 검증은 필요할 때 독립적으로, 완료 주장에 증거를 요구한다.
- 모델·런타임이 바뀌면 컴포넌트를 다시 잰다.

**나쁜 하네스**
- "Loop and a dream": while 루프에 LLM만 박은 구조(사용자 내부 표현, 외부 1차 자료 미확인). [[loop-and-a-dream]]
- 같은 실패가 반복되는데 학습이 남지 않거나, 반대로 낡은 교훈이 쌓여 모델을 멈춘다.
- 모든 도구를 시스템 프롬프트에 넣어 컨텍스트를 키운다.
- 모델·런타임이 이미 하는 일을 사용자 하네스가 중복해서 한다.
- 모델 업그레이드에도 같은 컴포넌트를 그대로 들고 간다. [[stale-assumption-family]]

## 적용하지 말아야 할 조건
- 4계층 경계는 고정이 아니다. 특정 기능이 지금 어느 층에 있는지는 런타임·모델 프로파일에서 확인한다.
- C-01·C-02는 preprint이고 코딩 벤치마크 중심이다. 다른 과제 유형으로 일반화하지 않는다.

## 관련 자료
- [[prompt-vs-context-vs-harness]] — 범위 축(프롬프트·컨텍스트·하네스)과 이 문서의 소유 축을 함께 쓰는 법
- [[12-standard-components]] — 하네스 구성 요소 진단 체크리스트
- [[harness-design-principles]] — 핵심 설계 원리
- [[claude-code]] · [[codex]] — 런타임 하네스 프로파일
- [[claude-fable-5-2]] — 모델 쪽 행동 변화의 예
- [[harness-lightening-and-removal]] — 흡수된 하네스를 걷어내는 절차

## 출처
- Viv Trivedy — https://x.com/Vtrivedy10/status/2031408954517971368 (2026-03-10, 2026-05-26 확인)
- Addy Osmani — https://addyosmani.com/blog/agent-harness-engineering/ (2026-05-26 확인)
- ai-boost/awesome-harness-engineering — https://github.com/ai-boost/awesome-harness-engineering (README 구조 2026-12-27 재확인)
- OpenAI, Harness engineering — https://openai.com/index/harness-engineering/ (2026-02-11, V-R3#5-#7 원문 대조)
- What Does a Harness Buy? Tokens, Mostly — https://arxiv.org/abs/2610.04433 (preprint, ICLR 2027 제출, V-R4#1-#3)
- 연구 claim: R2:B1·B6·D16·E5·F1·F3, R3:C10·D1·H1-H4, R4:C-01·C-02·C-05-C-10, R5 요약 3
