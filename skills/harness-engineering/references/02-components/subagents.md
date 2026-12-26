---
name: subagents
topic: 서브에이전트와 멀티에이전트 실행 — 언제 나누고, 어떤 형태로, 무엇을 감수하는가
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/sub-agents · https://code.claude.com/docs/en/workflows · https://code.claude.com/docs/en/agent-teams (원문 .md 직접 수신, 2026-12-27) · R2:F1 · R5-23 · R5-24
tags: [subagents, multi-agent, fork, dynamic-workflows, agent-teams, delegation, model-routing, file-ownership, concurrency]
status: revised-2026-12-27
revision_note: 전면 개정·확장. "독립 컨텍스트, parent 히스토리 안 봄" 본문과 이를 덮던 경고를 삭제하고 상속 사실은 subagent-context-inheritance로 넘겼다. single vs multi 판별, 실행 형태 선택(fork·Dynamic Workflows·agent teams), 오케스트레이션 설계 요소, 병렬화가 빠르지도 싸지도 않을 수 있다는 근거를 추가했다. 사용자 셋업의 agent-teams 13개 명령 목록은 제거했다. 2026-12-27 감사 반영: 동시·중첩·워크플로 한도 수치를 claude-code 링크로 바꿨다(A2#5).
verification_note: Claude Code 공식 문서 3종과 CHANGELOG는 2026-12-27 원문 대조. 학술 수치(R5-23, R5-24, R4:C-09)는 preprint이며 V-R5·V-R4 검증 범위를 따른다.
---

# Subagents: 서브에이전트와 멀티에이전트 실행

## 핵심 한 줄
기본값은 메인 루프 하나다. 나누는 이득은 "버려도 되는 대량 탐색"과 "통합 비용이 낮은 독립 작업"에서만 비용을 넘는다. 병렬화는 토큰을 늘리고, 벽시계 시간도 줄지 않을 수 있다.

## 1. 먼저 결정할 것: 나눌 것인가

### 근거가 가리키는 방향
| 근거 | 내용 | 등급과 한계 |
|---|---|---|
| Anthropic Applied AI, 2026-10-22 | 서브에이전트를 줄이고 점진 공개된 컨텍스트·도구를 쓰면 품질을 올리면서 비용·지연을 줄일 수 있다. 다수 구조가 "모델이 더는 필요로 하지 않는 일"을 하고 있었다. 유지할 경우는 셋이다: 측정된 컨텍스트 비대, 버려도 되는 병렬 fresh context, 도구 선택 실패나 지시 충돌. 분할은 문제 유형이 아니라 컨텍스트 기준으로 하라("telephone game" 경고) | Official Eng/Blog. 고객 사례 서술이고 통제 실험 수치는 없다 [R2:F1, V-R2 #15] |
| 서브에이전트 세금 실측 | 서브에이전트 2개만으로 토큰 2.6배(Opus), 5.9배(Fable 5). 이 측정에서 벽시계가 순차 실행보다 빨랐던 구성은 없었다. 서브에이전트 모델을 Haiku로 고정하면 토큰 −37% | 독립 측정 1건, 단일 과제 [[harness-cost-measurement]] §5 |
| Kim 외, arXiv 2512.08296 | 260개 구성에서 MAS 득실은 과업 구조에 달렸다. 병렬 분해형 금융 추론은 최대 +80.8%, 순차 계획은 최대 −70%. **SWE-bench Verified에서는 모든 MAS 구성이 −15%에서 −2% 사이로 하락**했다. 중앙 검증이 없으면 오류가 전파된다 | preprint. 추론 토큰을 맞춘 연구 하네스 조건이다 [R5-23, V-R5 confirmed] |
| Jwalapuram 외, arXiv 2606.13003 | 자동 생성 MAS는 CoT-Self-Consistency보다 일관되게 못하면서 비용은 최대 10배다. "전문가 설계 MAS가 자동 생성보다 낫다"는 저자들의 진단용 synthetic 데이터셋에서만 보인 결과다 | preprint. 코딩 에이전트가 아닌 추론 과제 [R5-24, V-R5 partially] |
| arXiv 2609.32459 | 태스크 특화 서브에이전트는 +5.91/+4.46pt로 안정적 이득, 범용 서브에이전트는 성능을 떨어뜨렸다 | preprint. ProgramBench, 2개 모델 한정 [R4:C-09, V-R4 #7] |
| Claude Code agent teams 문서 | 팀은 조정 오버헤드가 있고 단일 세션보다 토큰을 훨씬 많이 쓴다. 순차 작업, 같은 파일 편집, 의존성이 많은 작업은 단일 세션이나 서브에이전트가 낫다 | Official Doc, 2026-12-27 확인 |

벤치마크 하락폭을 실사용 성능으로 옮기지는 않는다. 다만 독립 근거 여러 개가 같은 방향이다. 코딩처럼 순차 의존과 공유 상태가 많은 작업에서 "더 많은 에이전트 = 더 나은 결과"를 기본 가정으로 두지 않는다.

### 판별법: 독립 실행 가능한가, 통합 비용이 큰가
아래 질문에 "예"가 많을수록 나누는 쪽이 유리하다.

| 질문 | 예라면 | 아니오라면 |
|---|---|---|
| 각 조각의 입력이 다른 조각의 출력 없이 정해지는가 | 병렬 가능 | 순차 의존. 파이프라인이거나 단일 루프 |
| 각 조각이 서로 다른 파일·자원을 쓰는가 | 소유권 분리 가능 | 같은 파일 편집은 덮어쓰기 위험 |
| 조각의 결과를 사람이나 스크립트가 기계적으로 합칠 수 있는가 | 통합 비용 낮음 | 판단형 종합이 필요하면 통합이 병목 |
| 각 결과를 독립적으로 검증할 수 있는가(테스트, 스키마, 출처) | 실패를 조각 단위로 격리 | 오류가 종합 단계로 전파된다 |
| 중간 산출물이 메인에 필요 없는 대량 출력인가 | 격리 이득 큼 | 결론만 짧다면 위임 비용만 남는다 |
| 조각끼리 토론이나 상호 반박이 필요한가 | agent teams 후보(실험 기능) | 필요 없으면 단순 fan-out |

대표 사례: 수백 파일에 같은 검사를 돌리는 감사, 출처를 서로 대조하는 조사, 독립 관점 리뷰는 독립 실행형이다. 한 기능의 설계와 구현과 테스트, 공유 스키마 변경, 하나의 복잡한 버그 추적은 통합 비용이 높다.

## 2. 실행 형태 고르기
Claude Code 공식 문서는 차이를 "누가 계획을 쥐는가"로 정리한다 [Official Doc · workflows §When to use a workflow · 2026-12-27].

| 형태 | 계획 보유자 | 중간 결과 위치 | 규모 | 쓸 때 |
|---|---|---|---|---|
| 메인 루프 | Claude | 메인 컨텍스트 | 단일 | 왕복이 잦거나 단계가 컨텍스트를 공유할 때, 지연이 중요할 때 |
| non-fork 서브에이전트 | Claude, 턴 단위 | 메인 컨텍스트(요약만) | 턴당 몇 개 | 대량 출력 격리, 도구·권한 제한, 요약만 필요한 자기완결 작업 |
| fork | Claude | 메인(최종 결과만) | 소수 | 다시 설명하기엔 배경이 너무 많고 중간 작업만 감추고 싶을 때 |
| Dynamic Workflows(Workflow 도구) | 스크립트 | 스크립트 변수 | 수십에서 수백 | 대규모 감사·이관, 교차 검증 조사, 오케스트레이션 재실행이 필요할 때 |
| agent teams | 리드 에이전트 | 공유 태스크 목록 | 소수의 장기 동료 | 동료끼리 발견을 공유하고 반박해야 할 때. 실험 기능이고 기본 꺼짐 |
| 별도 세션 | 사람 | 각 세션 | 임의 | 사람이 직접 병렬 worktree를 운영할 때 |

Dynamic Workflows는 계획을 코드로 옮긴다. 메인 컨텍스트에는 최종 답만 남고, 독립 에이전트끼리 적대적 리뷰를 시키는 품질 패턴을 반복 가능하게 만든다. 대가도 명시돼 있다. 한 번의 실행이 대화로 같은 일을 할 때보다 토큰을 훨씬 많이 쓸 수 있고, 실행 중에는 사용자 입력을 받지 않는다. 25개 넘는 에이전트나 예상 150만 토큰 초과 시 경고가 뜨지만 멈추지는 않는다 [Official Doc · workflows §Cost]. Antigravity의 Dynamic Workflows는 Python 스크립트 기반의 같은 범주다([[antigravity-skills-and-workflows-migration]]).

"서브에이전트는 깨끗한 컨텍스트"는 절반만 맞다. non-fork도 CLAUDE.md 전 계층, git status, 선로딩 스킬을 받는다. fork는 대화 전체를 받는다. 확정 표는 [[subagent-context-inheritance]]가 정본이다.

## 3. 오케스트레이션 설계 요소
나누기로 했다면 아래 항목을 각각 정한다. 하나라도 비어 있으면 통합 단계에서 비용이 터진다. 실패 사례 묶음은 [[orchestration-failure-family]], 영역 지도는 [[agent-orchestration]].

- **위임 메시지.** non-fork는 대화를 보지 못한다. 목표, 소유 범위, 산출물 형식과 경로, 완료 기준, 하지 말 것을 프롬프트에 넣는다. 서브에이전트에 꼭 닿아야 하는 규칙은 위임 프롬프트에 다시 쓰라고 공식 문서가 권한다.
- **모델 라우팅.** 서브에이전트 `model` 필드, 워크플로 단계별 모델 지정, `effort`로 단계마다 고른다. 탐색·수집 단계는 작은 모델이 비용을 크게 줄인다(Haiku 고정 −37%, [[harness-cost-measurement]]). 검증과 종합은 강한 모델에 둔다. 모델별 위임 성향은 [[claude-opus-sonnet-5-6]], [[claude-fable-5-2]]를 본다.
- **작업·파일 소유권.** 조각마다 쓰기 가능한 파일 집합을 겹치지 않게 지정한다. 겹칠 수밖에 없으면 `isolation: worktree`로 격리하고 병합을 별도 단계로 둔다. agent teams 문서도 같은 파일을 두 동료가 편집하면 덮어쓴다고 경고한다. 쓰기는 한 주체로 두고 나머지는 판단만 기여하게 하는 편이 안정적이다([[multi-agent-what-works]]).
- **의존성과 DAG.** 의존이 있는 조각은 순차 파이프라인으로, 없는 조각만 병렬로 둔다. 워크플로의 `parallel()`과 `pipeline()`이 이 구분을 코드로 강제한다.
- **동시성 한도.** Claude Code 서브에이전트 동시 실행·중첩 깊이·워크플로 동시 수의 현행 기본값은 [[claude-code]]에 둔다. 워크플로 에이전트와 팀원은 서브에이전트 동시 한도에 들지 않는다. 한도는 상한일 뿐 권장치가 아니다. agent teams 문서는 3에서 5명으로 시작하라고 권한다.
- **결과 종합.** 반환 형식을 스키마로 고정하고, 종합은 한 주체가 한다. 판단형 종합이 필요하면 별도 검증 단계를 둔다. 평가 분리의 조건은 [[generator-evaluator-separation]].
- **통합 비용.** 조각 수가 늘면 종합 입력도 늘고, 상충 결과를 조정하는 비용이 생긴다. 이 비용이 조각 실행 절감보다 크면 나누지 않는다.
- **실패 전파.** 중앙 검증이 없으면 한 조각의 오류가 종합 결과로 번진다(R5-23). 에이전트 사망은 정상 경로로 다룬다. 실패 조각을 걸러 내고 생존 수를 보고하며, 빠진 각도를 결과에 명시한다.
- **통신 오버헤드.** 문제 유형별로 쪼개면 요약이 여러 번 전달되며 손실된다(telephone game). 동료 간 메시지가 늘수록 조정 비용도 는다.
- **워커 수명주기.** 메인에서 띄운 커스텀 서브에이전트는 기본 background로 시작한다. 완료된 서브에이전트는 `SendMessage`로 이름이나 ID를 지정해 전체 이력을 유지한 채 재개할 수 있다. `maxTurns`에 걸리면 부분 출력으로 표시된다. 워크플로는 같은 세션에서 재개된다. 팀원은 세션을 나갔다 오면 멈춘 상태로 남는다.
- **감독자 신뢰성.** 리드가 기다리지 않고 직접 구현을 시작하거나, 팀원이 완료 표시를 빠뜨려 의존 작업이 막히는 사례가 공식 문서의 알려진 한계에 있다. 워커의 "완료" 보고는 주장일 뿐이다. 파일, 테스트, 출처 같은 증거로 확인한다([[fake-multi-agent-verification]]).

## 4. 모델이 스스로 위임하는 성향
같은 하네스라도 모델에 따라 위임량이 다르다. 이는 모델 특성이지 런타임 기능이 아니다.
- 공식 프롬프팅 문서: Opus 4.6은 서브에이전트를 과하게 쓰는 경향이 강하고, Opus 5도 이전 모델보다 쉽게 위임한다 [R1a:C8].
- Fable 5.2: 최소 도구와 짧은 과제에서는 거의 위임하지 않지만, 위임을 권하는 제품 프롬프트가 있으면 적극 위임한다. 도구 설명에 서브에이전트 비용을 적으면 서브에이전트 수가 약 절반으로 줄었다(벤더 내부 측정) [R2:E5].
- 같은 가이드는 "상시 위임 지시"를 이전 모델용 하네스의 재검토 대상 7종 중 하나로 꼽는다 [R2:B1, V-R2 #5].

따라서 CLAUDE.md나 스킬에 "항상 서브에이전트로" 같은 상시 지시를 두지 않는다. 위임 조건을 쓰거나 비용을 알려 주는 쪽이 모델 교체에 강하다.

## 언제 이 컴포넌트를 쓰지 않는가
- 작업이 순차 의존이거나 같은 파일을 여러 조각이 고쳐야 할 때.
- 결론이 짧고 중간 탐색도 작아서 격리 이득이 없을 때. 위임 메시지 작성과 컨텍스트 재수집 비용만 남는다.
- 지연이 중요하거나 사용자와 왕복이 잦을 때. non-fork는 컨텍스트를 새로 모아야 한다.
- 이미 대화에 있는 내용에 대한 질문. 공식 문서는 서브에이전트 대신 `/btw`를 권한다.
- "검증을 독립시키고 싶다"만이 이유일 때. 같은 모델의 서브에이전트가 같은 CLAUDE.md를 받으면 독립성이 생각보다 약하다. 검증 독립성 설계는 [[generator-evaluator-separation]]을 먼저 본다.
- 비용 상한이 빡빡할 때. 토큰이 배수로 늘 수 있으므로 작은 조각으로 먼저 재본다.

## 관련 자료
- [[subagent-context-inheritance]]: 무엇이 실제로 넘어가는가(정본)
- [[agent-orchestration]] · [[orchestration-failure-family]] · [[harness-decision-framework]]
- [[multi-agent-what-works]] · [[harness-cost-measurement]] · [[orchestrator-worker-effort-scaling]]
- [[generator-evaluator-separation]] · [[fake-multi-agent-verification]] · [[harness-academic-literature-2026]]
- [[claude-code]] · [[capability-matrix]] · [[antigravity-subagents-mcp-permissions]]

## 출처
- Create custom subagents, https://code.claude.com/docs/en/sub-agents (원문 .md, 2026-12-27): 서브에이전트 vs 메인 선택, 동시 실행·중첩 한도, fork, resume, background 기본값
- Dynamic workflows, https://code.claude.com/docs/en/workflows (원문 .md, 2026-12-27): 형태 비교표, 동시 16, 1,000회, 비용 경고
- Agent teams, https://code.claude.com/docs/en/agent-teams (원문 .md, 2026-12-27): 실험 기능, 토큰 비용, 팀 크기, 알려진 한계
- Claude Code CHANGELOG 2.1.349: 동시 서브에이전트 기본값 변경 (2026-12-27 확인, 값은 [[claude-code]])
- Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop (2026-10-22) [R2:F1, V-R2 #15]
- Kim 외, Towards a Science of Scaling Agent Systems, arXiv 2512.08296v3 (preprint) [R5-23, V-R5]
- Jwalapuram 외, The Illusion of Multi-Agent Advantage, arXiv 2606.13003 (preprint) [R5-24, V-R5]
- Beyond the Model, arXiv 2609.32459 (preprint) [R4:C-09, V-R4 #7]
- Prompting best practices, Prompting Claude Fable 5.2 [R1a:C8, R2:E5, R2:B1]
- 연구 기록: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/
