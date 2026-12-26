---
name: claude-fable-5-2
topic: Claude Fable 5.2 행동 프로파일: 지시를 가깝게 따르고, never를 절대로 읽고, 누적된 주의 문구에 멈춘다
category: 08-model-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
tags: [fable-5-2, mythos-5-2, model-behavior, never-absolute, caution-pileup, delegation, effort, stale-harness]
status: active
verification_note: Fable 5.2·Fable 5 프롬프팅 가이드 원문(.md)을 2026-12-27에 직접 받아 대조했다. 수치는 모두 Anthropic 내부 테스트이며 재현하지 않았다. 마이그레이션 가이드 전문은 읽지 않았다.
---

# Claude Fable 5.2 행동 프로파일

## 핵심 한 줄
Fable 5.2는 지시와 문체 규칙을 가깝게 따르고, "never"가 든 지시를 절대 규칙으로 읽으며, 메모리·노트에 쌓인 주의 문구 때문에 불필요한 승인을 구한다. 이전 모델용 하네스 7종이 이 모델에서 비용·부작용·무효로 공식 지목됐다.

## 기본 사양
- 모델 ID `claude-fable-5-2`. 기본 effort `high`. thinking은 adaptive이며 끌 수 없다. 1M 컨텍스트, 128K 출력, 지식 컷오프 2026-06 [공식 문서 · Models overview · 2026-12-27, R2:A1, V-R2#1].
- 출시 2026-11-09(Mythos 5.2 동시, Mythos는 제한 제공). Claude Code 반영 v2.1.321 [공식 문서 · release notes, CHANGELOG · 2026-12-27, R2:A2].
- 계보: Fable 5(2026-06-09 출시) → Fable 5.1(2026-09-01) → Fable 5.2 [V-R2#6, R2:A2].

## 행동 특성
| 축 | 관찰 | 근거 |
|---|---|---|
| 1. 지시 준수 강도 | 문체 규칙을 가깝게 따른다. "한 문장에 지시 하나, 20단어 이하" 같은 하드 한도는 글을 끊기게 만든다. Fable 5 계보부터 짧은 지시 하나로 여러 행동을 조향할 수 있다고 쓴다 | Fable 5.2 가이드 §Review, Fable 5 가이드 §Strong instruction following |
| 2. 과잉 명세·강조 반응 | Fable 5 가이드: 이전 모델용 스킬은 "too prescriptive"라 출력 품질을 떨어뜨릴 수 있다. 기본 성능이 더 나으면 오래된 지시 제거를 검토하라 | R2:B2, V-R2#6 |
| 3. never/always 해석 | "The model treats an instruction that contains 'never' as absolute." "never delete files" 대신 "ask for approval before deleting files"처럼 범위를 쓰라고 권한다 | R2:B3, V-R2#7 |
| 4. 트리거·위임 성향 | 위임량은 하네스에 달렸다. 최소 서브에이전트 도구와 짧은 과제에서는 거의 위임하지 않고, 위임을 권하는 제품 프롬프트에서는 쉽게 위임한다. `xhigh`·`max`에서는 자기 작업 리뷰에 서브에이전트를 쓴다. 과위임 시 도구 설명에 서브에이전트 비용을 길게 쓰면 수가 약 절반으로 줄었다(high, 내부 테스트) | R2:E5 |
| 5. 장기 작업 지속성 | 긴 다단계 작업에서 일이 남았는데 턴을 끝낼 때가 있다. `low`·`medium`에서 더 잦다. 공식 "Finishing work" 문단으로 이어갈 수 있던 미완료 세션이 약 절반으로 줄었고 출력 토큰은 약 30% 늘었다(내부 테스트). 이 문단을 쓰면 위험·비가역 동작의 자체 확인 단계를 유지하라고 함께 쓴다 | 가이드 §Finish the whole task |
| 6. 검증 지시 반응 | "stop and review at the first error" 같은 정지 조건이 자율 작업을 막는다. 필요 없는 정지 조건은 빼거나 좁히라고 쓴다. 완료 전 검증 자체를 빼라는 서술은 없다. Fable 5 계보는 fresh-context 검증 서브에이전트가 자기 비평보다 낫고, 진행 보고를 도구 결과와 대조시키면 허위 상태 보고가 거의 사라졌다고 쓴다 | R2:B4, Fable 5 가이드 §Recommended scaffolding, §Ground progress claims |
| 7. effort·adaptive thinking | 대부분의 이득은 `high`에서 나온다. `xhigh`는 내부 코딩 eval에서 점수를 조금 올리고 토큰을 크게 늘렸다. `high` 이상에서는 인사에도 생각한다. "answer directly without deliberating"은 `medium` 이상에서 생각을 멈추지 못한다(Fable 5.1은 따랐다). effort는 답변 길이에는 영향이 작다. 이전 모델에서 맞춘 effort를 옮기지 말고 다시 재라 | 가이드 §Calibrate effort, R2:C1·C3 |
| 8. 공식 확인된 불필요·역효과 하네스 | 아래 7종 | R2:B1(V-R2#5 정정: 6종이 아니라 7종) |

### 8. 이전 모델용 하네스 7종 [공식 문서 · Fable 5.2 가이드 §Review prompts and harnesses designed for earlier models · 2026-12-27]
1. **상시 위임 지시.** 시스템 프롬프트·스킬·에이전트 파일의 "위임하라" 문장. 과위임이 보이면 제거.
2. **모델에게 보여준 토큰 예산.** 큰 예산 표시를 빼자 `high`·`xhigh` 코딩 과제에서 비용이 줄고 성능은 같았다. API `task_budgets` beta는 테스트 범위 밖이다.
3. **이전 턴을 편집하는 하네스 코드.** preserved thinking 때문에 system·tools·이전 메시지를 바꾸면 그 뒤 thinking 블록이 무효가 되고 Messages API는 400을 낸다. compaction·context editing 외에는 append-only. API 하네스 한정.
4. **"treat that answer as done" 문장.** Opus 5.5 가이드가 chat용으로 제시한 문장이다. Fable 5.2에서는 후속 질문의 생각이 줄고 이전 답의 실수를 지적할 가능성이 "far less likely"가 됐다. Opus 5.5 가이드도 같은 방향의 부작용을 경고한다. 효과 방향은 같고 정도가 다르다(V-R2#9, R2:B9의 "정반대 효과"는 반박됨).
5. **덜 생각하라는 지시.** 효과 없음. effort를 낮춘다.
6. **문체 하드 규칙.** 가깝게 따르므로 필요 없는 규칙을 먼저 뺀다.
7. **쌓인 규칙·노트·메모리.** 모델이 직접 쓴 것도 있다. 이유가 사라진 주의 문구는 지우고, 절대 규칙은 범위와 이유를 붙여 다시 쓴다. 이미 막힌 시스템은 메모리를 다듬은 뒤 재시작을 검토한다.

### 그 밖의 행동
- **주의 문구 누적과 승인 정체.** 과거 세션의 주의 문구가 메모리·노트·지시 파일로 쌓이면 불필요한 승인을 구한다. 초기 테스트에서는 주로 여러 에이전트가 함께 일할 때 보였다. 승인 규칙에 "대화 밖 사람에게 메시지 보내기"를 넣자 일상 요청의 약 절반을 보류했다(내부 테스트) [가이드 §Keep caution from piling up, §Approvals].
- **코드 소유 문장 민감도.** "이 코드베이스의 소유자이자 장기 유지보수자"라는 문장이 있으면 중복 코드 통합이 10% 미만에서 약 75%로 늘고 출력 토큰은 70-80% 늘었다. "drive-by refactor 금지" 같은 범위 규칙을 같은 프롬프트 앞에 둬도 절반 이상 통합했다. 사용자 소유 코드에서는 이 문장을 쓰지 않는다 [가이드 §Say who owns the code].
- **긴 턴의 침묵.** 긴 도구 호출 구간에서 사용자 대상 텍스트를 적게 쓴다. 진행 업데이트는 progress-update thinking 블록으로 오며 기본 `display: "omitted"`에서는 비어 있다 [가이드 §Keep users informed].

## 하네스 함의
- 사용자 지시 파일에 "never X"가 있고 X가 판단형이면 범위와 이유를 붙인 문장으로 바꾼다. X가 되돌릴 수 없는 동작이면 문장이 아니라 deny rule·hook·CI로 옮긴다. 배치 판단은 [[enforcement-placement-and-promotion]].
- 검증 규칙을 두 종류로 나눈다. 완료를 선언하기 전에 증거를 요구하는 규칙은 이 모델에서 공식 경고 대상이 아니다. 진행 중 첫 에러에서 멈추게 하는 정지 조건형 규칙은 축소 검토 대상이다(R2 시사점 충돌 1).
- 메모리와 피드백 노트는 주의 문구의 원천이다. 정기 정리 대상으로 본다.
- 이 모델이 서브에이전트를 과하게 쓰면 먼저 상시 위임 문장을 찾는다. 도구 설명 변경은 그다음이다.

## 적용하지 말아야 할 조건
- Fable 5·5.1 전용 서술을 Fable 5.2 사실로 쓰지 않는다. 위 표의 Fable 5 계보 항목은 방향 참고다.
- 위 수치를 다른 Claude 모델이나 다른 벤더 모델에 그대로 옮기지 않는다. 가이드는 대상 모델에서 측정했다고 밝힌다.
- 작은 실행 모델(Haiku 5.5)을 서브에이전트로 쓰는 경우 검증 지시 축소는 반대 방향이다. [[claude-haiku-5-5]]
- preserved thinking·`max_tokens` 항목은 API 하네스용이다. Claude Code 사용자의 설정 판단은 [[claude-code]]로 간다.

## 이 모델로 옮길 때 재평가 체크리스트
1. effort 스윕을 다시 한다. 이전 모델의 effort를 그대로 쓰지 않는다. `medium`에서 eval이 버티는지 먼저 본다.
2. 지시 파일·스킬·에이전트 파일에서 "위임하라" 문장을 찾아 과위임 여부를 잰 뒤 제거를 결정한다.
3. "never/always/IMPORTANT" 문장을 목록화하고 판단형(범위+이유로 재작성)과 불변식(결정론 장치로 이동)으로 나눈다.
4. 메모리·노트에서 이유가 사라진 주의 문구를 지운다.
5. 진행 중 정지 조건형 검증 규칙을 찾아 좁힌다. 완료 전 검증 규칙은 유지한다.
6. 문체 하드 규칙과 "덜 생각하라" 문장을 뺀다.
7. 모델에게 토큰 잔량·예산을 보여주는 장치가 있으면 끈 상태로 비교한다.
8. API 하네스라면 이전 턴 편집 코드를 찾는다. Claude Code라면 `/doctor prompt-audit`로 이전 모델용 지시를 점검한다([[claude-code]]).
9. 각 변경은 한 번에 하나씩, 같은 과제로 전후를 비교한다. 절차는 [[harness-lightening-and-removal]].

## 관련 자료
- [[claude-opus-sonnet-5-6]] — 같은 세대 Opus·Sonnet과의 차이
- [[claude-haiku-5-5]] — 검증 지시가 반대 방향인 작은 모델
- [[fable-5-harness-implications]] — Fable 5 시점 기록(historical)
- [[stale-assumption-family]] — 이전 모델 전제가 남는 실패 유형
- [[model-adaptive-harness]] — 모델 교체 결정 hub

## 출처
- Prompting Claude Fable 5.2 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (2026-12-27, 원문 .md 전체)
- Prompting Claude Fable 5 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5 (2026-12-27, 원문 .md 전체)
- Models overview, release notes (R2:A1·A2, V-R2#1·#2)
- 연구 claim: R2:B1·B2·B3·B4·B9·C1·C3·E5, 검증 V-R2#5·#6·#7·#9 (`evidence/harness-engineering-20261227/research/`)
