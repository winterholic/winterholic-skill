---
name: orchestration-failure-family
topic: 오케스트레이션 실패 계열 안티패턴 5종(불필요한 멀티에이전트, 감독 오버헤드, 감독 단일 장애점, 재시도 폭주, 무제한 자율 실행)
category: 04-anti-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: 연구 라운드 2026-12-27 claim 표(R2·R3·R4·R5·R6, V-R2·V-R3·V-R5 검증 반영) + 내부 사례(공개용 일반화)
tags: [anti-pattern, multi-agent, supervisor, retry, autonomy, loop]
status: active
verification_note: 멀티에이전트 득실 근거는 preprint와 벤더 서술 중심이다. 감독 고착·재촉 사례는 내부 자기 보고 로그라 방향 신호 수준이다.
---

# 오케스트레이션 실패 계열 (Orchestration Failure Family)

## 핵심 한 줄
에이전트를 늘리거나 루프를 돌리는 결정은 과업 구조가 맞을 때만 이득이다. 기본은 메인 에이전트 하나이고, 분할·감독·재시도·자율 루프에는 각각 상한과 외부 감지 장치가 있어야 한다.

## 계열 공통 판단
- 멀티에이전트 이득은 과업이 분해 가능할 때만 나왔다. 같은 연구에서 순차 계획 과제는 크게 떨어졌고, SWE-bench Verified에서는 모든 멀티에이전트 구성이 하락했다 [R5-23, preprint, V-R5 원문 확인].
- 무엇이 언제 멈추는지를 하네스가 정하지 않으면 두 방향으로 실패한다. 하나는 끝없이 도는 루프, 하나는 아무도 모르게 멈춘 감독자다.
- 정본: 멀티에이전트 득실은 [[multi-agent-what-works]], 루프 설계는 [[loop-engineering]], 도메인 지도는 [[agent-orchestration]]·[[autonomous-execution]]·[[reliability-recovery]].

## 1. Unnecessary Multi-agent
| 필드 | 내용 |
|---|---|
| 정의 | 단일 에이전트로 충분한 작업을 서브에이전트·팀으로 나눠 비용과 정보 손실만 늘리는 것 |
| 발생 조건 | "역할별 에이전트"를 기본 구조로 깐다. 문제 유형별로 나눈다 |
| 탐지 증상 | 서브에이전트 결과를 메인이 다시 확인한다. 하위 에이전트 사이에 맥락 전달 오류가 반복된다 |
| 근본 원인 | 분할 기준을 컨텍스트가 아니라 역할·문제 유형으로 잡았다. 공식 글은 이를 "telephone game"이라 부른다 [R2:F1] |
| 모델·런타임 조건 | Fable 5.2는 최소 도구·짧은 과제에서는 거의 위임하지 않지만 위임을 권하는 프롬프트에서는 적극 위임한다 [R2:E5]. Claude Code Agent Teams는 여전히 experimental이고 단일 세션보다 토큰을 크게 쓴다 [R2:D8] |
| 실제 비용 | 자동 생성 멀티에이전트는 CoT-Self-Consistency보다 못하면서 최대 10배 비쌌다 [R5-24]. 벤더 자사 수치도 subagent +2.8%로 작다 [R5-18] |
| 방지 | 서브에이전트가 맞는 세 경우만 쓴다. 측정된 컨텍스트 비대, 버려도 되는 병렬 fresh context, 도구 선택 실패나 지시 충돌이다 [R2:F1] |
| 해결 | 서브에이전트를 메인 루프로 접고 지연 로드 컨텍스트·도구로 대체한다 |
| 부작용 | 독립 검증용 fresh context까지 없애면 자기 확인만 남는다 [[fake-multi-agent-verification]] |
| 결정 reference | [[agent-orchestration]] · [[multi-agent-what-works]] |
| 근거·사례 | R5-23, R5-24(전문가 설계 MAS 우위는 synthetic dataset 한정), R4:C-32(코드 리뷰에서 단일 에이전트가 비슷하거나 우세), R2:F1·E5·D8 |

## 2. Supervisor Overhead
| 필드 | 내용 |
|---|---|
| 정의 | 조정자(planner·router·supervisor)가 하위 결과를 중계·요약·재지시하면서 생기는 토큰·지연·정보 손실 |
| 발생 조건 | 모든 하위 결과가 자연어 요약으로 감독자를 거친다 |
| 탐지 증상 | 감독자 토큰이 실제 작업 토큰을 넘는다. 실제 병렬도가 1이다 |
| 근본 원인 | 계획을 산문으로 들고 다녀 매 단계 재해석이 필요하다 |
| 모델·런타임 조건 | Claude Code workflows는 "A workflow moves the plan into code"로 계획을 스크립트에 둔다 [R2:D9]. Antigravity Dynamic Workflows는 하위 에이전트가 JSON Schema 결과를 돌려준다 [R3:X4] |
| 실제 비용 | 채널을 줘도 조정 오버헤드가 남았다 [R4:C-31, 다중 사용자 설정이라 직접 이식은 불가]. 내부 사례에서 병렬 구조였지만 실제 병렬도는 1이었다(내부 경험) |
| 방지 | 계획은 코드나 구조화 상태로 두고 하위 결과는 스키마로 받는다 |
| 해결 | 감독층을 줄이거나 결정론적 노드로 바꾼다(Stripe blueprint 방식) [R5-10] |
| 부작용 | 감독을 없애면 중앙 검증이 사라져 오류가 전파된다 [R5-23] |
| 결정 reference | [[agent-orchestration]] · [[orchestrator-worker-effort-scaling]] |
| 근거·사례 | R2:F1·D9, R3:X4, R4:C-31, R5-10, R6-25(MAST의 inter-agent misalignment 범주) |

## 3. Supervisor Single Point of Failure
| 필드 | 내용 |
|---|---|
| 정의 | 감독 프로세스가 멈추면 전체가 서고, 그 정지를 아무도 감지하지 못하는 구조 |
| 발생 조건 | 감독자가 LLM 세션 하나이거나, 비LLM 감독자가 일시 실패를 영구 상태로 기록한다 |
| 탐지 증상 | "실행 중" 상태가 오래 바뀌지 않는다. 작업자가 한도(429)·stdin·승인 대기로 멈춰 있다 |
| 근본 원인 | 일시 실패와 영구 실패를 구분하지 않는다. 헤드리스 실행 설정이 빠졌다 |
| 모델·런타임 조건 | Claude Code workflows는 실행 중 사용자 입력을 받지 않고, 실패·중지된 런 재개는 v2.1.345부터다 [R2:D9]. 내구 실행 계층은 heartbeat와 자동 재개를 제공한다 [R6-29] |
| 실제 비용 | 내부 사례에서 감독 LLM 세션도 한도로 멈췄고, 비LLM 배포 감독은 약 한 달 recovery 대기에 고착됐다(내부 경험) |
| 방지 | 감독자 밖에 watchdog·heartbeat를 둔다. 재시도 예산과 무응답 허용 횟수를 정한다 |
| 해결 | 체크포인트 커밋 후 재개 지시, 상태를 대화 밖 durable ledger에 둔다 [R6-31] |
| 부작용 | watchdog을 감시할 장치가 다시 필요하다. 공격적 자동 재시작은 재시도 폭주가 된다 |
| 결정 reference | [[reliability-recovery]] · [[observability]] |
| 근거·사례 | 내부 경험(감독 중단 사례), R2:D9, R6-29·R6-31 |

## 4. Retry Storm
| 필드 | 내용 |
|---|---|
| 정의 | 여러 계층이 각자 재시도하거나 실패 루프에 상한이 없어 호출·로그·비용이 폭증하는 것 |
| 발생 조건 | SDK·오케스트레이터·에이전트가 각자 재시도한다. 인증 만료 같은 영구 실패를 일시 실패로 취급한다 |
| 탐지 증상 | 같은 오류 문구가 수만 번 찍힌다. 같은 도구 호출이 연속 반복된다 |
| 근본 원인 | 실패 상태 머신과 백오프가 없다 |
| 모델·런타임 조건 | Claude Code OTel `api_retries_exhausted` 이벤트로 감지할 수 있다 [R6-21] |
| 실제 비용 | 계층마다 독립 재시도하면 부하가 최대 243배로 증폭된다 [R6-27]. 내부 사례에서 인증 만료 오류 로그가 6만 회 넘게 찍혔다(내부 경험) |
| 방지 | 재시도는 스택의 한 지점에서만, jitter와 token bucket으로 상한을 둔다 [R6-27]. 반복 호출 감지 guard를 둔다(Factory: 동일 호출 3회 nudge, 6회 정지) [R5-07] |
| 해결 | 명시적 인증·실패 상태와 전이 로그를 두고, 사람이 필요한 지점은 한 번만 크게 알린다 |
| 부작용 | 상한이 너무 낮으면 회복 가능한 작업을 일찍 끊는다. CI 재시도 상한(Stripe 최대 2회)도 과제별 조정이 필요하다 [R5-09] |
| 결정 reference | [[reliability-recovery]] · [[loop-engineering]] |
| 근거·사례 | R6-27, R5-07·R5-09, R6-21, 내부 경험(인증 만료 사례) |

## 5. Unbounded Autonomous Execution
기존 [[loop-and-a-dream]]이 구조적 원형을 다룬다. 여기서는 런타임별 상한과 처방만 둔다.

| 필드 | 내용 |
|---|---|
| 정의 | 반복 상한·예산·권한 경계 없이 자율 루프를 돌리는 것 |
| 발생 조건 | goal·persistent 모드를 켜고 종료 조건을 "완료"로만 둔다 |
| 탐지 증상 | 턴·토큰이 계속 늘지만 산출 변화가 없다. 권한 경계 밖 동작이 나온다 |
| 근본 원인 | 루프 종료를 모델 판단에만 맡겼다 |
| 모델·런타임 조건 | Antigravity `/goal`은 "there's no iteration cap" [R3:X6]. Codex Persistent mode는 토큰 소모가 크다 [R3:C10]. Claude Code `/goal`은 조건에 "or stop after 20 turns" 같은 상한을 권한다 [R2:D10]. Opus 5.5 가이드는 자동 계속을 2~3회에서 멈추라고 한다 [R2:E3] |
| 실제 비용 | 토큰 폭주, 되돌리기 어려운 변경 |
| 방지 | 턴·시간·비용 상한을 하네스가 강제한다. 신뢰 불가 입력, 민감 데이터, 외부 상태 변경 중 최대 2개만 한 세션에 허용한다 [R6-33] |
| 해결 | 격리 환경에서만 무승인 자율을 허용한다(Stripe devbox 방식) [R5-09] |
| 부작용 | 상한이 조기 종료를 만든다. 비대화형에서 승인 프롬프트가 뜨면 무한 대기한다 [[cross-harness-confusion-anti-patterns]] ⑥ |
| 결정 reference | [[autonomous-execution]] · [[loop-engineering]] · [[trust-security]] |
| 근거·사례 | R3:X6·C10, R2:D9·D10·E3, R5-09, R6-33 |

## 적용하지 말아야 할 조건
- 과업이 실제로 분해 가능하고 하위 결과를 독립 검증할 수 있으면 멀티에이전트가 이득일 수 있다 [R5-23의 분해형 재무 추론 +80.8%].
- 격리된 샌드박스에서 비가역 위험이 없으면 반복 상한을 넉넉하게 둬도 된다. 상한은 과제 회복 분포에 맞춘다.

## 관련 자료
- [[multi-agent-what-works]] — 멀티에이전트 득실 정본
- [[loop-engineering]] — 루프 종료 조건 설계
- [[completion-verification-family]] — 조기 종료·가짜 완료
- [[user-harness-failure-patterns-2026]] — 감독 고착·재촉 반복 사례 원본
- [[capability-matrix]] — 런타임별 goal·workflow 상한 비교

## 출처
- 연구 claim 표(evidence/harness-engineering-20261227/research/): R2-anthropic.md(D8·D9·D10·E3·E5·F1), R3-openai-cross.md(C10·X4·X6), R4-academic.md(C-31·C-32), R5-industry.md(R5-07·R5-09·R5-10·R5-18·R5-23·R5-24), R6-eval-methods.md(R6-21·R6-25·R6-27·R6-29·R6-31·R6-33). 검증: V-R2(F1 80% 한정어), V-R3(X4 확인), V-R5(R5-23 원문 확인, R5-24 synthetic 한정)
- Building agents: When to fold subagents into your main agent loop — https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop (2026-10-22)
- Claude Code docs — https://code.claude.com/docs/en/workflows · https://code.claude.com/docs/en/goal · https://code.claude.com/docs/en/agent-teams
- Antigravity Goal command — https://antigravity.google/docs/commands/goal/ · Dynamic Workflows — https://antigravity.google/docs/dynamic-workflows/
- Kim et al., Towards a Science of Scaling Agent Systems — https://arxiv.org/abs/2512.08296 (preprint)
- AWS Builders' Library, Timeouts, retries, and backoff with jitter (2019)
- 내부 경험: 1인 개발자 하네스 운영 기록의 공개용 일반화. 자기 보고 로그
