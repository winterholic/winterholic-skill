---
name: steering-mechanisms-official
topic: Anthropic 공식 조향 수단 8종 선택 가이드 — "Steering Claude Code" (2026-06-18)
category: 05-decision-trees
added: 2026-07-07
source: https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more (2026-06-18, WebFetch 직접 확인 2026-07-07)
last_verified: 2026-12-27
volatility: runtime
tags: [steering, claude-md, rules, skills, hooks, subagents, output-styles, decision-tree]
status: revised-2026-12-27
revision_note: 2026-12-27 개정. 06-18 글 이후 공식 변화(2026-12-16 Rethinking 블로그, skills 문서의 "Claude stops following a skill" 처방, 스킬 목록 예산과 skillOverrides, /doctor prompt-audit, MEMORY.md 지위 변경, mods, hook 35개)를 "2026-12 갱신" 절로 추가했다. "200줄 상한"을 공식 권고로 표현을 고쳤다. 2026-12-27 감사 반영: 스킬 listing·hook 이벤트 수치를 [[claude-code]] 링크로 바꿨다.
verification_note: 06-18 본문은 WebFetch 직접 확인(2026-07-07). 2026-12 갱신 절은 연구 R1b·R2의 공식 문서·CHANGELOG 원문 대조(V-R2)에 근거한다. mods는 개요 문서만 확인했다.
---

# 조향 수단 8종 — Anthropic 공식 선택 가이드

## 핵심 한 줄
Anthropic이 2026-06-18에 CLAUDE.md·rules·skills·subagents·hooks·output styles·append system prompt·managed settings **8종의 when/when-not을 공식화**. 기존 라이브러리의 결정 트리들([[skill-vs-hook-vs-claude-md]] 등)을 공식이 사후 확증한 모양새 + 신규 정보는 **rules(path-scoped)**와 **CLAUDE.md 200줄 미만 권고** 같은 정량 기준. 2026-12에는 공식 방향이 "프롬프트에서 셋업으로"(deny rule·sandbox·별도 리뷰)로 더 이동했다(아래 갱신 절).

## 8종 요약 (공식 verbatim 포함)

| 수단 | 쓸 때 | 쓰지 말 때 |
|------|-------|-----------|
| **CLAUDE.md** | 빌드 명령·디렉토리 구조·컨벤션·팀 규범. "Keep CLAUDE.md under 200 lines, give it an owner, and review changes to it like code." | 절차적 워크플로(→skill), 절대 금지 제약(→hook/permission) |
| **Rules** | 파일 타입·경로 특정 제약. "Path-scoped rules allow you to load rule instructions only when relevant by adding a paths field." unscoped rule은 CLAUDE.md와 기계적으로 동일(항상 로드) | 여러 위치에 걸치는 관심사를 unscoped로 |
| **Skills** | "Instructions that are procedural... belong in a skill." 배포 체크리스트·릴리스·리뷰 플레이북 | 30줄짜리 절차를 CLAUDE.md에 |
| **Subagents** | "when a side task would clutter your main conversation with intermediate results you won't reference again" — 깊은 탐색·로그 분석·의존성 감사 | 매 단계를 보고 조종해야 하는 절차 |
| **Hooks** | "Use hooks for anything that should happen deterministically." lint 자동 실행·완료 알림·명령 차단 | (반대로) 절대 제약을 instruction으로 쓰는 것 — 지시는 결정론 보장 못함 |
| **Output Styles** | 역할 자체의 전환 (코드 어시스턴트→일반) | 가볍게 커스텀 — 기본 보안·검증 지시를 대체해버림 |
| **Append System Prompt** | 코딩 표준·출력 포맷·도메인 지식의 추가형 지시 | 다량 지시 — "adherence diminishes with volume, particularly when instructions contradict" |
| **Managed Settings** | 조직 강제 가드레일 (로컬 오버라이드 불가) | — |

## 기존 라이브러리와의 정합 판정

- [[skill-vs-hook-vs-claude-md]] — **공식이 동일 결론 확증**: 절차→skill, 결정론 강제→hook, 상시 컨벤션→CLAUDE.md. 기존 트리 유지, 본 자료를 상위 출처로.
- [[../04-anti-patterns/description-bloat]] — "under 200 lines" 정량 기준이 공식으로 생김. 사용자 CLAUDE.md 점검 시 이 숫자를 1차 기준으로. 잘림 기준이 아니라 권고다(잘림은 MEMORY.md 200줄·25KB).
- **rules는 기존 라이브러리에 없던 컴포넌트** — path-scoped 조건 로드는 progressive disclosure([[../03-patterns/progressive-disclosure]])의 rule 버전. "CLAUDE.md에 두기엔 특정 경로에서만 필요한 룰"의 새 수납처. 02-components/rules 신설은 사용 사례 생기면.
- append system prompt의 "volume이 늘면 준수율 하락 + 상충 지시에 특히 취약"은 [[../07-llm-theory/context-rot-length-vs-performance]]의 공식 버전 표현.

## 2026-12 갱신 (2026-12-27 확인)

| 변화 | 내용 | 결정에 주는 영향 |
|---|---|---|
| 산문 규칙의 지위 | "A never or always in your CLAUDE.md is still up to the model." 깨지면 안 되는 것은 deny rule, hook, CI check로. 판정 질문 "if Claude gets this wrong once, can you take it back?" [공식 블로그 · 2026-12-16, R2:B6, V-R2 정정] | 조향 트리 첫 분기를 가역성으로 둔다 |
| 셋업으로 이동 | steering은 모델에, approving은 auto mode에, 되돌릴 수 없는 것은 deny rule·sandbox에, checking은 별도 세션 PR 리뷰에. "worth doing this again whenever you move to a new model" [R2:F3] | 모델 교체 때 재감사 → [[harness-lightening-and-removal]] |
| 스킬이 안 지켜질 때 | 매번 지켜야 할 규칙은 hook으로, 판단형 지침은 과제 전체에 걸리게 다시 쓰고, compaction 뒤에는 재호출 [공식 문서 · R1b:C05, R2:D4] | Skill과 hook 경계의 공식 질적 기준 → [[enforcement-placement-and-promotion]] |
| 스킬 목록 예산 | 컨텍스트 비율 예산과 항목당 description+when_to_use 상한(현행 값은 [[claude-code]]). 넘치면 덜 쓴 스킬부터 description 탈락. `skillOverrides`로 name-only 지정 [공식 문서 · R2:D1] | 드문 스킬은 description 길이로 보장되지 않는다 |
| 지시 파일 감사 | `/doctor prompt-audit`(v2.1.283+)가 이전 모델용 지시, 없는 파일·명령 참조, 파일 간 모순을 보고. 요청 전에는 수정 안 함 [R2:D2] | 경량화 1단계 도구 |
| 메모리 지위 | v2.1.348부터 MEMORY.md를 반드시 따를 지시로 제시하지 않음. 엄격한 규칙은 CLAUDE.md에 [R2:D12] | 메모리는 강제 수단이 아니다 |
| hook 이벤트 | 공식 lifecycle 표(현행 수는 [[claude-code]]). `PreModelSwitch`·`PostModelSwitch`·`PreSkillShellCommand`·`Interrupt` 등 추가 [R1b:C01, R2:D11] | 모델 전환·스킬 셸 명령에 걸 수 있는 지점이 생김 |
| mods | 플러그인 안의 JS/TS 이벤트 핸들러가 Claude Code 내부에서 도구 호출을 잡거나 UI를 그림. 설정 파일 hook은 "settings hook"으로 구분 [R2:D20, 개요만 확인] | hook과 다른 확장 층. 이식성 없음 |
| 서브에이전트 CLAUDE.md | non-fork 서브에이전트는 CLAUDE.md 전 계층을 받는다. `omitClaudeMd: true`로 끌 수 있음(도입 버전 미확인) [R2:D7] | 서브에이전트마다 지시 비용이 곱해지는 것을 줄일 수단 |

## 관련 자료
- [[skill-vs-hook-vs-claude-md]] · [[memory-vs-claude-md-vs-skill]] · [[../99-sources/steering-claude-code-anthropic-2026-07-07]]
- [[harness-decision-framework]] — 런타임 공통 결정 질문
- [[enforcement-placement-and-promotion]] — 배치 사다리와 승격·강등
- [[claude-code]] — Claude Code 런타임 기능의 현재 정본

## 출처
- https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more (2026-06-18, WebFetch 2026-07-07)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, 원문 대조 V-R2)
- https://code.claude.com/docs/en/skills, https://code.claude.com/docs/en/memory, https://code.claude.com/docs/en/hooks, https://code.claude.com/docs/en/sub-agents, https://code.claude.com/docs/en/plugins/mods/overview (2026-12-27, 연구 R1b·R2)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (v2.1.283, v2.1.348)
