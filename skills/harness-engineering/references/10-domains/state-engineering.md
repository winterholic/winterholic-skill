---
name: state-engineering
topic: 작업 상태를 대화 밖에 두고 checkpoint·event log·artifact·멱등성·대조·재개·인계로 관리하는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: R2:D9·E3·F2, R3:X4, R4:C-17, R5-15·R5-17·R5-20, R6-22·R6-27·R6-28·R6-29·R6-30·R6-31, living-docs-governance
tags: [external-state, checkpoint, event-log, idempotency, reconciliation, resume, handoff]
status: active
verification_note: 사실은 R2·R4·R5·R6 연구 파일과 V-R2·V-R4·V-R5 검증(2026-12-27)에서 가져왔다. R5-17 발표일은 V-R5 가 2025-11-26 으로 확정했다. "진행 상태와 프로세스 상태 분리"는 내부 원칙이며 직접 실험 근거는 없다.
---

# 상태 엔지니어링

## 핵심 한 줄
장기 작업의 상태는 모델의 기억이 아니라 대화 밖 파일과 저장소에 둔다. 완료 상태는 검증 결과로만 바꾸고, 진행 상태와 프로세스 상태는 따로 기록한다.

## 언제 이 hub 를 여나
- "세션이 끊기면 에이전트가 어디까지 했는지 잃어버려."
- "다음 세션 에이전트가 이미 끝났다고 착각해."
- "재시도했더니 같은 작업이 두 번 실행됐어."
- "checkpoint 가 있으니 git 커밋은 덜 해도 되지?"
- "인계 문서를 쓰는 게 나아, compaction 에 맡기는 게 나아?"

## 핵심 원칙
1. **작업 상태는 대화 밖에 명시적으로 둔다.** 장기 작업 상태를 대화 밖 기록으로 두고, fresh context 실행자와 read-only 검사자가 확인한 사실만 반영하자 한 모델이 WeaveBench 51.8→80.7%로 올랐다 [R4:C-17, preprint·반복 실행 미보고]. Anthropic 장기 실행 하네스도 initializer 가 기능 목록 JSON 과 진행 파일을 만들고, 이후 세션은 그것을 읽어 이어간다 [R5-17, R6-31].
2. **완료 상태는 검증 결과로만 전이한다.** Anthropic 하네스는 기능 200개 이상을 전부 failing 으로 시작하고, 이후 세션은 `passes` 필드만 바꾸게 했다. "Only mark features as passing after careful testing"이라는 지시와 e2e 브라우저 검증이 짝이다 [R5-17]. Opus 5.5 가이드도 무인 루프에서 텍스트만 있는 end_turn 을 완료 증거로 보지 말고 체크리스트로 남은 항목을 관리하라고 한다 [R2:E3]. 이 원칙의 정량 효과는 "dramatically improved"라는 정성 서술뿐이다.
3. **구조화된 형식이 덮어쓰기를 줄인다.** 같은 하네스는 Markdown 보다 JSON 에서 모델이 상태를 덜 덮어썼다고 보고했다 [R5-17]. 상태 파일은 사람이 읽는 서술과 기계가 바꾸는 필드를 나눈다.
4. **진행 상태와 프로세스 상태를 섞지 않는다.** 진행 상태는 무엇이 검증돼 끝났는가다. 프로세스 상태는 어느 세션·워커가 돌고 있는가, 몇 번 재시도했는가, 사람 승인을 기다리는가다. 둘을 한 필드에 섞으면 죽은 프로세스를 "진행 중"으로 믿거나, 돌았다는 사실을 "끝났다"로 읽는다(내부 원칙). Claude Code trace 의 `tool.blocked_on_user` span 은 사람 대기와 정지(stall)를 구분하는 프로세스 신호다 [R6-22, beta].
5. **checkpoint 는 버전 관리를 대신하지 않는다.** Claude Code checkpoint 는 Bash 만으로 바꾼 파일과 백그라운드 서브에이전트 편집을 복원하지 않고, 문서 스스로 "Not a replacement for version control"이라고 쓴다 [R6-30]. 재개와 롤백의 정본은 git 과 진행 파일이다.
6. **부작용 있는 단계는 멱등으로, 재시도는 한 층에서.** 계층마다 독립 재시도하면 부하가 크게 증폭된다. AWS 는 "retry at a single point in the stack"을 권한다 [R6-27]. Stripe 멱등키는 첫 요청의 결과를 저장해 재생하고 파라미터가 다르면 오류를 낸다 [R6-28]. 에이전트 도구 호출에서 SDK 재시도와 오케스트레이터 재시도가 겹치면 같은 부작용이 두 번 난다.
7. **기록과 실제를 주기적으로 대조한다.** 위 장기 작업 하네스의 검사자는 실행자 궤적을 보지 않고 환경을 직접 검사했다 [R4:C-17]. Anthropic 메모리 연구도 노트를 transcript 와 대조해 재정리하는 오프라인 단계를 두고, 잘못된 노트가 모든 세션으로 옮겨갈 수 있다고 경고한다 [R2:F2].
8. **인계는 모델의 자기 요약보다 산출물에 기댄다.** Cognition 은 모델이 스스로 쓴 노트만 믿으면 성능이 떨어져 자체 compaction 을 유지했다(구세대 모델) [R5-20]. Amp 는 Handoff 를 lossy 하다며 도입했다가 나중에 자동 compaction 으로 되돌렸고 eval 수치는 없다 [R5-15]. Antigravity Dynamic Workflows 는 각 에이전트가 JSON Schema 결과를 돌려주고 서로의 대화를 보지 못한다 [R3:X4]. 인계 매체로는 검증 가능한 산출물이 가장 단단하다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 여러 세션에 걸친 작업 | 진행 파일(구조화)과 기능 단위 커밋. 세션 시작 시 그것부터 읽음 | [[living-docs-governance]], [[strategic-compaction-phase-boundaries]] |
| 다음 세션이 성급히 완료 판단 | 완료 필드는 검증 단계만 바꾸게 하고 처음엔 전부 미완료로 | [[autonomous-execution]], [[completion-verification-family]] |
| 실행 중인 워커가 살아 있는지 모름 | 프로세스 상태(heartbeat·대기 사유)를 진행 상태와 다른 곳에 기록 | [[observability]] |
| 재시도 시 중복 실행 | 부작용 도구에 멱등키나 결과 캐시. 재시도 층을 하나로 | [[reliability-recovery]] |
| 실패한 장기 실행을 재개 | 런타임 재개 기능(예: 실패·중지 워크플로 재개)을 쓰되 정본 상태는 git·진행 파일 [R2:D9] | [[claude-code]] |
| 며칠 걸리는 사람 승인 대기, 크래시 복구 | 하네스 밖 durable execution 인프라를 선택지로 검토 [R6-29] | [[reliability-recovery]] |
| 세션 인계 | 산출물과 진행 파일을 가리키는 짧은 인계 문서. 요약만 넘기지 않음 | [[context-reset-vs-compaction]] |
| 노트·메모리가 실제와 어긋날 의심 | 환경·transcript 와 대조해 정리 | [[memory]], [[memory-overuse]] |

## 적용하지 말아야 할 조건
- checkpoint 를 eval 격리나 롤백의 유일한 수단으로 쓰지 않는다 [R6-30].
- 짧은 단발 작업에 진행 파일과 검사자를 붙이지 않는다. 검사자는 토큰의 19–38%를 썼고 짧은 분석형 과업에서 회귀가 있었다 [R4:C-17].
- 메모리 파일을 반드시 따라야 할 규칙의 유일한 출처로 두지 않는다. Claude Code v2.1.348 부터 MEMORY.md 는 "반드시 따를 지시"로 제시되지 않는다 [R2:D12]. 런타임 사실은 [[claude-code]].
- Amp 사례만으로 인계 문서를 폐기하거나, Cognition 사례만으로 compaction 을 불신하지 않는다. 둘 다 eval 근거가 약하거나 구세대다.

## 측정 지표
- 세션 재개 성공률(재개 뒤 첫 행동이 올바른 다음 단계인가)
- 거짓 완료율(완료 표시됐지만 검증에서 실패한 항목 비율)
- 대조에서 발견한 상태 불일치 수
- 중복 부작용 발생 수
- 사람 대기 시간과 정지 시간의 구분 집계

## 관련 자료
- [[living-docs-governance]] — Constitution·Map·Status·History 4역할과 사실당 단일 소유자
- [[context-reset-vs-compaction]] — 인계와 compaction 선택(정본)
- [[strategic-compaction-phase-boundaries]] — 단계 경계에서 계획을 파일로
- [[handoff-evolution]] — 인계 스킬의 진화 사례
- [[reliability-recovery]] — 재시도·복구 hub
- [[observability]] — 프로세스 상태 신호 수집
- [[autonomous-execution]] — 완료 기준과 루프 상한
- [[claude-code]] — checkpoint·워크플로 재개·메모리 런타임 사실

## 출처
- Anthropic "Effective harnesses for long-running agents", Justin Young, 2025-11-26: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (R5-17·R6-31)
- Claude Code Checkpointing https://code.claude.com/docs/en/checkpointing (R6-30), Monitoring https://code.claude.com/docs/en/monitoring-usage (R6-22), Workflows (R2:D9), CHANGELOG 2.1.348 (R2:D12)
- Prompting Claude Opus 5.5 §Unattended agentic runs (R2:E3), The components of agent memory (R2:F2)
- arXiv preprint 2608.01964 LongHorizon-Harness (R4:C-17)
- AWS Builders' Library "Timeouts, retries, and backoff with jitter" (R6-27), Stripe Idempotent requests https://docs.stripe.com/api/idempotent_requests (R6-28), Temporal https://docs.temporal.io/ai.md (R6-29)
- Amp https://ampcode.com/news/handoff, https://ampcode.com/news/neo (R5-15), Cognition (R5-20), Antigravity Dynamic Workflows (R3:X4)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R4-academic.md, R5-industry.md, R6-eval-methods.md, V-R5.md
