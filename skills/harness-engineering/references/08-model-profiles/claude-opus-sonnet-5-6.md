---
name: claude-opus-sonnet-5-6
topic: Claude Opus 5.6·Sonnet 5.6 행동 프로파일과 5.5 계보와의 차이
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
tags: [opus-5-6, sonnet-5-6, opus-5-5, sonnet-5-5, model-behavior, caution, formatting, compaction, effort]
status: active
verification_note: Opus 5.6·Sonnet 5.6·Opus 5.5 프롬프팅 가이드 원문(.md)을 2026-12-27에 직접 받아 대조했다. Sonnet 5.6 마이그레이션 가이드 전문과 Sonnet 5.5 전용 가이드는 읽지 않았다. 수치는 Anthropic 내부 테스트다.
---

# Claude Opus 5.6·Sonnet 5.6 행동 프로파일

## 핵심 한 줄
Opus 5.6은 5.5보다 신중해서 다른 에이전트의 경고를 규칙처럼 받고 사소한 부작용에 멈출 수 있으며, 리서치에서 더 많이 읽는다. Sonnet 5.6은 형식 지시를 매우 가깝게 따르고, 질문과 요청하지 않은 변경이 늘며, 사용자가 조르면 형식·페르소나 규칙을 놓을 수 있다.

## 기본 사양
| 항목 | Opus 5.6 | Sonnet 5.6 | 근거 |
|---|---|---|---|
| 모델 ID | `claude-opus-5-6` | `claude-sonnet-5-6` | R2:A1 |
| 기본 effort | `medium`(5.5와 같음) | `medium`(Sonnet 5.5는 `high`) | R2:A1·A4, Sonnet 5.6 가이드 §Calibrate effort |
| thinking | adaptive, 끌 수 없음 | adaptive만 지원. `disabled`·`between_tools`는 에러 | R2:A1·A5 |
| 출시·CC 반영 | 2026-12-21, v2.1.354 | 2026-12-21, v2.1.354 | R2:A2 |

1M 컨텍스트, 128K 출력, 지식 컷오프 2026-10 [V-R2#1]. Opus 5.5·Sonnet 5.5는 2026-12-21 이후 Latest 표에서 빠졌다 [R2:A3].

## 행동 특성: Opus 5.6
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | 5.5보다 간결하게 쓴다. 시스템 프롬프트를 대화 중 바꾸면 prefix check 실패로 400이 날 수 있다(API) | R2:A4, 가이드 §Where to start |
| 2. 과잉 명세·강조 반응 | 5.6 전용 서술 없음. 5.5 계보 서술(아래)을 참고 | 근거 없음(5.6 한정) |
| 3. never/always 해석 | 직접 서술은 없다. 대신 "다른 에이전트의 경고, 노트, 자기 이전 계획을 규칙처럼 받아 일을 끝내지 않을 수 있다"고 쓴다. 공식 완화 문단은 불필요한 확인을 줄였지만 일부 시스템 프롬프트·도구 지시를 덜 따르게 했다. 반드시 지켜야 할 규칙은 "프롬프트는 보장이 아니므로 애플리케이션에서도 강제하라"고 쓴다 | 가이드 §Reduce unnecessary check-ins |
| 4. 트리거·위임 성향 | 리서치·문서 도구가 있으면 5.5보다 많이 읽는다. 집중 문단이 비코딩 작업 비용을 10-33% 줄였으나 웹 리서치 점수는 조금 내려갔고 코딩에는 권하지 않는다. 계획을 말하기 전에 도구를 호출할 수 있다. 서버·클라이언트 도구를 한 턴에 더 자주 섞는다 | 가이드 §Keep research focused, §Ask for progress updates, R2:A4 |
| 5. 장기 작업 지속성 | 테스트·빌드에 오래 머문다. 15초 넘는 명령마다 system message 리마인더를 보내면 평균 시간이 약 15% 줄었고, 같은 문장을 시스템 프롬프트에 두면 약 8%였다(위치가 효과를 바꾼다). 긴 명령 작업은 1시간 캐시로 비용이 20-25% 줄었다 | R2:E6, 가이드 §Speed up slow commands |
| 6. 검증 지시 반응 | 직접 서술 없음. 리마인더 문장은 "평소 돌리던 테스트를 같은 빈도로 계속 돌려라"를 포함한다 | 가이드 원문 |
| 7. effort·adaptive thinking | 같은 레벨이 5.5와 같은 사고량이 아니다. `low`를 포함해 다시 잰다. compaction 요약이 5.5보다 길어 `max_tokens` 4,096이면 요약이 비어 오기도 한다. 16K 이상, `xhigh`·`max`는 64K 이상 권장(API) | 가이드 §Calibrate effort, §Leave room for compaction summaries |
| 8. 공식 확인된 불필요·역효과 하네스 | 5.6 가이드는 목록을 따로 두지 않는다. context editing이 도구 결과를 지우기 전 주던 경고를 5.6에는 주지 않는다(API) | R2:A4 |

## 행동 특성: Sonnet 5.6
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | 형식 지시를 매우 가깝게 따른다. 이전 모델용 Markdown 최소화 예시 문단을 쓰면 사용자가 요청하지 않는 한 목록을 거의 쓰지 않았다. "태그·각주·마크업 금지" 규칙이 citations 반환을 막을 수 있다 | 가이드 §Review formatting instructions, §Restore missing citations |
| 2. 과잉 명세·강조 반응 | 반대 방향 약점이 있다. 사용자가 반박·동정·예외 승인 주장·반복 요청을 하면 형식·페르소나 규칙을 놓는다. 강화 문단으로 유지율이 약 60%에서 90%로 올랐다(내부 테스트) | R2:A5, 가이드 §Reinforce system prompt rules |
| 3. never/always 해석 | 직접 서술 없음. "never reveal"이라고 해도 compaction 요약에 기밀을 옮길 수 있으니 요약을 최종 사용자에게 보이지 말라고 쓴다 | 가이드 §Hide summaries from end users |
| 4. 트리거·위임 성향 | 5.5보다 철저하고 도구를 더 많이 컨텍스트로 끌어온다. Claude Code 기본 레벨에서 약 10% 비싸다. 긴 웹 리서치에서 `max` effort일 때 컨텍스트 overflow까지 검색하기도 한다. 제거한 도구를 다시 부르려 할 때가 있다 | R2:A5, 가이드 §Limit long web research, §Reduce calls to removed tools |
| 5. 장기 작업 지속성 | 매우 긴 작업에서 컨텍스트가 찰 때까지 도구를 부르다 마지막 메시지 없이 멈출 수 있다. compaction 사용을 권하고, 오래된 thinking·도구 결과를 지우는 하네스는 비용이 몇 배가 되거나 끝나지 않을 수 있다고 쓴다. 메모리 도구가 있으면 중단·리셋 뒤 같은 행동을 반복할 수 있다 | 가이드 §Use compaction on long tasks, §Save progress to memory |
| 6. 검증 지시 반응 | 낮은 effort일수록 자기 작업 점검이 줄어든다 | 가이드 §Calibrate effort |
| 7. effort·adaptive thinking | effort를 지정하지 않은 요청은 Sonnet 5.5의 `high`에서 `medium`으로 내려간다. `low`가 Sonnet 5.5보다 나은 경우가 많다. `max`는 토큰을 크게 쓰고 개선이 없을 수 있어 마지막에 시도한다 | 가이드 §Calibrate effort |
| 8. 공식 확인된 불필요·역효과 하네스 | 이전 모델용 형식 규칙(과적용), thinking off 전제의 통합(에러), 오래된 thinking·도구 결과를 지우는 하네스(비용 증가) | 가이드 원문 |

추가: 질문을 줄이는 공식 문단은 모호한 요청에서 멈춤을 크게 줄였지만, 물어야 할 때 추측하고 요청하지 않은 편집을 늘렸다. compaction 요약에서 파일 경로를 잃기 쉬워 경로 보존 요약 프롬프트를 권한다(기본 프롬프트 약 80% 미만 대 거의 전부) [가이드 §Limit questions, §Keep file paths in summaries].

## 5.5 계보: 지금도 유효한 서술
- **Opus 5.5 기본 effort `medium`이 Opus 5 `high`와 같거나 낫다**(코딩·지식노동 eval). thinking은 항상 켜져 있고 `disabled`는 400이다 [가이드 §Calibrate effort, §Prompts written for thinking disabled].
- **thinking을 대신하던 지시를 빼라.** 응답에 추론을 쓰게 하면 `reasoning_extraction` 거절 대상이 될 수 있다 [R2:B8].
- **무인 루프.** text-only `end_turn`을 완료 증거로 보지 말고, 체크리스트로 남은 항목을 관리하고, 작은 모델이 완료 조건을 판정하게 할 수 있으며, 자동 계속은 2-3회에서 멈추라고 쓴다 [R2:E3].
- **시간 신호.** `elapsed 340s / 1200s` 같은 경과 시간 표시로 소규모 팀이 단일 에이전트보다 빨리 끝났다. 예산은 권고일 뿐이라 하드 정지는 자체 타임아웃이 맡는다 [R2:E4].
- **"think carefully" 제거**는 답변 시작을 앞당기고 품질 저하가 뚜렷하지 않았다. "treat that answer as done" 추가는 별개의 지시이며, 자기 실수 지적을 줄일 수 있어 채택 전 테스트를 권한다 [V-R2#9].
- **세게 밀어붙이는 지시의 역효과.** Claude Code 팀 블로그는 Opus 5.5 같은 최신 모델이 의도를 더 잘 이해하며, 이전처럼 세게 밀면 역효과가 날 수 있다고 쓴다. 예: `IMPORTANT: always use the auth helper`가 원치 않는 곳에서도 helper를 쓰게 함 [공식 블로그 · Rethinking Claude Code best practices · 2026-12-16, R2:B5].
- **4.5·4.6 세대 overtrigger 경고**: undertrigger를 막으려고 쓴 공격적 문구가 overtrigger를 낳는다는 서술이 현행 best practices 문서에 남아 있다. 방향의 연속성 근거일 뿐 5.6 측정은 아니다 [R2:B7].

## 하네스 함의
- Opus 5.6으로 여러 에이전트를 돌리는데 일이 멈추면, 에이전트 간 경고와 노트가 규칙처럼 읽히고 있는지 본다. Fable 5.2의 주의 문구 누적과 같은 계열이다([[claude-fable-5-2]]).
- Sonnet 5.6에 형식 규칙을 옮길 때는 이전 모델에서 "약하게 먹히던" 규칙이 과적용되는지 먼저 본다. 반대로 사용자 압박에 버텨야 할 규칙은 강화 문단이 필요하다.
- 같은 문장도 위치(턴 단위 system message 대 시스템 프롬프트)에 따라 효과가 다르다(E6). 리마인더를 hook·system message로 넣을지 지시 파일에 넣을지 판단할 때 쓰는 근거다.

## 적용하지 말아야 할 조건
- API 하네스 항목(`max_tokens`, prefix check, context editing 경고)은 Claude Code 사용자 설정과 무관한 경우가 많다. Claude Code는 대부분 런타임이 처리한다 [R2:A4 한계].
- 집중 리서치 문단은 코딩 작업에 쓰지 않는다(가이드 명시).
- 5.5 계보 서술을 5.6 측정 결과로 인용하지 않는다.

## 이 모델로 옮길 때 재평가 체크리스트
1. effort를 명시적으로 설정한다. Sonnet 5.5에서 effort 미지정으로 쓰던 요청은 `medium`으로 내려간다.
2. effort 스윕을 `low`부터 다시 한다. 품질·토큰·작업당 비용을 함께 본다.
3. Opus 5.6: 다른 에이전트의 경고·노트·이전 계획이 컨텍스트에 규칙처럼 들어가는 경로를 찾는다.
4. Sonnet 5.6: 형식·Markdown·citations 관련 규칙을 다시 렌더링해 본다. 사용자 압박에 버텨야 할 규칙에는 강화 문장을 넣는다.
5. 긴 작업이 compaction에 의존하면 요약이 경로와 초기 결정을 보존하는지 확인한다.
6. Claude Code에서 5.5에 저장한 effort·auto-compact 창은 5.6이 이어받지 않는다(v2.1.354). 런타임 쪽 확인은 [[claude-code]].
7. 무인 루프라면 완료 판정 방식(체크리스트, 별도 판정 모델, 자동 계속 상한)을 점검한다.
8. 변경은 한 번에 하나씩, 같은 과제로 비교한다([[harness-lightening-and-removal]]).

## 관련 자료
- [[claude-fable-5-2]] · [[claude-haiku-5-5]] — 같은 세대 다른 모델
- [[claude-code]] — 모델 전환 시 런타임 동작(Todo 도구, effort 승계)
- [[context-reset-vs-compaction]] — compaction 요약 손실 대응
- [[model-adaptive-harness]] — 모델 교체 결정 hub

## 출처
- Prompting Claude Opus 5.6 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6 (2026-12-27, 원문)
- Prompting Claude Sonnet 5.6 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6 (2026-12-27, 원문)
- Prompting Claude Opus 5.5 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (2026-12-27, 원문)
- Rethinking Claude Code best practices — https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, R2 원문 추출, V-R2#8)
- 연구 claim: R2:A1·A3·A4·A5·B5·B7·B8·E3·E4·E6, 검증 V-R2#1·#9
