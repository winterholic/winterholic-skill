---
name: openai-gpt-models
topic: OpenAI GPT 계열(GPT-6.3 Astra, GPT-5.6) 행동 프로파일과 공식 마이그레이션 지침
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md
tags: [openai, gpt-6-3, gpt-5-6, model-behavior, migration, absolute-rules, lean-prompt]
status: partial
verification_note: GPT-6.3 latest-model 가이드와 GPT-5.6 prompting guidance 원문(.md)을 2026-12-27에 직접 받아 대조했다. 위임 성향, 주의 문구 누적, 검증 지시 축소 같은 축은 공식 서술을 찾지 못했다. GPT-6.3 전용 행동 수치는 없다.
---

# OpenAI GPT 계열 행동 프로파일

## 핵심 한 줄
OpenAI 공식 지침은 GPT-5 계열이 "프롬프트 계약을 가깝게 따르므로 상충 규칙이 누락보다 더 불안정하다"고 보고, 모델 전환 때 작동하는 프롬프트에서 한 묶음씩 지시를 빼고 같은 eval을 다시 돌리라고 한다. 절대어(ALWAYS·NEVER)는 진짜 불변식에만 쓰라고 한다.

## 기본 사양
- 현행 플래그십은 GPT-6.3 Astra(`gpt-6.3-astra`). GPT-6.2 Astra에서 옮길 때 대부분의 API 설정·도구·reasoning effort를 유지할 수 있고, Pro mode와 Ultrafast mode는 지원하지 않는다. 새 기능은 Persistent reasoning(최대 24시간, beta), 네이티브 오디오·비디오 이해 [공식 문서 · Using GPT-6.3 · 2026-12-27, R3:O1, V-R3 부수 확인].
- 발표일 2026-12-11은 learn.chatgpt.com 공지에서 온 날짜다. 가이드 문서 자체에는 날짜가 없다 [V-R3#1].
- Codex 서브에이전트 문서는 GPT-6.3 Astra, GPT-6.2 Sol, GPT-6 Luna의 권장 매핑을 둔다 [R3:C9]. 런타임 사실은 [[codex]].

## 행동 특성
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | "GPT-5-class models follow prompt contracts closely, so conflicting rules can create more instability than missing detail." 남은 지시끼리의 모순을 점검하라고 쓴다 | GPT-5.6 가이드 §Simplify prompts first(원문) |
| 2. 과잉 명세·강조 반응 | 반복 규칙, 행동을 바꾸지 않는 예시, 모델이 이미 안정적으로 하는 절차, 무관한 도구를 줄이라고 쓴다. 내부 코딩 에이전트 eval에서 간결한 시스템 프롬프트가 점수를 약 10-15% 올리고 토큰을 41-66%, 비용을 33-67% 줄였다. 같은 문서가 "directional"로 취급하라고 단서를 단다 | R3:O3·O4, V-R3#2·#3 |
| 3. never/always 해석 | "Use ALWAYS, NEVER, must, and only for true invariants such as safety rules ... For judgment calls ... prefer decision rules." GPT-5.6 대상 문서다 | R3:O5, V-R3#4 |
| 4. 트리거·위임 성향 | 모델 수준 공식 서술 없음. Codex 런타임은 직접 요청이나 AGENTS.md·스킬 지시가 있을 때만 서브에이전트를 만든다(런타임 기본값). 학술: GPT-5 기반 기본 시스템은 제공된 스킬을 마지막 단계에서 거의 호출하지 않았다(preprint, 수치 미추출) | R3:C9, R4:C-16 |
| 5. 장기 작업 지속성 | 결과 중심으로 목적지를 쓰고 정지 조건을 함께 주라고 권한다. 루프 최소화가 정확성·증거·인용보다 앞서면 안 된다고 쓴다. GPT-6.3은 Persistent reasoning으로 한 작업에 최대 24시간을 쓸 수 있다. 무인 작업은 접근을 바꿔 계속하고, 부분 차단이면 나머지를 끝낸 뒤 못 한 것을 설명하라는 Codex 시스템 프롬프트 발췌가 공개됐다 | GPT-5.6 가이드 §Outcome-first, GPT-6.3 가이드 §Task completion, R3:O6 |
| 6. 검증 지시 반응 | 검증 도구를 주고 무엇을 검증할지 말하라고 권한다(대상 테스트, 타입·린트, 빌드, 최소 smoke test, 못 돌리면 이유와 차선책). 검증 지시가 역효과라는 서술은 없다 | GPT-5.6 가이드 §Check work before finishing |
| 7. reasoning effort | 현재 effort를 기준선으로 두고 같은 설정과 한 단계 낮은 설정을 비교한다. high·xhigh는 eval이 의미 있는 이득을 보일 때만. effort를 올리기 전에 프롬프트에 성공 기준·의존 규칙·도구 라우팅·검증 루프가 빠졌는지 먼저 보라고 쓴다 | GPT-5.6 가이드 §Reasoning effort |
| 8. 공식 확인된 불필요·역효과 하네스 | GPT-6.3: 포맷·코딩 스타일·프론트엔드 디자인에 관한 포괄 지시를 하나씩 빼 보라. 예: 한 줄 상태가 필요한 앱이면 "항상 요약과 다음 단계를 포함하라"를 뺀다. 애플리케이션이 의존하는 규약·출력 형식은 유지한다 | R3:O2, V-R3#1 |

## 공식 마이그레이션 절차 (GPT-5.6 가이드 원문 5단계)
1. 모델을 바꾸고 현재 reasoning effort를 유지한다.
2. 프롬프트를 바꾸기 전에 대표 eval을 돌린다.
3. 낡은 스캐폴딩, 반복 지시, 무관한 도구를 뺀다.
4. 측정된 회귀를 고치는 가장 작은 지시만 더한다.
5. 프롬프트나 reasoning을 바꿀 때마다 eval을 다시 돌린다.

"Do not rewrite a working prompt stack all at once. Otherwise you cannot tell whether a behavior change came from the model, reasoning setting, prompt, tool set, or runtime." [R3:O3, V-R3#2]. 같은 방향의 Anthropic 근거와 묶은 교차 벤더 절차는 [[harness-lightening-and-removal]]에 둔다.

## 하네스 함의
- 남기라고 한 것(사용자에게 보이는 결과, 성공 기준과 정지 조건, 안전·업무·증거·권한 제약, 맥락 의존 도구 라우팅, 출력 형식과 검증 요구)은 그대로 사용자 하네스의 "빼지 말 것" 목록으로 쓸 수 있다.
- AGENTS.md를 여러 모델이 공유하면 절대어는 불변식에만 남긴다. Claude 계열 가이드(Fable 5.2의 never 절대 해석)와 방향이 같다.
- Persistent mode가 있으면 Stop hook으로 "계속해"를 재주입하던 하네스 루프는 모델 쪽 모드로 대체될 수 있다. 런타임 판단은 [[codex]].

## 적용하지 말아야 할 조건
- GPT-5.6 문서의 서술을 GPT-6.x에 적용된다고 단정하지 않는다. 문서는 5.6 대상이며 6.x 적용을 명시하지 않는다(R3:O3 한계).
- O4 수치는 OpenAI 내부 eval이다. 외부 재현은 찾지 못했다.
- 공식 서술이 없는 축(위임 성향, 주의 문구 누적)을 Claude 프로파일에서 빌려와 채우지 않는다.

## 이 모델로 옮길 때 재평가 체크리스트
1. 모델만 바꾸고 effort를 유지한 채 대표 eval을 먼저 돌린다.
2. 포맷·코딩 스타일·프론트엔드 포괄 지시를 하나씩 빼며 같은 과제로 비교한다.
3. 지시끼리 상충하는 곳을 찾는다. 이 계열에서는 누락보다 상충이 더 불안정하다.
4. ALWAYS·NEVER·must를 불변식에만 남기고 판단형은 결정 규칙으로 바꾼다.
5. effort를 올리기 전에 성공 기준·정지 조건·검증 루프가 빠졌는지 본다.
6. Codex라면 스킬 description이 초기 목록에 안 들어가는 런타임 기본값을 함께 본다([[codex]]).
7. 변경마다 eval을 다시 돌리고, 회귀는 실제 trace 몇 개로 원인 지시를 찾는다.

## 관련 자료
- [[codex]] — OpenAI 런타임 기능
- [[claude-fable-5-2]] — never 해석과 경량화 방향의 Anthropic 쪽 대응
- [[harness-lightening-and-removal]] — 교차 벤더 제거 실험 절차
- [[capability-matrix]] — 런타임 비교

## 출처
- Using GPT-6.3 — https://developers.openai.com/api/docs/guides/latest-model.md (2026-12-27, 원문)
- Prompting guidance for GPT-5.6 Sol — https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md (2026-12-27, 원문)
- 연구 claim: R3:O1·O2·O3·O4·O5·O6·C9, R4:C-16, 검증 V-R3#1·#2·#3·#4
