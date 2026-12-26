---
name: _README
topic: 08-model-profiles 폴더의 범위, 프로파일 템플릿, 갱신 트리거
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: 내부 설계 (차세대 고도화 2026-12-27), 각 벤더 공식 프롬프팅·마이그레이션 가이드
tags: [model-profile, template, update-trigger, navigation]
status: active
---

# 08-model-profiles: 모델 행동 프로파일

## 핵심 한 줄
모델 자체의 행동 특성(지시 준수 강도, 강조·절대 규칙 반응, 위임·트리거 성향, 조기 종료, 검증 지시 반응, effort)과 "이전 모델용 하네스 중 이 모델에서 불필요하거나 역효과로 공식 확인된 것"만 모은다. 런타임 기능은 [../09-runtime-profiles/_README.md](../09-runtime-profiles/_README.md), 사용자 하네스 판단은 hub와 결정 트리로 간다.

## 이 폴더가 필요한 이유
같은 지시가 모델마다 다르게 작동한다는 것이 2026-09 이후 벤더 공식 가이드의 공통 서술이다. Fable 5.2 가이드는 이전 모델용 지시와 개입 일부가 "비용을 올리거나, 부작용을 내거나, 더 이상 효과가 없었다"고 쓴다 [공식 문서 · Prompting Claude Fable 5.2 · 2026-12-27, R2:B1]. 반대로 Haiku 5.5 가이드는 검증 지시를 추가하라고 권한다 [공식 문서 · Prompting Claude Haiku 5.5 · 2026-12-27, R2:A6]. OpenAI도 모델 전환 때 지시를 한 묶음씩 빼고 같은 eval을 다시 돌리라고 쓴다 [공식 문서 · GPT-5.6 prompting guidance · 2026-12-27, R3:O3]. 그래서 모델 특이 처방은 공통 규칙이 아니라 모델별 문서에 둔다.

## 범위 규칙
- 넣는다: 벤더 공식 가이드·마이그레이션 문서의 행동 서술, 벤더 내부 테스트 수치(방향성으로만), 독립 연구 중 모델 계층(강한 모델 대 약한 모델)에 관한 결과.
- 넣지 않는다: Claude Code·Codex 같은 런타임의 한도·경로·설정 키. 이런 사실은 런타임 프로파일에 쓰고 여기서는 "왜 그 설정이 이 모델에서 중요한가"만 쓴다.
- API 하네스 전용 동작(preserved thinking의 prefix check, `max_tokens` 등)은 "API 하네스 한정"으로 표기한다. Claude Code 사용자는 런타임이 대부분 처리한다.
- 벤더 내부 테스트 수치는 재현할 수 없다. 숫자는 "벤더 내부, 방향성"으로만 인용하고 결론의 유일한 근거로 쓰지 않는다.
- 벤치마크 점수를 실사용 성능으로 일반화하지 않는다.

## 프로파일 목록
| 파일 | 대상 | 상태 |
|---|---|---|
| [[claude-fable-5-2]] | Claude Fable 5.2 (Mythos 5.2 공통 가이드), Fable 5 계보 | 공식 가이드 원문 확인 |
| [[claude-opus-sonnet-5-6]] | Claude Opus 5.6, Sonnet 5.6, 5.5 계보와 차이 | 공식 가이드 원문 확인 |
| [[claude-haiku-5-5]] | Claude Haiku 5.5, 작은 실행 모델 일반 | 공식 가이드 원문 확인 |
| [[openai-gpt-models]] | GPT-6.3 Astra, GPT-5.6 계열 | 공식 가이드 원문 확인 |
| [[google-gemini-models]] | Gemini 4 계열 | 근거 부족, 짧게 유지 |

## 프로파일 템플릿
새 프로파일은 `_TEMPLATE.md`의 frontmatter(`volatility: model`)를 쓰고 본문을 아래 순서로 쓴다. 행동 축은 모든 프로파일에서 같은 이름을 써서 모델 간 비교가 되게 한다. 근거가 없는 축은 지우지 말고 "근거 없음"이라고 쓴다.

```
# <모델명> 행동 프로파일
## 핵심 한 줄
## 기본 사양          (모델 ID, 기본 effort, thinking 방식, 출시일. 수치는 변동하므로 출처 날짜 필수)
## 행동 특성          (아래 8개 축 표. 축마다 근거 표기)
   1. 지시 준수 강도
   2. 과잉 명세·강조 반응
   3. never/always 해석
   4. 트리거·위임 성향
   5. 장기 작업 지속성(조기 종료)
   6. 검증 지시 반응
   7. effort·adaptive thinking
   8. 이전 모델용 하네스 중 불필요·역효과로 공식 확인된 것
## 하네스 함의        (조건부로. "이 모델에서 X를 보면 Y를 검토")
## 적용하지 말아야 할 조건
## 이 모델로 옮길 때 재평가 체크리스트
## 관련 자료
## 출처
```

## 갱신 트리거
| 트리거 | 확인할 곳 | 할 일 |
|---|---|---|
| 새 모델 출시 | Claude Platform release notes, OpenAI latest-model 가이드, Gemini models 페이지 | 새 프로파일 추가. 이전 프로파일은 Latest 표에서 빠지면 `status: historical` |
| 공식 프롬프팅·마이그레이션 가이드 개정 | 각 모델 가이드 페이지 | 바뀐 축만 제자리 개정, `revision_note` 기록 |
| 런타임 기본 모델 교체 | 런타임 CHANGELOG | 해당 런타임 프로파일과 이 폴더의 체크리스트를 함께 본다 |
| 독립 연구가 벤더 서술과 충돌 | 07-llm-theory, 연구 라운드 산출물 | 충돌을 해당 축에 병기. 한쪽을 지우지 않는다 |

모델을 바꾼 뒤의 실제 작업 순서(제거 실험, eval 재실행)는 [[harness-lightening-and-removal]]과 [[model-adaptive-harness]]가 맡는다. 이 폴더는 그 절차의 입력이다.

## 관련 자료
- [../09-runtime-profiles/_README.md](../09-runtime-profiles/_README.md) — 런타임 기능 프로파일
- [[model-adaptive-harness]] — 모델이 바뀔 때의 결정 hub
- [[harness-lightening-and-removal]] — 규칙 제거·경량화 절차
- [[harness-design-principles]] — Model Adaptability 원리

## 출처
- https://platform.claude.com/docs/en/release-notes/overview (2026-12-27, 원문, R2:A2·V-R2#2)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (2026-12-27, 원문)
- https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md (2026-12-27, 원문)
- 연구 산출물: `evidence/harness-engineering-20261227/research/R2-anthropic.md`, `R3-openai-cross.md`, 검증 `V-R2.md`, `V-R3.md`
