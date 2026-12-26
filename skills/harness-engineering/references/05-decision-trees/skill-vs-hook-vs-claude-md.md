---
name: skill-vs-hook-vs-claude-md
topic: 새 룰·동작을 Skill·Hook·CLAUDE.md 중 어디에 굳힐지 결정 (Claude Code 한정 빠른 트리)
category: 05-decision-trees
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: 내부 분석 + Claude Code Skills/Hooks/Memory 공식 docs + claude.dev 2026-12-16 블로그
tags: [decision-tree, skill, hook, claude-md, persistence]
status: revised-2026-12-27
revision_note: 2026-12-27 개정. "CLAUDE.md 200줄 초과 시 truncate"를 정정했다(200줄은 권장이고, 200줄·25KB에서 잘리는 것은 auto memory MEMORY.md). hook 이벤트 수를 29개에서 35개로 고쳤다. 1단계에 "되돌릴 수 있나" 분기와 권한·CI 칸을 넣고, 상세 판단은 enforcement-placement-and-promotion 으로 넘겼다. 2026-12-27 감사 반영: 출처의 hook 이벤트 수를 [[claude-code]] 링크로 바꿨다. 2026-12-27 감사 반영: 출처의 개인 홈 경로를 '내부 분석 보고서(2026-05-26, 비공개)' 같은 일반 표기로 바꿨다.
---

# 결정 트리 — Skill vs Hook vs CLAUDE.md

## 핵심 한 줄
**되돌릴 수 없으면 권한·hook·CI, 매번 지켜야 하는데 판정을 코드로 할 수 있으면 hook, 모든 세션의 짧은 규약이면 CLAUDE.md, 특정 상황의 절차면 Skill.** 더 좁은 도구로 충분하면 그쪽이 정답이다. 조건과 승격·강등 절차는 [[enforcement-placement-and-promotion]], 런타임 공통 질문은 [[harness-decision-framework]]가 정본이다.

## 결정 트리

```
0. 한 번 틀리면 되돌릴 수 있는가?
   └─ NO → 권한 deny rule · sandbox · PreToolUse hook · CI
            "A never or always in your CLAUDE.md is still up to the model" (2026-12-16 블로그)

1. 매번 지켜져야 하는데 모델이 건너뛸 수 있고, 발동 조건을 이벤트·도구·경로로 정의할 수 있는가?
   ├─ YES → Hook (Stop/PreToolUse/UserPromptSubmit/SessionStart 등)
   │        - Stop: 응답 마무리 직전 체크. 차단 또는 비차단 additionalContext
   │        - PreToolUse: 위험 명령 차단
   │        - UserPromptSubmit: 사용자 입력에 컨텍스트 주입
   │        - SessionStart: 세션 시작 시 1회 알림
   │        ⚠ 매번 발동 → 노이즈 위험. dry-run과 표본 검토 후 enforce
   └─ NO → 2번

2. 모든 작업·세션에 영향을 주는 짧은 기본 룰인가?
   ├─ YES → CLAUDE.md (글로벌 ~/.claude/CLAUDE.md 또는 프로젝트)
   │        - 항상 로드된다 → 짧고 압축적으로. 공식 권고는 파일당 200줄 미만
   │        - 특정 경로에서만 필요하면 path-scoped rules(.claude/rules, paths 필드)
   └─ NO → 3번

3. 특정 발화·상황에만 필요한 절차인가?
   ├─ YES → Skill (~/.claude/skills/<name>/SKILL.md)
   │        - description은 트리거 신호. 목록 예산(컨텍스트 1%)을 넘으면 덜 쓴 스킬부터 description이 빠진다
   │        - 본문은 references/로 분리 (progressive disclosure)
   └─ NO → 사용자에 관한 사실이면 메모리, 아니면 일회성
```

## 비교 표

| 항목 | Hook | CLAUDE.md | Skill |
|------|------|-----------|-------|
| 발동 | 자동 (이벤트) | 항상 (컨텍스트 로드) | 트리거 시 |
| 토큰 비용 | 낮음 (출력만) | 매 turn 입력 토큰 | 발동 시에만(목록 항목은 상주) |
| 강제력 | 강 (차단 가능) | 중 (모델 재량) | 약 (트리거 미스 시 미발동) |
| 디버깅 | 어려움 (이벤트 추적) | 쉬움 (파일 1개) | 중간 (description 튜닝) |
| 적합 | 안전·검증·결정론적 체크 | 페르소나·기본 규약 | 도메인 작업·워크플로 |

## 함정

- **모든 걸 hook으로 강제**: 노이즈 폭발. Stop hook이 매번 거짓 발동하면 사용자가 무시하기 시작한다. → [[hook-noise]]
- **진행을 멈추는 검증 hook**: "첫 에러에서 멈추고 검토" 같은 정지 조건은 자율 작업을 막을 수 있다(Fable 5.2 가이드). 완료 선언 게이트와 구분한다.
- **CLAUDE.md 비대화**: 200줄은 잘림 기준이 아니라 공식 권고다. 길수록 준수율이 떨어지고 매 턴 토큰을 먹는다. 4 MiB를 넘는 파일은 건너뛴다. 큰 자료는 Skill이나 path-scoped rules로.
- **Skill description 부실**: 트리거 키워드가 부족하면 발동하지 않는다. 길게 늘리기보다 트리거 eval로 확인한다. → [[skill-description-tuning]]
- **메모리에 강제 룰 적기**: v2.1.348부터 MEMORY.md는 반드시 따를 지시로 제시되지 않는다. → [[memory-vs-claude-md-vs-skill]]

## 본 사용자 셋업 사례 (2026-05-26 기준 기록)

| 룰 | 어디에 | 왜 |
|----|--------|-----|
| work-history 작성 강제 | Stop hook | 잊어도 자동 발동 필요 |
| Korean 응답 | CLAUDE.md 글로벌 | 모든 세션 기본 |
| caveman 압축 | Skill | 특정 발화에만 |
| handoff 인계 | Skill + CLAUDE.md 1줄 룰 | 트리거 기반이지만 첫 행동 강제 필요 |
| 사용자 git 정책 | feedback 메모리 + CLAUDE.md | 정보(메모리) + 룰(CLAUDE.md) 이중화 |

## 관련 자료
- [[enforcement-placement-and-promotion]] — 배치 사다리, 승격·강등 절차(정본)
- [[harness-decision-framework]] — 런타임 공통 결정 질문
- [[steering-mechanisms-official]] — Anthropic 공식 조향 수단 정리
- [[memory-vs-claude-md-vs-skill]] — 메모리와의 경계
- [[research-methodology]] — 최신 docs 확인 절차

## 출처
- **공식 (확인일 2026-12-27, 연구 R1b·R2 경유 원문 대조)**:
  - https://code.claude.com/docs/en/skills — 목록 예산 1%, "Claude stops following a skill" 처방
  - https://code.claude.com/docs/en/hooks — lifecycle 표(부분 확인, 현행 이벤트 수는 [[claude-code]])
  - https://code.claude.com/docs/en/memory — CLAUDE.md 200줄 미만 권고, 4 MiB 초과 건너뜀, MEMORY.md 200줄·25KB 로드
  - https://claude.dev/blog/rethinking-claude-code-best-practices/ — 2026-12-16
- 내부 분석 보고서(2026-05-26, 비공개)
