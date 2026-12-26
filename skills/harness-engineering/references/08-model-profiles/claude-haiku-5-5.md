---
name: claude-haiku-5-5
topic: Claude Haiku 5.5 행동 프로파일, 검증 지시를 추가하라는 반대 방향 권고와 작은 실행 모델 일반
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5
tags: [haiku-5-5, small-model, verification, early-stopping, subagent-executor, effort, model-behavior]
status: active
verification_note: Haiku 5.5 프롬프팅 가이드 원문(.md)을 2026-12-27에 직접 받아 대조했다. 마이그레이션 가이드 전문은 읽지 않았다. 학술 근거는 preprint이며 Haiku 5.5를 직접 실험한 것이 아니다.
---

# Claude Haiku 5.5 행동 프로파일

## 핵심 한 줄
Haiku 5.5는 `low`·`medium`에서 검증 없이 완료를 보고할 때가 있어 공식 가이드가 검증 문단을 **추가**하라고 권한다. 큰 모델용 "지시를 덜어내라" 권고를 이 모델이나 작은 서브에이전트 실행자에게 그대로 옮기면 역효과가 날 수 있다.

## 기본 사양
- 모델 ID `claude-haiku-5-5`. 가격 $0.10/$0.50부터. 기본 effort `medium`. adaptive thinking이 기본이고 `high` 이하에서는 `thinking: disabled`로 끌 수 있다. `xhigh`·`max`에서 끄면 400이다. Haiku 4.5의 `budget_tokens`를 보내면 400이다 [공식 문서 · Haiku 5.5 가이드 §Use effort to control thinking · 2026-12-27, R2:A1, V-R2#1].
- 1M 컨텍스트, 128K 출력, 지식 컷오프 2026-06. 출시 2026-10-07, Claude Code 반영 v2.1.293 [R2:A1·A2].

## 행동 특성
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | Haiku 4.5 프롬프트는 대체로 그대로 동작한다(응답에 추론을 쓰라는 지시 제외). 엄격한 지시 준수가 중요하면 `high`를 권한다. 사용자가 반박하거나 계속 조르면 챗봇이 시스템 프롬프트를 놓을 수 있어 강화 문단을 권한다 | 가이드 서두, §Keep chatbots to their system prompt |
| 2. 과잉 명세·강조 반응 | 포괄 지시가 과발동을 낳는다. "확신해도 현재 사실 질문은 모두 검색하라"는 검색이 필요 없는 프롬프트 절반에서 검색하게 만들었고 정답률은 오르지 않았다. 날짜만 주거나 범위를 좁힌 문단은 불필요한 검색을 0-3%만 늘렸다 | 가이드 §Accurate search results |
| 3. never/always 해석 | 직접 서술 없음 | 근거 없음 |
| 4. 트리거·위임 성향 | 검색이 필요한데 건너뛰는 경향이 `low` effort와 긴 시스템 프롬프트에서 가장 잦다. thinking off와 JSON 구조화 출력을 함께 쓰면 필요한 도구 호출을 건너뛸 수 있다 | 가이드 §Accurate search results, §JSON output |
| 5. 장기 작업 지속성 | 짧은 시스템 프롬프트에서는 조기 종료가 드물다. 긴 코딩 에이전트 프롬프트와 `low`에서 일을 사용자에게 되돌리며 멈춘다. `low`에서 `medium`으로 올리면 조기 종료가 약 절반이 되고 시도당 출력 토큰은 두 배 넘게 늘었다(내부 테스트) | 가이드 §Prevent early stopping |
| 6. 검증 지시 반응 | `low`·`medium`에서 코드 변경을 실제 확인 없이 완료로 보고할 때가 있다. 실제 테스트·타입 검사·빌드를 돌리고, 돌릴 수 없으면 무엇을 왜 못 돌렸는지 말하라는 문단을 추가하면 확인이 늘고 성능이 올랐다(토큰 증가) | R2:A6, V-R2#3, 가이드 §Tell coding agents to verify |
| 7. effort·adaptive thinking | effort가 사고량의 주 제어다. "바로 답하라" 지시로는 생각이 멈추지 않는다. `xhigh` 다중 턴 대화에서 답 전체를 thinking에 쓰고 보이는 텍스트 없이 턴을 끝내는 경우가 있어 빈 응답 검사를 권한다. `xhigh`·`max`가 필요하면 Sonnet 5.6과 비용·성능을 비교하라고 쓴다 | 가이드 §Use effort to control thinking, R2:C3 |
| 8. 공식 확인된 불필요·역효과 하네스 | 응답에 추론을 쓰라는 지시(`reasoning_extraction` 거절 위험), thinking budget 설정(에러), 포괄적 검색 강제 지시(과발동) | R2:B8, 가이드 원문 |

### 하네스 설계에 직접 걸리는 동작
- **도구 결과 안의 사용자 메시지를 무시한다.** 도구 결과를 통한 prompt injection에 저항하도록 학습돼, 작업 중 사용자 입력이 `tool_result` 안이나 도구 결과 직후 system message로 오면 신뢰하지 않는 텍스트로 보고 무시할 수 있다. 사용자 입력은 user 턴으로, 하네스 알림은 별도 system message로 보낸다 [가이드 §Mid-turn user messages].
- **응답 안의 추론 같은 텍스트.** thinking off나 `low`에서 더 잦다 [가이드 §Keep reasoning out of user-facing text].

## 작은 실행 모델 일반 (Haiku 5.5 직접 근거 아님)
- 같은 스킬이 강한 모델은 크게 올리고 약한 모델은 못 올리거나 떨어뜨렸다. 약한 모델 실패의 86%는 스킬에 이미 적힌 요구를 어긴 경우였다 [preprint · arXiv 2610.33024 · 2026-12-27, R4:C-13, V-R4#10].
- 같은 연구는 약한 실행자용 재작성 원칙으로 작업·범위·산출 경로를 맨 앞에, 요구마다 행동·대상·완료 조건을, 끝에 독립 검증 단계를 제안한다. 원칙별 기여도 ablation은 없다 [preprint, R4:C-14].
- planning은 약한 모델(30B)에서 생존 장치였고 강한 모델에서는 비용 절감 장치였다 [preprint · arXiv 2609.20804, R4:C-07, V-R4#6]. 실험 모델은 Nemotron·Mistral 계열이다.

## 하네스 함의
- Haiku 5.5를 서브에이전트 실행자로 쓰면 큰 모델용 경량화 권고를 그대로 적용하지 않는다. 완료 전 실제 검증 요구, 작업·범위·산출 경로를 앞에 두는 위임 메시지가 오히려 필요하다.
- 사용자 하네스의 `verification-before-completion` 류 규칙은 작은 모델에서 공식 근거가 있다. 같은 규칙을 Fable 5.2 메인 세션에서 축소할지와는 별개 판단이다.
- 검색·도구 사용 강제는 포괄 문장 대신 날짜 제공과 좁은 조건으로 쓴다.

## 적용하지 말아야 할 조건
- 위 학술 근거를 Haiku 5.5의 측정 결과로 인용하지 않는다. 실험 모델이 다르다.
- 검증 문단 추가 권고를 Fable 5.2·Opus 5.6에 옮기지 않는다. 그쪽 가이드는 정지 조건형 검증 축소를 말한다([[claude-fable-5-2]]).

## 이 모델로 옮길 때 재평가 체크리스트
1. Haiku 4.5의 `budget_tokens` 설정을 effort로 바꾼다. `medium`부터 두세 레벨을 비교한다.
2. 응답에 추론을 쓰라는 지시를 지운다.
3. 코딩 작업이면 실제 검증 문단이 있는지 확인하고, 없으면 추가한 상태와 비교한다.
4. 긴 에이전트 시스템 프롬프트를 쓰면 `low`에서 조기 종료가 나는지 본다.
5. 검색 도구가 있으면 현재 날짜를 대화 시작 때 한 번 넣는다. 포괄 검색 강제 문장은 뺀다.
6. 사용자 중간 입력이 `tool_result`에 섞여 들어가는 경로가 있는지 본다.
7. 큰 모델에서 이 모델로 내려오는 경우, 큰 모델에서 뺐던 planning·검증 장치를 다시 켜고 비교한다([[harness-lightening-and-removal]]).

## 관련 자료
- [[claude-fable-5-2]] — 검증·정지 조건 축소 방향의 대비
- [[claude-opus-sonnet-5-6]] — 상위 모델과의 비용·성능 비교 대상
- [[agent-orchestration]] — 작은 모델을 실행자로 쓰는 위임 판단
- [[completion-verification-family]] — 검증 없이 완료하는 실패 유형

## 출처
- Prompting Claude Haiku 5.5 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5 (2026-12-27, 원문 .md 전체)
- Models overview — https://platform.claude.com/docs/en/about-claude/models/overview (R2:A1, V-R2#1)
- arXiv 2610.33024, 2609.20804 (preprint, R4 본문 확인, V-R4#6·#10)
- 연구 claim: R2:A1·A2·A6·B8·C3, R4:C-07·C-13·C-14
