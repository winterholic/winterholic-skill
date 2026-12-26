---
name: fable-5-harness-implications
topic: Fable 5 거동 변화가 하네스 튜닝에 주는 함의 — "A Field Guide to Fable" (2026-07)
category: 01-fundamentals
added: 2026-07-07
source: https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns (Thariq Shihipar, Claude Code 팀. WebFetch 직접 확인 2026-07-07. 게재일 07-03 vs 블로그 목록 07-06 상이 — 확인 필요)
tags: [fable-5, model-behavior, over-specification, railroading, unknowns]
volatility: model
status: historical
revision_note: 2026-12-27 historical 전환. Fable 5 시점(2026-07) 관찰 기록으로 보존한다. 현행 모델 행동은 08-model-profiles/claude-fable-5-2 로 옮겼다. '검증 게이트형 룰은 이 경고와 무관' 판단을 Fable 5.2 가이드 기준으로 정정하고, 놓쳤던 Fable 5 공식 가이드 문장을 보강했다.
verification_note: 본문 직접 fetch. "the map is not the territory" 인용은 검색 스니펫 경유이며 정확 문구 재확인 필요. Fable 5 출시일은 release notes 기준 2026-06-09(V-R2#6). 블로그 게재일 07-03/07-06 불일치는 미해결.
---

# Fable 5 — 하네스 튜닝 전제의 변화

> 현재 상태는 [[claude-code]] 또는 [[claude-fable-5-2]] 를 보라. 이 문서는 Fable 5 시점(2026-07-07) 기록이다(historical). 현행 lineup은 Fable 5.2·Opus 5.6·Sonnet 5.6·Haiku 5.5다.
>
> **정정(2026-12-27)**: ① 아래 "검증 게이트형 룰은 이 경고와 무관"은 절반만 맞다. Fable 5.2 가이드는 "stop and review at the first error" 같은 **진행 중 정지 조건형** 검증이 자율 작업을 막는다고 쓴다(R2:B4). **완료 선언 조건형** 검증은 공식 경고 대상이 아니다. 두 종류를 나눠 판단한다. ② 이 문서가 놓친 Fable 5 공식 가이드 문장: "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality."(R2:B2) ③ 같은 가이드는 fresh-context 검증 서브에이전트가 자기 비평보다 낫다고도 쓴다.

## 핵심 한 줄
Fable 5에서 병목은 모델 능력이 아니라 **사용자가 모델의 unknown을 드러내고 해소해주는 능력**으로 이동 — 그리고 **과잉 명세가 이제 명시적 위험**: "If you are too specific, Claude will follow your instructions even when a pivot may be more appropriate."

## 공식 필드 가이드 요지

1. **과잉 명세의 위험 (하네스 직결)**: 지시를 잘 따르는 모델일수록 잘못된/경직된 지시도 잘 따른다. 완결된 사전 명세보다 반복 정제·사고 파트너 프레이밍 권장. → CLAUDE.md·스킬의 iron-law식 강제 지시가 Fable에선 railroading 비용이 커짐.
2. **"the map is not the territory"**: 프롬프트·스킬·CLAUDE.md·컨텍스트는 작업의 표상이지 작업 자체가 아님 — 하네스 파일을 아무리 다듬어도 실제 작업의 unknown은 남는다는 프레임 (스니펫 인용, 정확 문구 확인 필요).
3. **소스 코드 > 산문 설명**: "the absolute best reference is source code" — 컨텍스트에 설명문 대신 실코드 참조를 넣는 쪽이 우수.
4. **권장 기법**: blind-spot 패스(unknown unknowns 열거 요청)·구현 전 프로토타입 복수 변형·구조화 인터뷰(한 번에 하나씩 질문)·구현 중 이탈 노트 + 엣지케이스는 보수적 선택·구현 후 퀴즈식 검증. 모호성 발견은 계획 단계 1회가 아니라 구현 내내 지속.
5. 핵심 verbatim: "The quality of the work is bottlenecked by my ability to clarify its unknowns."

## 자문에의 함의

- **기존 자료와의 긴장**: [[../03-patterns/iron-laws-pattern]]·강제형 훅/룰은 "모델이 지시를 안 따른다" 시대의 처방. Fable에선 반대 방향 실패(따르지 말아야 할 때도 따름)가 공식 경고됨 — 사용자 셋업의 강제 장치 점검 시 "이 룰이 pivot을 막을 수 있는가"를 새 질문으로.
- [[../03-patterns/skills-in-practice-anthropic]]의 anti-railroading과 같은 축 — 스킬 지침은 정보 제공 + 적응 여지.
- 사용자 셋업의 verification-before-completion·systematic-debugging 같은 **검증 게이트형** 룰은 이 경고와 무관 (행동 자유를 줄이는 게 아니라 완료 선언 조건을 거는 것).

## 관련 자료
- [[../03-patterns/iron-laws-pattern]] · [[../04-anti-patterns/rule-over-enforcement]] · [[../03-patterns/skills-in-practice-anthropic]]
