---
name: google-gemini-models
topic: Google Gemini 4 계열 행동 프로파일(근거 부족, 확인된 사실만)
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://ai.google.dev/gemini-api/docs/models
tags: [gemini, gemini-4, carbon, model-behavior, sampling-params, evidence-gap]
status: partial
verification_note: ai.google.dev 의 models·prompting-strategies 페이지를 2026-12-27에 HTML로 받아 확인했다. 지시 준수 강도, never/always 해석, 위임 성향, 검증 지시 반응에 관한 공식 서술은 찾지 못했다. 이번 연구 라운드(R3)도 Gemini 모델 행동은 다루지 않았다.
---

# Google Gemini 4 계열 행동 프로파일

## 핵심 한 줄
Gemini 4 계열은 temperature·top_p·top_k의 범위 내 값을 경고 없이 무시하고, 내부 thinking을 자동으로 하므로 응답에 추론 단계를 쓰게 할 필요가 없다. 그 밖의 행동 축은 공식 근거가 부족해 비워 둔다.

## 기본 사양
- 현행 최상위 추론 모델은 Gemini Carbon(`gemini-4-carbon`), 1M 컨텍스트 [공식 문서 · Gemini models · 2026-12-27].
- `gemini-4-argon`은 deprecated다. 2026-12-15부터 기존 프로젝트의 요청은 `gemini-4-carbon`으로 자동 라우팅되고 Carbon 요금이 붙는다. 새 프로젝트는 호출할 수 없다. 빠른 응답용은 `gemini-4-neon` [공식 문서 · Gemini models · 2026-12-27].
- Antigravity가 Gemini 4 계열로 동작한다는 기록이 있다 [R3:X7]. 런타임 사실은 [[antigravity]].

## 행동 특성
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | 근거 부족 | 공식 서술 미발견 |
| 2. 과잉 명세·강조 반응 | 근거 부족. 중요한 행동 제약·페르소나·출력 형식은 system instruction이나 사용자 프롬프트 맨 앞에 두라는 일반 지침만 있다 | prompting-strategies |
| 3. never/always 해석 | 근거 부족 | 공식 서술 미발견 |
| 4. 트리거·위임 성향 | 근거 부족. 업계 데모에서 도구 축소 이득이 모델 역량에 따라 달랐다(Gemini 4 Carbon은 Bash 호출당 명령을 2.2-3.7개 묶고 토큰이 65.3k에서 28.9k로 줄었으나 3.5 Flash는 거의 그대로). 과제 6개 수준이고 반복이 없다 | 업계 사례 · R5:R5-03, V-R5 confirmed |
| 5. 장기 작업 지속성 | 근거 부족 | 공식 서술 미발견 |
| 6. 검증 지시 반응 | 근거 부족 | 공식 서술 미발견 |
| 7. thinking | Gemini 3·4 계열은 내부 thinking을 자동 생성하므로 응답에 계획·추론 단계를 쓰게 할 필요가 일반적으로 없다. 무거운 추론에는 "Think very hard before answering" 같은 간단한 요청이 성능을 올릴 수 있으나 thinking 토큰이 늘어난다 | prompting-strategies §Enhancing reasoning |
| 8. 공식 확인된 불필요·역효과 하네스 | Gemini 3.5 Flash 이후와 모든 Gemini 4 모델은 temperature·top_p·top_k를 deprecate했다. 범위 내 값은 HTTP 200으로 경고 없이 무시되고, 범위 밖 값은 400이다. 샘플링 파라미터로 결정성이나 다양성을 조정하던 하네스는 조용히 효과가 사라진다 | prompting-strategies Note |

## 하네스 함의
- 여러 모델을 같은 설정으로 돌리는 하네스에서 temperature 0으로 재현성을 확보한다고 가정했다면 Gemini 4에서는 그 가정이 깨진다. 재현성은 반복 실행과 분산 측정으로 확인한다.
- 긴 문서를 넣을 때는 문서를 먼저, 질문과 지시를 끝에 두라는 일반 지침이 있다.
- Gemini 4를 Antigravity 밖에서 쓰는지, Antigravity 안에서 쓰는지를 먼저 구분한다. 행동 차이의 상당수는 런타임 차이일 수 있다.

## 적용하지 말아야 할 조건
- Claude·OpenAI 프로파일의 축 서술로 빈칸을 채우지 않는다. 벤더 간 일반화 근거가 없다.
- R5-03의 데모 수치를 모델 성능 비교로 쓰지 않는다.

## 이 모델로 옮길 때 재평가 체크리스트
1. 모델 문자열이 `gemini-4-argon`이면 바꾼다. 자동 라우팅은 요금이 다르다.
2. temperature·top_p·top_k 설정에 의존하는 코드나 평가가 있는지 찾는다.
3. 응답에 추론을 쓰게 하는 지시가 있으면 빼고 비교한다.
4. 공식 근거가 없는 축(절대 규칙, 위임, 검증)은 자체 eval로 직접 잰다. 결과를 이 프로파일에 남긴다.
5. 공식 Gemini 프롬프팅 가이드가 모델별 행동 서술을 내면 이 문서를 다시 쓴다.

## 관련 자료
- [[antigravity]] — Gemini 4가 도는 주 런타임
- [[other-runtimes]] — Gemini CLI 소비자 서비스 종료
- [[openai-gpt-models]] · [[claude-fable-5-2]] — 비교용 다른 벤더 프로파일

## 출처
- Gemini models — https://ai.google.dev/gemini-api/docs/models (2026-12-27, HTML 원문)
- Prompt design strategies — https://ai.google.dev/gemini-api/docs/prompting-strategies (2026-12-27, HTML 원문)
- 연구 claim: R3:X7, R5:R5-03(V-R5 confirmed)
