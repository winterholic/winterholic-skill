---
name: agent-orchestration
topic: 단일·멀티·계획-실행·생성-평가·리드-워커·감독자·DAG·작업 큐·병렬·격리·라우팅·통합 구조의 선택과 각 구조의 금지 조건 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R2:D6·D8·D9·E4·E5·F1·F4, R3:C9·X4, R4:C-07·C-09·C-12·C-17·C-19·C-31·C-32, R5-09·R5-10·R5-18·R5-23·R5-24, R6-25·R6-27·R6-28, multi-agent-what-works, harness-cost-measurement
tags: [multi-agent, subagent, planner-executor, generator-evaluator, workflow, dag, parallelism, routing]
status: active
verification_note: 사실은 연구 파일과 V-R2·V-R4·V-R5 검증(2026-12-27)에서 가져왔다. R5-24 의 "전문가 설계 MAS 우위"는 synthetic dataset 한정이라는 V-R5 정정을 반영했다. R5-23 수치는 V-R5 가 원문으로 확인했다. 감독자·작업 큐 패턴의 금지 조건 일부는 근거 없는 내부 원칙이며 그렇게 표기했다.
revision_note: 2026-12-27 감사 반영: 원칙 2의 C-09에 ProgramBench·2개 모델 한정어를 붙였다. 원칙 5의 '실질은 컨텍스트 비공유와 저자 라벨 차단' 단정을 가능성으로 낮추고 서사 과제·초록·코드 리뷰 미검증을 밝혔다.
---

# 에이전트 오케스트레이션

## 핵심 한 줄
기본은 단일 에이전트다. 추가 에이전트는 컨텍스트 분리나 버릴 수 있는 병렬 탐색이 실제로 필요할 때만 쓰고, 어떤 구조를 고르든 쓰기는 한 곳으로 모으고 통합 지점에 검증을 둔다.

## 언제 이 hub 를 여나
- "이 작업을 서브에이전트 여러 개로 나눠야 해?"
- "플래너와 실행자를 분리하면 나아질까?"
- "리뷰어 에이전트를 따로 두면 자기 검토보다 나아?"
- "워크플로 스크립트로 짤까, 에이전트에게 맡길까?"
- "병렬로 돌리면 빨라지지 않아?"

## 핵심 원칙
1. **단일 에이전트가 기본값이다.** Anthropic Applied AI 글은 다수의 라우터·플래너·도메인 서브에이전트가 "doing work the model no longer needed done for it" 상태였다고 쓴다. 서브에이전트가 맞는 경우를 세 가지로 좁힌다: 측정된 컨텍스트 비대, 버릴 수 있는 병렬 fresh context, 도구 선택 실패나 지시 충돌 [R2:F1, 고객 사례 서술·통제 수치 없음]. 260개 구성 연구에서 SWE-bench Verified 는 모든 멀티에이전트 구성에서 −15%에서 −2% 사이로 떨어졌다 [R5-23, preprint, V-R5 원문 확인].
2. **나누려면 문제 유형이 아니라 컨텍스트 단위로 나눈다.** 문제 유형별 분할은 전달 과정에서 정보가 깎이는 "telephone game"이 된다 [R2:F1]. 한 연구에서 범용 서브에이전트는 성능을 떨어뜨렸고 태스크 특화 서브에이전트가 가장 안정적이었다 [R4:C-09, preprint, ProgramBench·Qwen/DeepSeek 2개 모델 한정, 반복 실행 미보고].
3. **쓰기는 단일 스레드, 읽기만 병렬.** Codex 문서도 쓰기 병렬은 주의하고 읽기 위주 병렬을 권한다 [R3:C9]. 기존 코퍼스의 결론과 같다([[multi-agent-what-works]]).
4. **통합 지점에 검증이 없으면 오류가 전파된다.** 멀티에이전트 득실은 과업 구조 정렬에 달렸고, 중앙 검증이 없으면 오류가 퍼진다. 병렬화 가능한 금융 추론에서는 +80.8%, 순차 계획에서는 −70%까지 갈렸다 [R5-23].
5. **생성자와 평가자 분리의 실질은 컨텍스트 비공유와 저자 라벨 차단일 가능성이 있다.** 블라인드 평가에서는 자기선호가 사라졌고 "내 것" 라벨만으로 점수가 양방향으로 움직였다는 결과가 있다. 다만 서사 제약 선택 과제이고 초록 수준만 확인했으며 코드 리뷰에서는 검증되지 않았다 [R4:C-19, preprint 초록, EMNLP Findings 표기는 arXiv comment 기준]. 진화 에이전트는 자기 수정 효과는 어느 정도 예측했지만 회귀에는 거의 눈멀었다 [R4:C-12, AHE v1 부터 있던 내용]. 회귀 판정은 외부 평가가 맡는다.
6. **계획 단계의 가치는 모델 tier 에 따라 다르다.** planning 은 약한 모델에서 생존 장치, 강한 모델에서 비용 절감 장치였다 [R4:C-07]. 강한 모델로 SWE형 이슈를 고칠 때 복잡한 하네스의 한계 이득은 줄었다 [R4:C-09].
7. **동시성은 공짜가 아니다.** Agent teams 는 단일 세션보다 토큰을 "significantly more" 쓴다 [R2:D8]. 서브에이전트를 하위 모델로 고정하면 토큰과 벽시계가 줄었다는 실측이 있다([[harness-cost-measurement]]). 시간 신호를 주면 소규모 팀이 단일 에이전트보다 빨리 끝났다는 Opus 5.5 가이드 [R2:E4]와 fan-out 이 벽시계로 빠르지 않았다는 쿡북 실측은 조건이 다르다. 둘 다 조건부로 읽는다.

## 패턴별 선택과 금지 조건

| 패턴 | 쓸 때 | 쓰지 말아야 할 조건 |
|---|---|---|
| 단일 에이전트 | 기본값. 순차 의존이 강한 코딩·수정 작업 | 측정된 컨텍스트 비대가 있거나 지시가 서로 충돌해 도구 선택이 무너질 때 [R2:F1] |
| 멀티에이전트(일반) | 병렬화 가능한 분해와 중앙 검증이 함께 있을 때 [R5-23] | 순차 계획 과업, 단일 baseline 이 이미 강할 때, 통합 검증이 없을 때. 자동 생성 MAS 는 CoT-SC 보다 일관되게 못하고 비용은 최대 10배였다 [R5-24] |
| 계획-실행 분리 | 약한 실행 모델, 장기 작업, 실행 전 사람 승인이 필요한 계획 | 짧은 과업, 강한 모델의 SWE형 수리 [R4:C-07·C-09] |
| 생성-평가 분리 | 현재 모델이 혼자 안정적으로 못 하는 과업, 회귀 판정 | 모델이 혼자 잘하는 과업. 종료 조건 없는 리뷰 루프(한 PR 이 50회 이상 리뷰 라운드를 돈 사례) [R2:F4]. 평가자에게 저자 라벨이 보일 때 [R4:C-19] |
| 리드-워커(오케스트레이터-워커) | 넓은 탐색을 여러 fresh context 로 나누고 리드가 종합 | 문제 유형별 분할, 워커끼리 쓰기 공유. BrowseComp 에서 서브에이전트 이득은 단일 최선 대비 +2.8%로 작았다 [R5-18, 벤더 자사 벤치] |
| 감독자(read-only auditor) | 장기 작업에서 완료 주장을 환경 직접 검사로 확인 [R4:C-17] | 토큰이 빠듯할 때(auditor 가 토큰의 19–38% 차지), 짧은 분석형 과업(회귀 관찰) [R4:C-17] |
| DAG·워크플로 스크립트 | 단계가 미리 정해지고 일부는 결정론적 노드일 때. Claude Code 는 "A workflow moves the plan into code" [R2:D9], Stripe blueprint [R5-10] | 단계를 실행 전에 알 수 없을 때, 실행 중 사용자 입력이 필요할 때(Claude Code workflow 는 실행 중 입력 없음) [R2:D9] |
| 작업 큐 | 서로 독립적인 작업 항목이 많고 워커가 꺼내 처리 | 항목 사이 의존이 촘촘할 때, 작업이 멱등이 아닐 때(재시도 시 중복 부작용) [R6-28, 내부 원칙] |
| 병렬 실행 | 읽기 위주 탐색, 독립 하위 질문 | 속도만 기대하고 측정이 없을 때, 같은 파일·상태를 쓸 때 [R3:C9] |
| 격리(worktree·sandbox·fresh context) | 실험적 변경, 위험 명령, 다른 에이전트 궤적에 오염되면 안 되는 검증 | 병합 비용이 격리 이득보다 클 때(내부 원칙, 정량 근거 없음) |
| 모델 라우팅 | 탐색·요약 같은 하위 작업을 싼 모델로 | 판단이 핵심인 작업을 tier 맞춤 없이 약한 모델로. 같은 스킬이 약한 모델에서 효과를 잃었다 [R4:C-13] |
| 통합(결과 병합) | 여러 워커 결과를 하나로 | 중앙 검증 없이 단순 이어붙이기 [R5-23] |

사용자별로 에이전트를 붙인 팀은 모든 환경에서 단일 coordinator 보다 집단 성과가 나빴다 [R4:C-31]. 다만 다중 사용자·상충 목표 설정이라 단일 사용자 서브에이전트에 바로 옮길 수 없다.

## 결정 규칙
1. 단일 에이전트로 먼저 돌리고 실패 원인을 잰다. 컨텍스트 비대가 원인일 때만 분리를 검토한다 → [[harness-cost-measurement]]
2. 분리한다면 컨텍스트 단위로 나누고, 워커는 좁은 역할로 둔다 → [[subagent-context-inheritance]]
3. 쓰기 권한은 한 에이전트에만 준다 → [[multi-agent-what-works]]
4. 결과를 합치는 지점에 결정론적 검사나 독립 평가자를 둔다 → [[generator-evaluator-separation]]
5. 단계가 고정적이면 스크립트로 옮기고 루프 상한과 재개 경로를 둔다 → [[state-engineering]], 런타임 한도는 [[claude-code]]
6. 사용자 하네스가 서브에이전트·팀 사용에 명시 요청을 요구한다면 그 정책이 우선이다. 이는 런타임 기능이 아니라 사용자 하네스 정책이다.

## 적용하지 말아야 할 조건
- 벤더 고객 사례(약 2배 빠름 등)를 통제 실험처럼 인용하지 않는다 [R2:F1].
- 멀티에이전트 실패를 "모델 한계"로만 읽지 않는다. 실패 분류는 시스템 설계, 에이전트 간 불일치, 과업 검증 세 범주로 나눌 수 있다 [R6-25, preprint].
- 서브에이전트 안에서 다시 디스패치한 검증이 실제로 실행됐는지 확인 없이 믿지 않는다 → [[fake-multi-agent-verification]]

## 측정 지표
- 단일 대비 해결률과 해결 과업당 토큰·벽시계
- 통합 단계에서 잡힌 오류 수와 놓친 오류 수
- 평가 루프 라운드 수(상한 대비)
- 동시 실행 수와 그때의 비용

## 관련 자료
- [[multi-agent-what-works]] — 쓰기 단일 스레드, 멀티에이전트가 되는 조건(정본)
- [[orchestrator-worker-effort-scaling]] — 오케스트레이터-워커 실무 교훈
- [[generator-evaluator-separation]] — 평가 방식 선택 기준(정본)
- [[subagent-context-inheritance]] — 서브에이전트가 무엇을 물려받나
- [[subagents]] — 서브에이전트 컴포넌트
- [[orchestration-failure-family]] — 오케스트레이션 실패 안티패턴 계열
- [[fake-multi-agent-verification]] — 가짜 다중 검증
- [[claude-code]], [[codex]], [[antigravity]] — 동시성 한도·워크플로 런타임 사실
- [[reliability-recovery]] — 재시도는 한 층에서만, 실패 격리

## 출처
- Building agents: When to fold subagents into your main agent loop (2026-10-22): https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop (R2:F1)
- Claude Code Sub-agents, Agent teams, Workflows 문서 (R2:D6·D8·D9): https://code.claude.com/docs/en/sub-agents, https://code.claude.com/docs/en/workflows
- Prompting Claude Opus 5.5, Fable 5.2 (R2:E4·E5), Rethinking Claude Code best practices (R2:F4)
- Codex Subagents (R3:C9), Antigravity Dynamic Workflows (R3:X4)
- arXiv preprint 2609.20804, 2609.32459, 2604.25850, 2608.01964, 2608.18091, 2610.00583, 2611.23283 (R4)
- Kim et al. arXiv 2512.08296 v3 (R5-23), Jwalapuram et al. arXiv 2606.13003 (R5-24), Lance Martin "Harnessing Claude's intelligence" (R5-18), Stripe Minions Part 2 (R5-10)
- MAST arXiv 2503.13657 (R6-25), Stripe Idempotent requests (R6-28)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R2-anthropic.md, R4-academic.md, R5-industry.md, R6-eval-methods.md, V-R5.md
