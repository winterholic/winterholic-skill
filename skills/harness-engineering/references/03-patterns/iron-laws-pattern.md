---
name: iron-laws-pattern
topic: Iron Laws — 도그마틱 룰의 가치와 한계, 최신 모델에서 절대 문구가 낳는 부작용
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: model
source: obra/superpowers 외부 관찰 · Prompting Claude Fable 5.2 · Rethinking Claude Code best practices(2026-12-16) · arXiv 2612.41450(preprint)
tags: [iron-law, dogma, enforcement, prompt-pressure, never, absolute-rules, trade-off]
status: revised-2026-12-27
revision_note: 최신 모델의 절대 문구 해석에 관한 공식 근거(Fable 5.2 "never는 절대 규칙", Claude Code 블로그 "산문 never/always는 결국 모델 재량", Opus 4.5+ 공격적 문구 완화)를 추가하고, 정말 깨지면 안 되는 규칙은 hook·deny rule·CI로 옮기라는 결론을 넣었다. 깨진 링크 2개를 고쳤다.
verification_note: "Iron Law"·"NO X WITHOUT Y"는 obra/superpowers의 커뮤니티 관행이다. 블로그 문장은 V-R2 대조 원문("is still up to the model")을 따른다.
---

# Iron Laws 패턴

## 핵심 한 줄
"NO X WITHOUT Y" 같은 절대 규칙은 합리화를 막는 데 쓰였지만, 최신 모델에서는 **과적용**(원치 않는 곳까지 지킴)과 **불확실한 강제력**(산문은 결국 모델 재량)이라는 두 부작용이 공식화됐다. 정말 깨지면 안 되는 규칙은 hook·deny rule·CI로 옮기고, 판단형 규칙은 범위와 이유를 붙인 평서문으로 쓴다.

## 1. Iron Law의 형태

- 단순·강한 한 줄: "X 없이는 Y 금지"
- Red Flags 표: skip을 정당화하는 표현("just this once", "good enough")을 미리 나열
- 우회 차단 문구: "Violating the letter is violating the spirit"

superpowers의 대표 3개 [Community Observation · obra/superpowers]:

| 룰 | 도메인 |
|---|---|
| NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST | TDD |
| NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST | Debugging |
| NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE | Verification |

메커니즘은 결정론적 게이트가 아니라 프롬프트 압력이다.

## 2. 최신 모델에서 바뀐 것

- **절대 문구는 문자 그대로 읽힌다(Fable 5.2).** "The model treats an instruction that contains "never" as absolute." 예로 "never delete files" 대신 "ask for approval before deleting files"를 권한다. 이유가 사라진 주의 문구는 지우고, 절대 규칙은 범위와 이유를 붙여 다시 쓰라고 한다 [Official Doc · Prompting Claude Fable 5.2 · R2:B3, V-R2 #7]. 이 진술의 출처는 Fable 5.2 가이드에 한정된다.
- **강하게 밀면 역효과.** Opus 5.5 이후 모델은 의도를 잘 이해하므로 예전처럼 밀면 "it can even work against you". 예: `IMPORTANT: always use the auth helper`가 원치 않는 곳에서도 helper를 쓰게 했다 [Official Eng/Blog · R2:B5]. 4.5/4.6 세대 문서도 공격적 문구를 누그러뜨리라고 했다 [Official Doc · R1a:C6].
- **산문 규칙의 강제력은 보장되지 않는다.** "A never or always in your CLAUDE.md is still up to the model." 그래서 정말 깨지면 안 되면 "it should be a deny rule, a hook or a CI check"이고, 판정 질문은 "if Claude gets this wrong once, can you take it back?"이다 [Official Eng/Blog · claude.dev 2026-12-16 · R2:B6, V-R2 #8 원문 대조].
- **정지 조건형 규칙도 재검토 대상.** "첫 에러에서 멈춰 검토" 같은 조건은 자율 작업을 막을 수 있으니 필요 없는 정지 조건은 좁히되, 위험·비가역 행동의 확인 단계는 유지하라고 한다. 관찰은 주로 여러 에이전트가 함께 일할 때였다 [Official Doc · Fable 5.2 · R2:B4].

종합하면 같은 규칙이라도 둘로 나뉜다. 완료 선언 조건형("증거 없이 완료라고 말하지 않는다")은 유지 근거가 있고, 진행 정지 조건형("두 번째 시도에서 멈춘다")은 모델에 따라 비용이 될 수 있다. 어느 쪽인지 판정은 사용자 몫이다.

## 3. 프롬프트 vs 구조 — 근거

- 하네스 자기개선 실험에서 held-out으로 전이된 편집은 재시도·테스트 재실행을 강제하는 control-flow guard였고, 열린 검증 프롬프트는 전이되지 않았다 [Preprint · arXiv 2612.41450 · R4:C-11, 제출 3일 된 v1·궤적 1회 점추정].
- 검색 에이전트는 실패 소스를 97~100% "쓸모없다"고 판단하면서도 그 판단으로 멈추지 않았고, 하네스가 정지 규칙을 강제했을 때만 증거를 따랐다(Claude Sonnet 5는 부분 예외) [Preprint · arXiv 2610.06191 · R4:C-18, V-R4 #12].
- 근저 이론: [[harness-structure-vs-prose]].

## 4. 쓰는 법: 3분기

| 규칙 성격 | 위치 | 예 |
|---|---|---|
| 한 번 틀리면 되돌릴 수 없다 | deny rule·hook·sandbox·CI | 비밀 파일 접근, 강제 push |
| 판단이 필요하다 | 범위와 이유를 붙인 평서문 | "보안 관련 변경은 근거를 먼저 확인한다. 이유: …" |
| 이유가 사라졌다 | 삭제 | 몇 달 전 실수에 대한 수정 문구 |

배치 기준과 승격 절차는 [[enforcement-placement-and-promotion]].

## 5. 이벤트성 트리거로 한정하기

통째 도입 대신 사건이 생길 때만 작동하게 두면 trivial 작업과 충돌하지 않는다.

| 규칙 | 트리거 이벤트 |
|---|---|
| verification | 완료·통과 주장 직전 |
| systematic-debugging | 같은 에러 두 번째 시도 |
| receiving-review | 리뷰·피드백 응답 시 |

"Default to discussion" 같은 사용자 원칙과도 이 방식이 맞는다. 토론·질문 맥락에서 명령형 규칙이 발동하면 의도와 충돌한다.

## 적용하지 말아야 할 조건

- 오타 수정, import 정리, CSS 두 줄 같은 작업에 절차 의식을 강제하지 않는다.
- 결정론이 필요한 규칙을 대문자 문구로 해결하려 하지 않는다. 그 경우는 hook이다.
- Fable 5.2 가이드의 "never는 절대"를 다른 모델에도 측정 없이 일반화하지 않는다.

## 관련 자료
- [[rule-over-enforcement]] — 규칙 과잉 안티패턴
- [[hooks]] — 결정론적 강제 수단
- [[enforcement-placement-and-promotion]] — 규칙을 어디에 둘지, 언제 hook으로 올릴지
- [[harness-structure-vs-prose]] — 구조 대 산문
- [[skills-in-practice-anthropic]] — anti-railroading
- [[claude-fable-5-2]] — 모델 프로파일

## 출처
- https://github.com/obra/superpowers (커뮤니티 관행, Anthropic 공식 아님)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 §Keep caution from piling up (2026-12-27, 원문 대조: V-R2)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16 게시, 2026-12-27 HTML 원문 대조: V-R2)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (2026-12-27, full)
- arXiv 2612.41450, 2610.06191 (preprint, 2026-12-27)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1a C6, R2 B3·B4·B5·B6, R4 C-11·C-18
