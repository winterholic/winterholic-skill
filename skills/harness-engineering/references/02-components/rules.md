---
name: rules
topic: Rules — .claude/rules/ 디렉터리, path-scoped 조건부 로드 컴포넌트
category: 02-components
added: 2026-07-07
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/memory §Organize rules with .claude/rules/ (원문 .md 직접 수신, 2026-12-27) · https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more
tags: [rules, path-scoped, claude-md, progressive-disclosure, context-saving]
status: revised-2026-12-27
revision_note: "project rules가 user rules보다 우선"이라는 서술을 현행 문서("어느 쪽도 덮어쓰지 않으며 상충하면 어느 것을 따를지 모른다")로 정정했다. on-demand rules 절단 한도, frontmatter는 paths만 읽는다는 사실, 외부 심링크 승인 조건, 스킬 paths 필드와의 경계를 추가했다. 2026-12-27 감사 반영: on-demand 절단 수치를 claude-code 링크로 바꿨다(A2#6).
---

# Rules: 조건부 로드되는 모듈화 CLAUDE.md

## 핵심 한 줄
`.claude/rules/`의 마크다운 파일이다. `paths`가 없으면 CLAUDE.md와 같은 우선순위로 상시 로드되고, 있으면 매칭 파일을 읽을 때만 로드된다. 컨텍스트 절약은 `paths`를 달 때만 생긴다.

## 메커니즘
[Official Doc · memory §Organize rules · 2026-12-27]
- **위치**: 프로젝트 `.claude/rules/*.md`(재귀 발견, 하위 폴더 허용)와 사용자 `~/.claude/rules/`(모든 프로젝트). 하위 디렉터리의 `.claude/rules/`는 그 디렉터리 CLAUDE.md처럼 on-demand로 로드된다.
- **unscoped**: `paths`가 없으면 시작 시 `.claude/CLAUDE.md`와 같은 우선순위로 로드된다.
- **path-scoped**: 매칭 파일을 Claude가 읽을 때 로드된다. 모든 도구 사용마다가 아니다.
- **frontmatter**: Claude Code가 읽는 필드는 `paths` 하나다. 다른 필드는 오류 없이 무시된다. YAML이 깨지면 frontmatter 전체를 무시하고 `paths`가 없는 규칙으로 로드한다. 이 경우 path-scoped로 의도한 규칙이 상시 로드된다. `claude --debug`로 확인한다.
- **glob**: `**/*.ts`, `src/**/*`, brace 확장 `src/**/*.{ts,tsx}`. 한 규칙의 `paths` 전체가 brace 확장 1,000개와 4MiB 예산을 공유한다.
- **사용자 vs 프로젝트**: 사용자 rules가 먼저 로드되어 프로젝트 rules가 컨텍스트 뒤쪽에 놓인다. 그러나 어느 쪽도 다른 쪽을 덮어쓰지 않는다. 상충하면 Claude가 어느 쪽을 따를지 모르므로 둘을 일관되게 유지한다. 2026-07 판의 "프로젝트 rules가 더 높은 우선순위"는 현행 문서와 다르다.
- **심링크**: 지원된다. 작업 디렉터리 밖을 가리키는 심링크는 외부 import처럼 승인 전엔 로드되지 않고, 승인 뒤에도 `paths` 없는 규칙만 로드된다. 승인 없이 공유하려면 `~/.claude/rules/`에 둔다. 네트워크 경로 심링크는 따라가지 않는다.
- **크기**: on-demand로 로드되는 rules(path-scoped, 하위 디렉터리 rules)는 파일당 한도를 넘으면 앞부분만 들어가고 나머지는 Read로 읽으라는 메모가 붙는다(v2.1.309부터). 시작 시 로드 파일은 한도를 넘으면 `/status` 경고만 뜬다. rules 파일마다 한도를 따로 세므로 큰 파일은 여러 rules로 나눈다. 창 크기·모델별 현행 한도는 [[claude-code]].
- **디버깅**: `/memory`로 로드된 rules 확인, `InstructionsLoaded` hook으로 로드 시점과 이유 기록, `claudeMdExcludes`로 특정 경로 제외.

## 언제 rules인가

| 비교 대상 | 판별 |
|---|---|
| CLAUDE.md | 코드베이스 일부에만 해당하는 항목이나 다단계 절차는 path-scoped rule이나 스킬로 옮긴다는 것이 공식 문구다. CLAUDE.md 200줄 권장선 압력이 생기면 분산 후보다 |
| 스킬 | rules는 매 세션 또는 매칭 파일을 열 때 로드된다. 항상 필요하지 않은 작업별 지시는 스킬이 맞다. 트리거 축이 다르다. rules는 **파일 경로**, 스킬은 **작업 의도** |
| 스킬 `paths` 필드 | 스킬도 같은 glob 형식의 `paths`로 활성 조건을 걸 수 있다. 짧은 관례는 rule, 절차나 보조 파일이 딸린 묶음이면 `paths` 스킬 [Official Doc · skills §Frontmatter reference] |
| hooks | rules와 CLAUDE.md는 둘 다 강제 설정이 아니라 컨텍스트다. 절대 차단은 PreToolUse hook이나 deny rule |

## 자문 관점
1. unscoped rule은 CLAUDE.md를 쪼갠 것일 뿐 컨텍스트 절약 효과가 없다. "rules로 옮겼으니 가벼워졌다"는 착각을 경계한다.
2. path-scoped의 적소는 특정 디렉터리나 파일 형식에서만 유효한 관례다. 마이그레이션 SQL 규칙, 특정 모듈 API 관례가 예다.
3. 트리거가 "파일을 읽을 때"라서, 읽지 않고 쓰기만 하는 흐름이나 대화만 오가는 턴에는 발동하지 않는다. 행동 규범 성격의 규칙에는 맞지 않는다.
4. 사용자 rules와 프로젝트 rules가 같은 주제를 다루면 상충 위험이 생긴다. 한 주제는 한 곳에만 둔다.

## 언제 이 컴포넌트를 쓰지 않는가
- 모든 작업에 적용되는 짧은 정책. unscoped rule과 CLAUDE.md는 비용이 같고, 한 파일에 두는 편이 상충을 찾기 쉽다.
- 대화나 계획 단계에서 필요한 규칙. 파일을 읽기 전에는 path-scoped rule이 로드되지 않는다.
- 반드시 지켜야 하는 금지. rules도 모델 재량이다([[enforcement-placement-and-promotion]]).
- 다른 런타임과 공유할 규칙. Antigravity는 `.agents/rules/`에 다른 frontmatter(`trigger`)를 요구하고, `paths:`만 있는 파일을 조용히 버린다([[antigravity-rules-and-hooks]], [[capability-matrix]]).

## 관련 자료
- [[claude-md]] · [[skills]] · [[hooks]] · [[progressive-disclosure]] · [[description-bloat]]
- [[steering-mechanisms-official]] · [[harness-decision-framework]] · [[antigravity-rules-and-hooks]]

## 출처
- How Claude remembers your project §Organize rules with .claude/rules/, §Claude ignores the end of my subdirectory CLAUDE.md, https://code.claude.com/docs/en/memory (원문 .md, 2026-12-27 확인)
- Skills §Frontmatter reference `paths`, https://code.claude.com/docs/en/skills (2026-12-27 확인)
- Steering Claude Code, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more (2026-07-07 확인)
