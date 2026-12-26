---
name: autonomous-execution
topic: 목표 유지, 성급한 완료와 무한 루프라는 두 방향의 조기 종료 실패, 완료 기준·실행 예산·안전 에스컬레이션, 네이티브 goal 과 외부 관리 선택 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: R2:A6·B4·B10·D10·D17·E3·E4, R3:C10·X6, R4:C-18, R5-07·R5-09·R5-17·R5-22, R6-33, loop-engineering
tags: [goal, premature-termination, infinite-loop, stop-condition, budget, escalation, long-running]
status: active
verification_note: 사실은 연구 파일과 V-R2·V-R3·V-R4·V-R5 검증(2026-12-27)에서 가져왔다. C-18 은 Claude Sonnet 5 가 부분적으로 증거에 따라 멈췄다는 예외(V-R4)를 반영했다. R5-22 의 effort 분할 우위는 원문이 "큰 차이 없음"이라 적어 근거로 쓰지 않았다(V-R5). 런타임 /goal 동작은 claude-code 프로파일이 정본이다.
revision_note: 2026-12-27 감사 반영: 핵심 한 줄에 '장기·무인 실행에서는' 범위를 붙이고 짧은 대화형 작업 제외 조건을 추가했다. stop-hook-promotion-criteria 라벨을 '대체됨(역사 자료)'으로 고쳤다.
---

# 자율 실행

## 핵심 한 줄
자율 실행의 실패는 두 방향이다. 너무 일찍 "끝났다"고 하거나, 끝없이 돈다. 장기·무인 실행에서는 두 방향 모두 프롬프트가 아니라 하네스가 막아야 하며, 완료 기준은 대화 밖에서 검증 가능해야 한다.

## 언제 이 hub 를 여나
- "/goal 을 걸었는데 덜 끝난 채로 완료라고 해."
- "에이전트가 같은 도구를 계속 부르면서 안 멈춰."
- "밤새 돌릴 때 비용 상한을 어떻게 걸어?"
- "자율로 돌리면서도 위험한 건 나한테 물어보게 하려면?"
- "런타임의 /goal 을 쓸까, Stop hook 이나 스크립트로 직접 관리할까?"

## 핵심 원칙
1. **목표 텍스트가 곧 완료 기준이다.** Codex 는 goal 텍스트를 첫 프롬프트이자 완료 기준으로 쓰고 Outcome·Constraints·Verification 세 요소를 권한다 [R3:C10]. 완료 기준이 모호하면 어떤 루프도 언제 멈출지 모른다.
2. **성급한 완료는 흔하고, 외부화된 상태와 검증 게이트로 막는다.** Anthropic 은 나중 세션 에이전트가 진행 흔적만 보고 "declare the job done" 하는 현상을 보고했다. 대책은 전부 failing 으로 시작하는 기능 목록과 검증 뒤에만 통과로 바꾸는 규칙이다 [R5-17]. LangChain 은 종료 직전 검증을 강제하는 체크리스트를 넣었다 [R5-22, 단일 벤치·개별 기여 미측정]. Haiku 5.5 는 low·medium effort 에서 검사 없이 완료를 보고하는 경향이 공식 가이드에 있다 [R2:A6]. Opus 5.5 가이드는 텍스트만 있는 end_turn 을 완료 증거로 보지 말라고 한다 [R2:E3].
3. **무한 루프는 횟수·무출력 상한으로 끊는다.** Factory 는 가시 출력 없는 턴 3회에 정지, 동일 도구 호출 3회에 nudge, 6회에 정지한다 [R5-07, 효과 수치 없음]. Stripe 는 CI 를 최대 2회만 돈다 [R5-09]. LangChain 은 파일별 편집 횟수로 루프를 감지했다 [R5-22]. Claude Code 의 Stop hook 은 도구 호출 없이 8회 연속 block 하면 무시된다 [R2:D10].
4. **정지 규칙은 프롬프트가 아니라 하네스가 강제해야 증거를 따른다.** 프롬프트 규칙과 예산 문구는 정지 시점만 옮겼다. 에이전트는 실패한 소스 결과를 97–100% "쓸모없다"고 판단하면서도 그 판단으로 멈추지 않았다. 하네스가 "연속 5회 무용 판단 시 답하라"를 강제했을 때만 정지가 증거를 따랐다 [R4:C-18, preprint·사전등록 재현]. 예외로 Claude Sonnet 5 는 일부 조건에서 부분적으로 증거에 따라 멈췄다.
5. **진행을 막는 정지 조건과 완료를 막는 게이트는 다르다.** Fable 5.2 가이드는 "stop and review at the first error" 같은 조건이 자율 작업을 막는다며 필요 없는 정지 조건을 줄이라고 한다. 동시에 위험하거나 되돌릴 수 없는 행동의 확인 단계는 유지하라고 한다 [R2:B4]. 완료 선언 전 검증은 유지하고, 진행 중 멈춤 조건은 줄인다.
6. **예산은 하네스가 강제하고, 모델에게 보여줄지는 모델별로 정한다.** Opus 5.5 멀티에이전트에 경과 시간 신호를 주자 소규모 팀이 더 빨리 끝났다. 예산은 advisory 이고 하드 정지는 자체 타임아웃이 맡는다 [R2:E4]. 반면 Fable 5 에서는 잔량 카운트다운이 작업 축소를 유발했다 [R2:B10]. 비용 상한 자체는 모델과 무관하게 하네스 몫이다.
7. **안전 에스컬레이션은 자율성과 별개 축이다.** Claude Code auto mode 는 3회 연속 또는 총 20회 차단되면 사용자 승인으로 넘어간다 [R2:D17]. 한 세션이 신뢰 불가 입력, 민감 데이터, 외부 상태 변경을 모두 필요로 하면 자율 운영을 하지 말고 감독을 두라는 Rule of Two 가 있다 [R6-33].
8. **네이티브 goal 은 판정 범위가 좁다.** Claude Code `/goal`은 세션 범위 prompt 기반 Stop hook 의 래퍼이고, 작은 빠른 모델이 대화에 드러난 것만 보고 판정한다. 명령을 실행하거나 파일을 읽지 않는다. 조건에 "or stop after 20 turns" 같은 상한을 넣으라고 권한다 [R2:D10]. Antigravity `/goal`은 반복 상한이 없다 [R3:X6]. 런타임별 세부는 [[claude-code]], [[antigravity]], [[codex]]가 정본이다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 완료 여부를 대화 내용만으로 판정 가능하고 상한을 걸 수 있음 | 런타임 네이티브 goal. 조건에 턴 상한 포함 | [[claude-code]] |
| 완료 판정에 명령 실행·파일 검사가 필요 | 외부 관리(검증 명령을 돌리는 Stop hook, 워크플로 스크립트, 루프 스크립트) | [[loop-engineering]], [[enforcement-placement-and-promotion]] |
| 여러 세션·밤샘 실행 | 진행 파일 기반 외부 상태와 비용 상한, 재개 경로 | [[state-engineering]] |
| 에이전트가 검증 없이 완료 보고 | 완료 전 검증 게이트. 하위 모델이면 검증 지시도 추가 | [[completion-verification-family]], [[model-adaptive-harness]] |
| 같은 행동 반복 | 반복 횟수·무출력 guard 와 전략 전환 또는 보고 | [[loop-and-a-dream]] |
| 자율 작업이 자주 멈추고 확인을 구함 | 진행 정지형 조건을 줄이고 비가역 확인만 유지 | [[claude-fable-5-2]] |
| 위험·비가역 행동 포함 | deny rule·sandbox 로 막고 사람 확인을 남김 | [[trust-security]] |
| Stop hook 규칙을 언제 만들까 | 승격 기준에 따라 판단 | [[enforcement-placement-and-promotion]] |

## 적용하지 말아야 할 조건
- 반복 상한 없는 goal 루프를 비용 상한 없이 돌리지 않는다 [R3:X6].
- 네이티브 `/goal` 판정을 실제 검증으로 착각하지 않는다. 판정자는 대화에 드러난 것만 본다 [R2:D10].
- "정지 조건을 줄이라"를 완료 전 검증 제거로 읽지 않는다 [R2:B4].
- 고정 정지 임계를 회복이 늦게 오는 작업에 그대로 쓰지 않는다. 임계 5는 회복 분포에 맞춘 값이라 회복 직전에 포기할 수 있다 [R4:C-18].
- effort 를 최고로 올리면 자율 실행이 나아진다고 가정하지 않는다. 한 벤치에서 xhigh 단독은 timeout 때문에 high 보다 낮았다 [R5-22].
- Stripe 처럼 권한 확인 없이 돌리려면 격리가 먼저다 [R5-09].
- 사람이 지켜보는 짧은 대화형 작업에 장기 실행용 하네스 장치(Stop hook 강제 지속, 외부 상태 머신)를 일괄로 걸지 않는다. 이런 작업은 지시와 사람 확인으로 충분할 때가 많다.

## 측정 지표
- 거짓 완료율과 미완료 상태에서의 종료 비율
- 루프 guard 발동 횟수와 발동 뒤 회복률
- 실행당 비용·벽시계와 상한 도달 비율
- 사람 에스컬레이션 횟수와 그중 실제로 필요했던 비율
- Stop hook block 횟수(상한 대비)

## 관련 자료
- [[loop-engineering]] — 루프 설계 담론과 근거
- [[loop-and-a-dream]] — while 루프에 LLM 만 넣은 구조의 실패
- [[completion-verification-family]] — 성급한 완료·검증 위장 안티패턴 계열
- [[enforcement-placement-and-promotion]] — Stop hook 승격과 강제 위치
- [[stop-hook-promotion-criteria]] — 이전 승격 기준(대체됨, 역사 자료)
- [[pretooluse-fact-forcing-gate]] — 사실 수집 강제 게이트
- [[state-engineering]] — 완료 상태를 검증 결과로만 바꾸는 법
- [[claude-code]], [[codex]], [[antigravity]] — goal·persistent mode 런타임 사실
- [[getting-started-with-loops-anthropic-2026-07-07]] — 공식 loops 자료 발췌

## 출처
- Claude Code "Keep Claude working toward a goal", Hooks guide (R2:D10): https://code.claude.com/docs/en/goal, https://code.claude.com/docs/en/hooks-guide
- Claude Code Permission modes (R2:D17), Prompting Claude Haiku 5.5·Opus 5.5·Fable 5·Fable 5.2 (R2:A6·B4·B10·E3·E4)
- Codex Long-running work https://learn.chatgpt.com/docs/long-running-work.md (R3:C10), Antigravity Goal command https://antigravity.google/docs/commands/goal/ (R3:X6)
- arXiv preprint 2610.06191 "Judged Useless, Queried Anyway" (R4:C-18)
- Factory https://factory.com/news/frontier-harness (R5-07), Stripe Minions (R5-09), Anthropic Effective harnesses (R5-17), LangChain https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering (R5-22)
- Meta Agents Rule of Two (R6-33)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R2-anthropic.md, R3-openai-cross.md, R4-academic.md, R5-industry.md, V-R4.md, V-R5.md
