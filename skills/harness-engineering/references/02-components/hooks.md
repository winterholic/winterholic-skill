---
name: hooks
topic: Hooks — 모델 판단과 무관하게 이벤트 시점에 실행되는 제어 층, 이벤트 묶음·위치·병합·설계 원칙
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/hooks · https://code.claude.com/docs/en/hooks-guide (원문 .md 직접 수신, 2026-12-27) · Claude Code CHANGELOG
tags: [hooks, control-layer, events, stop-hook, enforcement, settings]
status: revised-2026-12-27
revision_note: 이벤트 목록을 "약 29개"에서 현행 35종으로 교체했다. "judge hook은 공식 분류가 아니라 제거"라는 과거 서술은 prompt·agent 핸들러가 공식이 되면서 뒤집혔으므로 정정하고 핸들러 세부는 hook-handler-types로 넘겼다. Stop hook 연속 차단 상한, hook 위치·병합 규칙, 런타임 간 이식 주의를 추가했다. 2026-12-27 감사 반영: 이벤트 수와 전체 목록을 claude-code 런타임 프로파일로 넘기고 묶음별 설계 축만 남겼다(A2#5).
verification_note: 이벤트 목록은 hooks 문서의 "Hook events" 절 제목을 2026-12-27 직접 세었다(현행 값은 claude-code 프로파일). payload 스키마 세부는 이벤트별로 읽지 않았다.
---

# Hooks: 제어 층 컴포넌트

## 핵심 한 줄
hook은 모델이 따를지 말지 고르는 지시가 아니라, 이벤트가 일어나면 하네스가 실행하는 코드다. "한 번 틀리면 되돌릴 수 없는가"에 예라고 답하는 규칙의 자리다. 현행 이벤트 수와 전체 목록은 [[claude-code]]에 둔다.

## 1. 왜 hook인가
Anthropic Claude Code 팀 블로그(2026-12-16)는 "CLAUDE.md의 never나 always도 결국 모델 재량이다(is still up to the model)"라고 쓰고, 정말 깨지면 안 되는 것은 deny rule, hook, CI 검사로 옮기라고 권한다. 판정 질문은 "Claude가 이걸 한 번 틀리면 되돌릴 수 있나"다 [R2:B6, V-R2 #8 정정 반영]. 스킬 문서도 "매번 지켜야 할 규칙을 Claude가 건너뛰면 hook으로 옮기라"고 한다. 프롬프트 규칙과 hook 중 어디에 둘지, 언제 승격할지는 [[enforcement-placement-and-promotion]]이 정본이다.

## 2. 이벤트 묶음 (설계 축)
현행 이벤트 수, 전체 목록, 추가 버전은 [[claude-code]] §hooks가 정본이다. 여기서는 어디에 무엇을 걸지 고르는 묶음만 둔다 [Official Doc · hooks §Hook events · R2:D11].

| 묶음 | 대표 이벤트 | 거는 것 |
|---|---|---|
| 세션 | `SessionStart`, `SessionEnd`, `InstructionsLoaded` | 환경 주입, 정리, 로드 확인 |
| 사용자 입력 | `UserPromptSubmit` | 요청 단위 컨텍스트 추가·차단 |
| 도구 | `PreToolUse`, `PostToolUse`, `PermissionRequest` | 되돌릴 수 없는 호출 차단, 결과 검사 |
| 턴 종료 | `Stop`, `SubagentStop` | 완료 조건 검사(종료 조건 필수, §5) |
| 컨텍스트 | `PreCompact`, `PostCompact` | compaction 전후 상태 보존 |

v2.1.345부터 도구·권한·Stop hook 입력에 `model`과 `context_window_size`가 들어가 모델별 분기가 가능하다. 2026-05 시점 목록은 [[hook-events-claude-code-docs-2026-05-26]]에 역사 자료로 남아 있다.

## 3. 핸들러는 다섯 종류
`command`, `http`, `mcp_tool`, `prompt`, `agent`다. 이전 판은 "LLM으로 판단하는 hook은 공식 분류가 아니다"라고 썼지만 지금은 `prompt`(단발 모델 평가)와 `agent`(도구를 쓰는 서브에이전트 검증, 실험 기능)가 공식이다. 다만 이 둘은 결정론이 아니다. 종류별 비용·신뢰성·필터(`if`)·허용목록은 [[hook-handler-types]]가 정본이다.

## 4. 위치와 병합
| 위치 | 범위 |
|---|---|
| `~/.claude/settings.json` | 내 모든 프로젝트 |
| `.claude/settings.json` | 저장소 공유 |
| `.claude/settings.local.json` | 이 프로젝트, 나만 |
| managed policy | 조직 전체 |
| 플러그인 `hooks/hooks.json` | 플러그인 활성 시 |
| 스킬·서브에이전트 frontmatter | 그 스킬이나 서브에이전트가 활성일 때 |

- 설정 수준 간 hook은 대체가 아니라 병합된다. 같은 핸들러를 여러 settings 파일에 정의하면 한 번만 돈다.
- settings, managed, 플러그인 hook은 서브에이전트 안의 도구 호출에도 발동한다.
- 관리자는 `allowManagedHooksOnly`로 사용자·프로젝트·플러그인 hook을 막을 수 있다.
- 클라우드 세션은 로컬 `~/.claude/settings.json`을 읽지 않는다.

## 5. 설계 원칙
- **결정론이 필요한 자리에만 결정론 핸들러.** 차단이 목적이면 `command`가 기본이다. `prompt`·`agent`는 판단이 필요하고 오판을 감수할 수 있을 때만.
- **빠르게.** `PreToolUse`가 느리면 모든 도구 호출이 느려진다.
- **조용한 성공, 시끄러운 실패.** 같은 리마인더를 반복하면 무시되기 시작한다. 노이즈 판단은 [[hook-noise]].
- **Stop hook에는 종료 조건.** Claude Code는 Stop hook이 도구 호출 없이 연속 8번 턴을 이어 가게 하면 다음 차단을 무시하고 턴을 끝낸다(`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`로 조정). 카운트는 Claude가 도구를 부를 때마다 초기화된다 [Official Doc · hooks §Stop · 2026-12-27]. 상한에 기대지 말고 hook 자체에 수렴 조건을 둔다. `/goal`은 세션 범위 prompt 기반 Stop hook의 래퍼다 [R2:D10].
- **hook도 우회되지 않는 것은 아니다.** PreToolUse가 `allow`를 돌려도 deny·ask 권한 규칙은 그대로 평가된다. 반대로 hook 하나에 보안 경계를 전부 맡기지 않는다. Bash 규칙은 같은 프로그램의 다른 호출 형태를 막지 못한다고 공식 문서가 적는다. 보안 경계는 샌드박스와 권한 규칙과 함께 설계한다([[trust-security]]).
- **런타임 간 이식 주의.** Codex는 Claude Code와 유사한 이벤트 14종을 지원하고 플러그인 hook 호환 환경변수를 준다. Grok Build는 Claude Code hook 설정을 기본으로 읽는다. 같은 hook이 다른 런타임에서 다른 도구 이름과 페이로드로 실행되거나 두 번 실행될 수 있다 [R3:C7, C8, X11, V-R3 #11, #14]. 비교는 [[capability-matrix]].

## 언제 이 컴포넌트를 쓰지 않는가
- 판단이 필요한 품질 지침. "좋은 이름을 써라" 같은 것은 hook으로 검사할 수 없다. 스킬이나 CLAUDE.md가 맞다.
- 모델이 이미 거의 틀리지 않는 행동. hook은 매 이벤트마다 비용과 지연을 더한다. 실패가 관측되지 않았다면 먼저 측정한다.
- 결과가 되돌릴 수 있고 드문 실수. 프롬프트 수준의 안내로 충분하다.
- 차단 이유를 사용자가 이해할 수 없을 때. 설명 없는 차단은 우회 시도와 반복 실패를 부른다. 차단 메시지에 고치는 방법을 넣는다.
- 보안의 유일한 경계로. deny rule과 샌드박스가 먼저다.

## 관련 자료
- [[hook-handler-types]] · [[enforcement-placement-and-promotion]] · [[hook-noise]]
- [[claude-md]] · [[skills]] · [[iron-laws-pattern]] · [[loop-engineering]]
- [[capability-matrix]] · [[claude-code]] · [[antigravity-rules-and-hooks]]
- [[hook-events-claude-code-docs-2026-05-26]]: 2026-05 시점 목록(역사)

## 출처
- Hooks reference, https://code.claude.com/docs/en/hooks (원문 .md, 2026-12-27 확인): 이벤트 목록, 핸들러 5종, 위치, 병합, Stop 연속 8회 상한
- Hooks guide, https://code.claude.com/docs/en/hooks-guide §Stop hook hits the block cap (2026-12-27 확인)
- Permissions, https://code.claude.com/docs/en/permissions: PreToolUse 결정이 deny·ask 규칙을 우회하지 않음 (2026-12-27 확인)
- Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16) [R2:B6, V-R2 #8]
- Codex Hooks [R3:C7, C8] · Grok Build third-party hooks [R3:X11, V-R3 #14 부분 정정]
- 연구 기록: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/
