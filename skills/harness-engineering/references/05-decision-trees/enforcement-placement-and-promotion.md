---
name: enforcement-placement-and-promotion
topic: 규칙을 자연어 지시·Skill·Hook·권한·CI·네이티브 goal·외부 오케스트레이터 중 어디에 둘지, 언제 승격·강등할지 판단하는 방법론
category: 05-decision-trees
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: code.claude.com skills·hooks·goal·memory 공식 문서 · claude.dev 2026-12-16 Rethinking Claude Code best practices · Fable 5.2 프롬프팅 가이드 · 내부 운영 기준(구 stop-hook-promotion-criteria)
tags: [enforcement, hook, promotion, demotion, stop-hook, deny-rule, ci, goal, false-positive]
status: active
verification_note: 공식 문서가 주는 것은 질적 기준("매번 지켜져야 하는 규칙은 hook")이다. 기간·FP 비율 같은 정량 임계값은 공식 근거가 없고, 아래 '내부 경험 규칙' 절의 값은 사용자 셋업 운영값이다. hooks 공식 페이지는 일부만 읽혀 stop_hook_active 정의는 미확인이다(R1b).
revision_note: 2026-12-27 감사 반영: §5에서 문서 채점 85점 관문을 지웠다(정적 채점은 동작 평가를 대신하지 않음). '기본값으로 쓰되'를 '참고값'으로 낮추고, 비가역·보안 차단에는 기간 조건을 적용하지 않는다고 명시했다.
---

# 강제 수단 배치와 승격·강등

## 핵심 한 줄
규칙의 자리는 "한 번 틀리면 되돌릴 수 있나", "코드로 판정할 수 있나", "얼마나 자주 발동하나", "모델이 지시를 얼마나 지키나"로 정한다. 승격과 강등은 감이 아니라 사용 로그, dry-run, 표본 검토로 결정한다.

## 1. 배치 사다리

아래로 갈수록 강제력이 세고 비용(FP, 노이즈, 유지보수, 자율성 손실)도 크다. 가장 위에서 충분한 칸을 고른다.

| 칸 | 수단 | 강제력의 성격 |
|---|---|---|
| L0 | 자연어 지시(프롬프트, CLAUDE.md, AGENTS.md, rules) | 모델 재량. "A never or always in your CLAUDE.md is still up to the model" [공식 블로그 · 2026-12-16, R2:B6, V-R2 정정] |
| L1 | Skill | 발동해야 적용된다. 트리거 실패 시 미적용 |
| L2 | 비차단 hook(컨텍스트 주입, 로그) | 매번 실행되지만 모델에게 정보만 준다. Stop·SubagentStop은 `additionalContext`를 받는다 [공식 문서 · R1b:C02] |
| L3 | 차단 hook(PreToolUse deny, Stop block) | 결정론적으로 막거나 계속시킨다. Stop hook은 도구 호출 없이 8회 연속 block하면 무시된다(`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`) [공식 문서 · R2:D10] |
| L4 | 권한 deny rule, sandbox | 모델이 시도조차 못 한다. deny rule에 걸린 도구 호출은 분류기도 보지 않는다 [공식 블로그 · R2:D18] |
| L5 | CI·테스트(세션 밖) | 에이전트와 무관하게 병합을 막는다. 런타임이 바뀌어도 그대로 작동한다 |
| 별도 | 네이티브 goal, 외부 오케스트레이터 | 계속 진행·완료 판정을 런타임이나 스크립트가 맡는다 |

## 2. 판단 변수

- 실패 비용과 가역성: 못 되돌리면 L4·L5. 2026-12-16 블로그의 판정 질문은 "if Claude gets this wrong once, can you take it back?"이다 [R2:B6].
- 검증 비용: 판정 함수를 코드로 쓸 수 있으면 L3 이상이 가능하다. 판정에 판단이 필요하면 L0·L1에 머물거나 별도 evaluator로 간다([[generator-evaluator-separation]]).
- FP·FN: hook의 FP는 사용자 시간과 신뢰를 깎는다. FN은 규칙이 있다는 착각을 만든다. 둘 다 표본으로 잰다(4절).
- 발동 빈도: 매 응답마다 도는 hook은 FP가 조금만 있어도 비용이 크다. 드문 이벤트에 걸린 hook은 FP 여유가 크다.
- 사용자 개입 비용: 차단할 때마다 사람이 판단해야 하면 그 비용이 실패 비용보다 큰지 본다.
- 모델별 지시 준수: 같은 L0 규칙도 모델에 따라 지켜지는 정도가 다르다. Haiku 5.5는 low·medium에서 검증 없이 완료를 보고한다 [R2:A6]. Sonnet 5.6은 사용자가 조르면 형식·페르소나 규칙을 놓을 수 있고, 강화 문구로 유지율이 약 60%에서 90%로 올랐다 [Anthropic 내부 테스트 · R2:A5]. 지시 준수가 약한 모델일수록 L0으로 충분하다는 판단이 약해진다. 모델별 사실은 08 모델 프로파일에 둔다.

## 3. 상태별 판단

### 자연어 지시로 충분한 경우
가역적이고, 어겨도 다음 턴에 고칠 수 있고, 판단이 필요한 규칙이다. 절대어보다 범위와 이유를 붙인 결정 규칙으로 쓴다. Fable 5.2는 "never"가 든 지시를 절대로 받아들인다 [공식 문서 · R2:B3]. OpenAI도 ALWAYS·NEVER는 안전 같은 진짜 불변식에만 쓰라고 한다 [공식 문서 · R3:O5].

### Skill로 유지하는 경우
특정 상황에서만 필요한 절차다. 공식 skills 문서는 스킬이 지켜지지 않을 때 세 갈래로 처방한다. 매번 지켜져야 하는데 건너뛴 규칙은 hook으로 옮기고, 판단이 필요한 지침은 과제 전체에 걸리게 다시 쓰고, compaction 뒤에는 스킬을 다시 호출한다 [공식 문서 · R1b:C05, R2:D4]. 즉 "건너뛰면 안 되는가"가 Skill과 hook의 경계다.

### Hook으로 승격하는 경우
아래가 모두 참일 때 승격한다.
1. 잊어서 실패한 기록이 있다(로그, 작업 기록, 사용자 지적).
2. 발동 시그널을 도구 이름, 파일 경로, 이벤트로 정의할 수 있다. "중요한 작업이면" 같은 조건은 hook에 쓸 수 없다.
3. dry-run 표본에서 FP가 감당할 수준이다(4절).
4. 막는 대상이 완료 선언인지 진행 자체인지 구분했다. 진행을 멈추는 검증 조건("첫 에러에서 멈추고 검토")은 자율 작업을 막을 수 있으니 필요한 것만 남기라는 공식 경고가 있다. 같은 문서가 위험하거나 비가역인 행동의 확인 단계는 유지하라고 한다 [공식 문서, Fable 5.2 가이드, 관찰은 주로 멀티에이전트 · R2:B4]. 완료 선언 게이트는 유지하고, 진행 정지 게이트는 좁힌다.

차단이 필요 없으면 L2(비차단 컨텍스트 주입)부터 시작한다. 비차단은 FP 비용이 낮다.

### Hook을 강등·제거하는 경우
- 표본 검토에서 FP가 늘었거나, 사용자가 hook 출력을 습관적으로 무시한다.
- 런타임이 같은 기능을 네이티브로 준다(goal, auto mode, 내장 검사).
- 막던 실패가 현재 모델에서 재현되지 않는다. 확인은 [[harness-lightening-and-removal]]의 통제 비교로 한다.
- 단, 파괴적 명령 차단, 보안, 조직 강제 워크플로는 이 조건과 무관하게 유지한다 [[harness-component-stress-test]].

### 네이티브 goal로 넘기는 경우
"끝날 때까지 계속" 류의 Stop hook 재주입 루프는 런타임 goal로 대체를 검토한다. Claude Code `/goal`은 세션 범위 prompt 기반 Stop hook이고, 작은 빠른 모델이 대화에 드러난 것만 판정한다(명령 실행·파일 읽기 안 함). 조건에 "or stop after 20 turns" 같은 상한을 넣으라고 권한다 [공식 문서 · R2:D10]. 판정이 실행 결과(테스트 통과 등)에 달렸으면 goal 평가자는 그것을 직접 보지 못하므로, 결과를 대화에 남기게 하거나 command hook을 유지한다.

### 외부 오케스트레이터로 넘기는 경우
단계 순서, 병렬 수, 재시도 횟수를 코드가 정해야 하면 스크립트(Claude Code dynamic workflows, Antigravity Dynamic Workflows, Agents API)로 옮긴다. "A workflow moves the plan into code" [공식 문서 · R2:D9]. Stripe blueprint는 결정론적 노드(lint, push)와 agent 노드를 섞은 상태기계다 [업계 사례 · R5-10]. 실행 중 사용자 입력이 필요한 흐름에는 맞지 않는다.

### CI·테스트로 넘기는 경우
병합 전에 반드시 걸러야 하고 판정이 코드로 가능하면 CI다. 런타임 사이 이식이 가장 확실한 수단이다. 린터 오류 메시지에 수정 방법을 넣으면 조향 채널을 겸한다 [업계 사례 · R3:H4]. 재시도 상한도 함께 둔다(Stripe CI 최대 2회 [R5-09]).

## 4. 실제 사용 데이터로 판단하는 절차

1. 실패 수집: 작업 기록, 세션 transcript, 사용자 지적에서 "잊음·놓침" 사례를 모은다. Claude Code OTel의 `hook_execution_*`, `skill_activated` 이벤트가 있으면 발동·실행 기록으로 쓴다 [공식 문서 · R6-20, R6-21].
2. 시그널 명문화: 발동 조건을 이벤트·도구·경로 조합으로 적는다.
3. dry-run: 차단하지 않고 "막았을 것"만 로그로 남긴다.
4. 표본 검토: dry-run 로그에서 발동 건과 미발동 건을 함께 뽑아 사람이 판정한다. FP(막지 말았어야 할 것)와 FN(막았어야 했는데 통과한 것)을 따로 센다. 미발동 건을 보지 않으면 FN을 모른다.
5. 전환: FP·FN과 실패 비용을 비교해 enforce, L2 유지, 보류 중 하나로 정한다.
6. 재평가: 모델 교체, 런타임 버전 변경, 사용자 불만이 생기면 3단계로 돌아간다. 스킬 트리거 측정은 `claude plugin eval`이나 skill-creator trigger eval로 할 수 있다. 다만 plugin eval은 개인·프로젝트 설정을 로드하지 않는다 [R6-05].

## 5. 내부 경험 규칙 (사용자 셋업 운영값, 외부 근거 없음)

구 [[stop-hook-promotion-criteria]]의 정량 기준을 그대로 보존한다. 공식 문서나 연구에서 나온 값이 아니다 [내부 · R1b:C11]. 판단 근거가 아니라 참고값이다. 사용 데이터가 다르면 데이터를 따른다.

**비가역·보안 차단에는 기간 조건을 적용하지 않는다.** 파괴적 명령, 비밀 유출, 권한 우회를 막는 hook은 안정 운영 기간이나 dry-run을 기다리지 않고 바로 둔다. 아래 기간 값은 가역 규칙을 hook으로 올릴 때만 참고한다.

| 항목 | 내부 참고값 | 성격 |
|---|---|---|
| 승격 전 안정 운영 기간 | Skill·CLAUDE.md로 4주 이상 (가역 규칙에만) | 운영 관행 |
| dry-run 기간 | 1주, 로그만 | 운영 관행 |
| FP 허용 | 20% 미만 추정 시 enforce | 운영 관행, 표본 크기 기준 없음 |
| 재평가 주기 | 2주 | 운영 관행 |

이 값들은 Stop hook처럼 매 응답 발동하는 hook을 전제로 했다. 드문 이벤트 hook이나 PreToolUse 차단 hook에는 맞지 않을 수 있다.

## 적용하지 말아야 할 조건
- 되돌릴 수 없는 행동 차단을 "FP가 많다"는 이유로 L0으로 내리지 않는다. 시그널을 좁히는 쪽으로 고친다.
- 진행 정지형 검증을 모든 모델에 일괄 적용하지 않는다. 모델 프로파일을 먼저 본다.
- 권한 프롬프트 제거를 격리 없이 따라 하지 않는다. Stripe의 확인 없는 실행은 프로덕션·인터넷 격리가 전제다 [R5-09].

## 관련 자료
- [[harness-decision-framework]] — Q1·Q2·Q9에서 이 문서로 온다
- [[stop-hook-promotion-criteria]] — 대체된 이전 기준(역사 보존)
- [[skill-vs-hook-vs-claude-md]] · [[steering-mechanisms-official]] — 수단별 특성
- [[hook-noise]] · [[rule-over-enforcement]] — 과잉 강제의 실패 형태
- [[hooks]] · [[hook-handler-types]] — hook 컴포넌트 사실
- [[harness-lightening-and-removal]] — 강등·제거 판단의 통제 비교 절차

## 출처
- https://code.claude.com/docs/en/skills ("Claude stops following a skill" 절, R1b·R2 원문 확인 2026-12-27)
- https://code.claude.com/docs/en/hooks (부분 확인, R1b:C01·C02), https://code.claude.com/docs/en/goal (R2:D10)
- https://code.claude.com/docs/en/monitoring-usage (OTel 이벤트, R6)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, V-R2 원문 대조)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (§Keep caution from piling up, V-R2 원문 대조)
- https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents (V-R5 원문 대조)
- 내부: 구 stop-hook-promotion-criteria(2026-05-26) 운영 기준
