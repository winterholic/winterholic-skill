---
name: reliability-recovery
topic: 실패 분류·재시도·타임아웃·정지 감지·세션 복구·중복 실행 방지·복구 예산·안전 종료를 다루는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: R6-27·R6-28·R6-29·R6-30·R6-31, R2:D10·E3, R3:X6, R4:C-18·P1, R5-07, R7 공개용 일반화 버전 (evidence/harness-engineering-20261227/research/)
tags: [reliability, retry, backoff, timeout, heartbeat, idempotency, recovery-budget, blocked-state, supervisor]
status: active
verification_note: 사실은 R2·R4·R5·R6 연구 파일과 V-R2·V-R4·V-R5 독립 검증에서 가져왔다. 이 hub 작성자가 원문을 다시 열지는 않았다. 내부 사례 수치는 작업 기록의 자기보고이며 독립 재현하지 않았다.
---

# 신뢰성과 복구

## 핵심 한 줄
모든 실패를 재시도하지 마라. 일시 실패, 영구 실패, 사람이 풀어야 하는 실패를 먼저 가르고, 재시도는 한 층에서만 예산 안에서 하며, 예산이 끝나면 이유를 단 blocked 상태로 멈춘다.

## 언제 이 hub 를 여나
- "에이전트가 429나 승인 대기로 멈췄는데 아무도 몰랐다"
- "감독 에이전트를 붙였는데 감독도 같이 멈춘다"
- "재시도를 넣었더니 같은 작업이 두 번 실행됐다"
- "세션이 끊긴 뒤 어디서부터 다시 하나"
- "무한 루프를 막는 상한을 어떻게 정하나"

## 핵심 원칙
1. **분류가 먼저다.** 실패는 적어도 네 가지로 나눈다. 일시 실패(한도 초과, 네트워크, 스트림 무응답), 영구 실패(잘못된 입력, 없는 파일), 사람 개입 필요(인증 만료, 권한, 결제, 판단이 필요한 결정), 미분류. 처방이 다르다. 일시 실패만 자동 재시도 대상이다. 사람 개입 실패를 자동으로 다시 시도하면 로그만 쌓인다.
2. **재시도는 스택의 한 지점에서만 한다.** 계층마다 독립으로 재시도하면 부하가 최대 243배까지 증폭된다. AWS 는 "retry at a single point in the stack", jitter 를 넣은 지수 백오프, 하류 지연 백분위로 정한 timeout, token bucket 으로 재시도 상한을 권한다 [R6-27, 분산 시스템 일반]. 에이전트에서는 SDK 재시도와 오케스트레이터 재시도가 겹치는 지점이 위험하다.
3. **비가역 호출에는 멱등키를 붙인다.** Stripe 는 첫 요청의 상태와 본문(500 포함)을 저장해 같은 키로 재생하고, 파라미터가 다르면 오류를 낸다 [R6-28]. 배포, 결제, 메시지 발송, PR 생성처럼 두 번 일어나면 안 되는 도구 호출은 키나 owner lease 로 중복 실행을 막는다.
4. **정지는 프롬프트가 아니라 하네스가 판정한다.** 에이전트는 실패 결과를 97–100% "쓸모없다"고 판단하면서도 그 판단으로 멈추지 않았다. "연속 5회 무용 판단이면 답하라"를 하네스가 강제했을 때만 정지가 증거를 따랐다 [R4:C-18, preprint, Claude Sonnet 5 는 일부 조건에서 부분 예외]. 업계 구현도 같은 형태다. Factory 는 가시 출력 없는 턴 3회면 정지, 같은 도구 호출 3회면 nudge 하고 6회면 정지, 4분 무응답 스트림은 재시도한다 [R5-07, 효과 수치 없음]. 연구 하네스는 같은 호출 5회에 리마인드, 실패 8회에 종료했다 [R4:P1].
5. **런타임 상한을 알고 그 위에 자기 상한을 둔다.** Claude Code 의 Stop hook 은 도구 호출 없이 8회 연속 block 하면 무시된다(`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`) [R2:D10]. Opus 5.5 가이드는 무인 루프에서 자동 계속을 두세 번 하고 멈추라고 쓴다 [R2:E3]. Antigravity `/goal` 은 반복 상한이 없다고 명시한다 [R3:X6]. 상한이 없는 런타임에서는 하네스가 시간·횟수·비용 상한을 직접 둔다. 런타임별 값은 [[capability-matrix]].
6. **감독자도 실패한다.** 작업자가 한도·stdin·승인 대기로 멈췄을 때 감독 LLM 세션도 같은 한도로 멈췄고, LLM 이 아닌 배포 감독 시스템은 일시 실패를 영구 상태로 바꿔 약 한 달간 고착됐다(작업 기록 자기보고) [[user-harness-failure-patterns-2026]]. 감독은 감독 대상과 다른 실패 영역(별도 프로세스, heartbeat, 외부 watchdog)에 둔다. Temporal 은 장기 작업에 heartbeat 로 진행을 보고하고 실패 단계만 격리 재시도하는 방식을 제공한다 [R6-29, vendor 문서, 하네스 밖 인프라 선택지].
7. **재개는 git 과 진행 파일이 정본이고 checkpoint 는 보조다.** Claude Code checkpoint 는 Bash 로만 바꾼 파일과 백그라운드 서브에이전트 편집을 복원하지 않으며 스스로 "Not a replacement for version control"이라고 쓴다 [R6-30]. 장기 실행 하네스는 진행 파일과 JSON 기능 목록, 기능마다 커밋으로 세션 간 재개를 만든다 [R6-31]. 상태 설계는 [[state-engineering]].
8. **복구할 수 있는 장애와 사람이 풀어야 하는 장애를 구분해 드러낸다.** 개인 업무 에이전트 플랫폼에서 인증 만료가 12일간 침묵했고 같은 오류가 64,363회 기록됐다. 파일 존재로 로그인 여부를 판정했고 상태 머신과 백오프가 없었다. 명시적 인증 상태, 전이 로그, 백오프를 넣자 로그 폭주는 멈췄다. 그러나 재로그인은 여전히 사람 몫이다(작업 기록 자기보고). 자동 복구의 목표는 사람 개입을 없애는 것이 아니라 사람에게 한 번만, 정확한 상태로 알리는 것이다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 429·네트워크·스트림 무응답 | 한 층에서만 지수 백오프 + jitter, 횟수·시간 예산. 예산 소진 시 blocked | [[observability]] |
| 인증 만료·권한 거부·결제 | 자동 재시도 금지. 자격 상태를 기록하고 한 번 알린 뒤 대기 | [[trust-security]] |
| 같은 도구 호출 반복, 출력 없는 턴 반복 | 하네스 코드로 nudge 와 정지 임계를 둔다(예: 3회 nudge, 6회 정지는 업계 예시값) | [[autonomous-execution]] |
| 비가역 도구(배포·발송·결제·PR) | 멱등키 또는 owner lease. 실행 전 원격 상태를 확인 | [[agent-orchestration]] |
| 감독 프로세스 설계 | 감독 대상과 다른 실패 영역, heartbeat, 감독 자체의 재시도 예산 | [[state-engineering]] |
| 세션이 끊김 | git 과 진행 파일에서 재개. checkpoint 만 믿지 않는다 | [[state-engineering]] |
| 재시도 후에도 실패 | 실패 분류와 마지막 증거를 붙여 blocked 로 종료. 파괴적 정리는 하지 않는다 | [[completion-verification-family]] |

## 적용하지 말아야 할 조건
- 무한 재시도를 두지 않는다. 상한이 없는 재시도는 로그 폭주와 비용 폭주를 동시에 만든다.
- 모든 실패에 무조건 자동 복구를 붙이지 않는다. 인증·권한·결제·판단이 필요한 장애를 자동 복구하면 실패가 숨거나 권한 우회로 번진다.
- SDK 와 오케스트레이터에 재시도를 이중으로 두지 않는다 [R6-27].
- 파일 존재나 출력 문자열로 성공·로그인 여부를 판정하지 않는다. 공식 상태 조회나 원격 도달 확인을 쓴다.
- checkpoint 를 버전 관리나 eval 격리 수단으로 쓰지 않는다 [R6-30].
- 고정 임계(예: 5회)를 모든 소스에 같은 값으로 쓰지 않는다. 회복이 늦게 오는 소스에서는 회복 직전에 포기할 수 있다 [R4:P11].

## 측정 지표
- 실패 분류별 건수와 미분류 비율
- 재시도 성공률과 재시도 고갈 비율
- 같은 오류의 연속 횟수와 감지까지 걸린 시간
- 중복 실행 건수(같은 멱등키·같은 작업 ID의 두 번째 실행)
- blocked 상태 체류 시간과 사람 개입까지 걸린 시간
- 감독 프로세스 자체의 정지 횟수

## 관련 자료
- [[observability]] — 실패를 감지하는 신호와 상태 기록
- [[autonomous-execution]] — 성급한 완료와 무한 루프 사이의 실행 예산
- [[state-engineering]] — 대화 밖 상태와 재개
- [[agent-orchestration]] — 병렬 실행과 공유 자원 충돌
- [[loop-engineering]] — 루프 설계 계보와 정지 조건
- [[completion-verification-family]] — 실패를 완료로 보고하는 안티패턴
- [[user-harness-failure-patterns-2026]] — 감독 중단·인증 만료 내부 사례
- [[capability-matrix]] — 런타임별 루프·hook 상한

## 출처
- AWS Builders' Library, Timeouts, retries, and backoff with jitter (2019-12-05): https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter (R6-27)
- Stripe Idempotent requests: https://docs.stripe.com/api/idempotent_requests (R6-28)
- Temporal Durable AI: https://docs.temporal.io/ai.md (R6-29)
- Claude Code Checkpointing: https://code.claude.com/docs/en/checkpointing (R6-30) · Goal, Hooks guide (R2:D10)
- Effective harnesses for long-running agents (2025-11-26): https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (R6-31)
- Judged Useless, Queried Anyway, arXiv 2610.06191 (preprint, R4:C-18) · An Empirical Study of Harness Design for Coding Agents, arXiv 2609.20804 (preprint, R4:P1)
- Factory Droid 1.0: https://factory.com/news/frontier-harness (R5-07, 벤더 자체 보고)
- 연구 파일: evidence/harness-engineering-20261227/research/R6-eval-methods.md, R4-academic.md, R5-industry.md, V-R4.md, V-R5.md
