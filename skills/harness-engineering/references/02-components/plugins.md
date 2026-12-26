---
name: plugins
topic: Plugins — 스킬·에이전트·hook·MCP·LSP·mod를 묶은 배포 단위, 상시 비용·공급망·측정
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/plugins/overview · https://code.claude.com/docs/en/plugins/security · https://code.claude.com/docs/en/plugins/marketplace-reference · https://code.claude.com/docs/en/plugin-evals (원문 .md 직접 수신, 2026-12-27)
tags: [plugins, marketplace, bundle, supply-chain, sha256, plugin-eval, mods]
status: revised-2026-12-27
revision_note: 구성 요소에 mod(JS hooks module), monitors, bin/을 추가하고, 활성 플러그인의 상시 컨텍스트 비용, 마켓플레이스 3계층, archive 소스 sha256 고정, 샌드박스 밖 실행 사실, claude plugin eval을 반영했다. 2026-05 시점 마켓플레이스 카테고리 스냅샷과 확인 못 한 보안 수치는 뺐다. 2026-12-27 감사 반영: listing 예산 수치를 claude-code 링크로 바꿨다(A2#5).
---

# Plugins: 플러그인 컴포넌트

## 핵심 한 줄
플러그인은 여러 구성 요소를 한 단위로 설치·갱신하는 배포 수단이다. 설치하면 사용하지 않는 세션에서도 description이 컨텍스트를 차지하고, hook·MCP·mod가 샌드박스 밖에서 사용자 권한으로 돈다. 그래서 "통째 도입"은 측정과 검토를 거친다.

## 1. 무엇을 담나
[Official Doc · plugins/overview, plugins/security · 2026-12-27]

| 구성 요소 | 하는 일 |
|---|---|
| Skills, commands | 지시. `/플러그인명:스킬명`으로 호출 |
| Agents | 서브에이전트 정의 |
| Hooks | `hooks/hooks.json`. 셸 명령으로 실행 |
| Hooks module(mod) | JavaScript 함수로 쓴 hook. 창을 그리거나 명령을 더할 수 있다 |
| MCP, LSP 서버 | 플러그인 활성 시 프로세스로 뜬다 |
| Monitors | 세션 시작 등에 Claude Code가 띄우는 백그라운드 셸 명령 |
| `bin/` | Bash 도구의 `PATH`에 추가된다 |

스킬, 서브에이전트, hook, MCP는 플러그인 없이도 각자 동작한다. 공식 문서는 여러 개를 한 단위로 묶어 배포·버전 관리할 때 플러그인을 쓰라고 한다. 스킬 폴더에 `.claude-plugin/plugin.json`을 두면 `<name>@skills-dir` 플러그인으로도 로드된다([[skills]]).

## 2. 활성 플러그인의 상시 비용
- Claude가 스스로 호출할 수 있는 스킬·에이전트·명령의 이름과 description은 매 턴 컨텍스트에 있다. 쓰지 않는 세션에서도 사용량과 창을 차지한다. 스킬 listing 예산을 다른 스킬과 나눠 쓴다(현행 값은 [[claude-code]]).
- MCP 서버는 세션마다 함께 뜨고, hook은 해당 이벤트마다 발동한다.
- 확인 수단: 공식 마켓플레이스 플러그인은 설치 전 Context cost 추정치를 보여 준다. 설치 뒤에는 `/plugin`의 Installed 탭 "Not used recently" 묶음과 `/skill-doctor`로 안 쓰는 것을 찾는다. 지우지 않고 끄려면 `claude plugin disable`.

## 3. 신뢰와 공급망
- **마켓플레이스 3계층**: official(`claude-plugins-official` 등), community(`claude-community` 등 Anthropic 이름), third-party(그 외 전부. 동료나 조직이 만든 것도 여기). 공식 문서는 계층과 무관하게 설치한 플러그인이 사용자 권한으로 코드를 돌릴 수 있다고 적는다.
- **샌드박스 밖 실행**: 권한 규칙과 샌드박스는 Claude의 도구 호출만 덮는다. 플러그인의 hook, monitor, MCP·LSP 서버, mod가 띄운 프로세스는 샌드박스 밖에서 사용자 전체 권한으로 돈다. 플러그인 MCP 도구 호출과 `bin/` 실행 파일 호출은 도구 호출이라 권한 규칙이 적용된다.
- **자동 갱신**: 마켓플레이스 자동 갱신이 켜져 있으면 검토한 파일이 디스크에서 바뀔 수 있다.
- **고정**: GitHub 마켓플레이스는 `#ref`로 브랜치나 태그를 고정한다. `archive` 소스는 `sha256`(64자리 hex)을 주면 일치하지 않는 다운로드를 거부한다(archive 소스 도입 v2.1.224, [[2026-07-08-claude-code-updates]]).
- **조직 통제**: managed settings로 마켓플레이스 허용·차단, 강제 설치, `allowManagedHooksOnly`를 건다.

## 4. 측정: `claude plugin eval`
플러그인 단위로 효과를 잰다. 케이스마다 플러그인 있음과 없음으로 기본 3회씩 돌리고, 직접 정의하거나 자동 생성한 grader로 채점하며, 임계 미달이면 exit 1로 CI 게이트가 된다. 스킬 트리거율은 `tool_used: Skill` grader로, 서브에이전트 위임 신뢰도도 같은 방식으로 잰다 [R2:D3, V-R2 #12]. 실행 비용이 실제로 과금된다. `--disallow-tools`로 Agent 같은 내장 도구를 평가에서 뺄 수 있다(CHANGELOG). 측정 설계 일반은 [[harness-evaluation]].

## 5. 통째 도입 vs 골라 쓰기
- 스킬이 많은 플러그인을 통째로 켜면 listing 경합이 생기고, 덜 쓰는 스킬의 description부터 빠진다.
- 플러그인의 방법론이 기존 워크플로와 충돌할 수 있다.
- 가치 있는 구성 요소만 골라 자기 셋업에 흡수하거나, 필요 없는 스킬을 `skillOverrides`로 name-only나 off로 둔다. 과거 사용자 평가 사례: 외부 플러그인 14개 스킬 중 사용자 셋업에 가치 있다고 본 것은 3개였다(내부 평가, 2026-05).

## 6. 다른 런타임과의 호환
Codex는 플러그인 hook에 `CLAUDE_PLUGIN_ROOT`·`CLAUDE_PLUGIN_DATA`를 호환용으로 설정한다 [R3:C8]. Antigravity App은 Agent Plugins 1.1.0 이식형 hooks 형식을 지원한다. 같은 플러그인이 런타임마다 다른 이벤트·도구 이름으로 돌 수 있으므로 이식 전 [[capability-matrix]]를 확인한다.

## 언제 이 컴포넌트를 쓰지 않는가
- 스킬 하나, hook 하나를 내 머신에서만 쓸 때. 각 컴포넌트를 직접 두는 편이 단순하다.
- 출처를 검토할 수 없을 때. 샌드박스 밖에서 사용자 권한으로 돈다.
- 묶음 중 일부만 필요할 때. 나머지가 매 턴 컨텍스트를 차지한다. 골라 흡수한다.
- 효과를 잴 계획이 없을 때. 플러그인 없는 기준선과 비교하지 않으면 비용만 확인된다.

## 관련 자료
- [[skills]] · [[subagents]] · [[hooks]] · [[mcp]] · [[hook-handler-types]]
- [[harness-evaluation]] · [[trust-security]] · [[capability-matrix]] · [[2026-11-claude-code-updates]]

## 출처
- Plugins overview, https://code.claude.com/docs/en/plugins/overview (원문 .md, 2026-12-27 확인): 구성 요소, 상시 비용, 마켓플레이스 계층
- Plugin security and trust, https://code.claude.com/docs/en/plugins/security (2026-12-27 확인): 샌드박스 밖 실행, 자동 갱신
- Marketplace reference, https://code.claude.com/docs/en/plugins/marketplace-reference (2026-12-27 확인): archive 소스 `sha256`
- Discover plugins, https://code.claude.com/docs/en/discover-plugins (2026-12-27 확인): `#ref` 고정
- Test plugins with evals, https://code.claude.com/docs/en/plugin-evals [R2:D3, V-R2 #12]
- Codex Hooks [R3:C8]
