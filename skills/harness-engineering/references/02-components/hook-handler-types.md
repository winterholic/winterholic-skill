---
name: hook-handler-types
topic: hook 핸들러 5종(command·http·mcp_tool·prompt·agent)과 `if` 필터·허용목록·MCP hook의 가용 시점
category: 02-components
added: 2026-11-18
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/hooks (2026-11-18 수집본 발췌 → 2026-12-27 원문 .md 308,575자 직접 수신해 재대조)
tags: [hooks, handler-types, if-filter, mcp_tool, http-hook, prompt-hook, agent-hook, allowlist]
status: revised-2026-12-27
revision_note: 2026-11-18 수집본(표 소실) 기반 서술을 원문과 대조했다. 5종 정의, 12개 동시 실행, `if` 단일 규칙·best-effort, `Edit(**/src/**)`, mcp_tool의 SessionStart·Setup 건너뜀, MCP_TIMEOUT 대기, user_config exec 형 한정이 모두 원문과 일치해 partial을 해제했다. 스킬 hook 등록 상한과 "쓰지 않는 조건" 절을 추가하고 링크를 slug 형식으로 고쳤다. 2026-12-27 감사 반영: 이벤트 수 서술을 claude-code 링크로 바꿨다(A2#5).
verification_note: 핸들러별 필드 표(command·http·mcp_tool·prompt/agent hook fields 절)의 필드 이름과 기본값은 이번에도 행 단위로 옮기지 않았다. 필드 단위 설계가 필요하면 원문 절을 직접 연다.
---

# hook 핸들러 5종과 필터

## 핵심 한 줄
hook 은 shell 명령만이 아니다. 같은 이벤트에서 **command · http · mcp_tool · prompt · agent** 다섯 종류 핸들러가 돌 수 있고, `if` 필드로 도구 호출 단위까지 좁힐 수 있다. 어떤 종류를 고르느냐가 비용(프로세스 생성·모델 호출)과 신뢰성(결정론 vs LLM 판단)을 가른다.

## 본문

### 1. 다섯 종류 (원문 서술)
| type | 하는 일 | 결과 전달 | 비고 |
|---|---|---|---|
| `command` | shell 명령 실행 | stdin JSON → 종료코드·stdout | 가장 흔함. `args` 가 있으면 exec 형(shell 없음), 없으면 shell 형 |
| `http` | 이벤트 JSON 을 URL 로 POST | 응답 본문(command 와 같은 JSON 형식) | 오류 처리가 command 와 다르다 |
| `mcp_tool` | 설정된 MCP 서버의 도구 호출 | 도구의 텍스트 출력을 command stdout 처럼 읽음 | `isError: true` 면 비차단 오류 |
| `prompt` | 모델에 단발 평가를 맡김 | 모델이 JSON 으로 결정 반환 | LLM 판단 — 결정론 아님 |
| `agent` | 서브에이전트가 Read·Grep·Glob 으로 조건 확인 | 결정 반환 | **원문이 experimental·변경 가능이라 명시** |

- 한 이벤트에 매치된 hook 은 **병렬 실행**. prompt·agent hook 이 12개를 넘으면 12개씩만 동시에 돈다(대기 중 hook 의 timeout 은 시작 시점부터 센다).
- 같은 핸들러를 여러 settings 파일에 정의하면 한 번만 돈다. 플러그인·스킬이 가져온 같은 핸들러는 별개로 취급한다.

### 2. `if` 필드 — 도구 호출 단위 필터
- 권한 규칙 문법으로 도구 이름과 인자를 함께 맞춘다. `"Bash(git *)"`, `"Edit(*.ts)"`.
- **규칙은 정확히 하나**다. `&&`·`||`·목록 문법이 없으므로 조건이 여럿이면 핸들러를 따로 정의한다.
- 효과는 프로세스 생성 회피다. `if` 가 안 맞으면 스크립트 자체가 뜨지 않는다. (원문 예: `Bash(rm *)` 에 `npm test` 는 불일치 → 스크립트 미실행)
- 원문이 **best-effort 라고 명시**한다. 강제 허용·거부는 hook 이 아니라 권한 시스템으로 해야 한다.
- 디렉터리 패턴: `"Edit(src/**)"` 는 작업 디렉터리 바로 아래 `src` 만. 깊이 무관하게 맞추려면 `"Edit(**/src/**)"`.
- `matcher` 와 다르다. matcher 는 이벤트 입력의 한 필드(도구 이벤트면 `tool_name`)를 정규식으로 맞추고, `if` 는 핸들러 단위로 한 번 더 거른다. matcher 를 지원하지 않는 이벤트에 쓰면 **조용히 무시**된다.
- Monitor 도구: Bash 와 별개 도구다. Bash matcher 의 hook 은 Monitor 호출을 보지 못하고, 허용·입력 재작성(allow·updatedInput)은 Monitor 를 포함한 matcher 일 때만 먹는다.

### 3. `mcp_tool` hook 의 함정
- `SessionStart`(시작 시)와 `Setup` 은 **세션의 MCP 서버가 뜨기 전에** 발화한다. 이때의 mcp_tool hook 은 도구를 부르지 않고 건너뛰며 debug 로그에만 남는다. 시작 시 필요한 일은 command hook 으로 한다. (`/clear`·compaction 뒤의 SessionStart 에서는 돈다.)
- PreToolUse·Stop 같은 차단 가능 이벤트는 연결 중인 서버를 `MCP_TIMEOUT` 안에서 기다린다. 관측 이벤트(Notification·SessionEnd)는 기다리지 않는다.
- hook 은 **OAuth 흐름을 시작하지 않는다.** 서버를 `/mcp` 에서 먼저 인증해 둬야 한다.
- 결과를 읽지 못하면 PreToolUse 에서는 **도구 호출을 거부**하고 다른 이벤트에서는 비차단 오류다.

### 4. 보안·거버넌스 설정 (원문 언급분)
- `allowedHttpHookUrls`: 정의되면 URL 이 병합 허용목록에 맞는 HTTP hook 만 실행(모든 출처, 관리 정책 포함). `httpHookAllowedEnvVars`: 헤더에 보간 가능한 환경변수 제한.
- 관리 설정의 hook 은 사용자·프로젝트·로컬 hook 과 **합쳐지며 대체되지 않는다.** `disableAllHooks` 로도 관리 hook 은 못 끈다. `allowManagedHooksOnly` 가 있다.
- 스킬 hook 은 출처(저장소, 개인 폴더, 플러그인) 하나당 세션에서 최대 1,024개, matcher 16,384자까지 등록된다(CHANGELOG 2.1.304).
- 플러그인 hook 은 `${CLAUDE_PLUGIN_ROOT}` 로 경로를 참조한다. `${user_config.*}` 치환은 exec 형에서만 되고, shell 형에서 쓰면 **오류로 실패**한다(대신 `$CLAUDE_PLUGIN_OPTION_<KEY>` 환경변수).

### 5. 하네스 결정에의 매핑
- **결정론이 필요한 게이트**(완료 확인·git 가드)는 command. 모델 호출 없이 싸고 재현된다.
- **의미 판단이 필요하지만 도구 접근은 불필요**하면 prompt. 단 LLM 판단이라 [[fake-multi-agent-verification]] 의 "라벨은 증거가 아니다"가 그대로 적용된다.
- **파일을 읽어 확인해야 하는 검증**은 agent hook 이 후보지만 experimental. 안정성이 필요하면 command hook 안에서 grep 으로 대체하는 쪽이 안전하다(확인 필요).
- 매 발동 비용이 걱정되면 hook 을 줄이기 전에 `if` 로 먼저 좁힌다([[hook-noise]]).
- 이 사용자의 Stop·PreToolUse hook 은 command 형이다. `if` 로 좁힐 수 있는 것(예: git 명령에만 도는 가드)이 있는지는 설정을 열어 확인해야 한다(미확인).

## 언제 이 컴포넌트를 쓰지 않는가
- `prompt`·`agent` 핸들러를 차단 게이트의 유일한 근거로 쓰지 않는다. 모델 판단이라 오판과 비용이 따른다. 되돌릴 수 없는 행동은 deny rule과 `command` 핸들러가 먼저다.
- `if` 필터로 허용·거부를 강제하지 않는다. 원문이 best-effort라고 적는다. 강제는 권한 시스템으로 한다.
- 세션 시작 시점의 일을 `mcp_tool`로 하지 않는다. MCP 서버가 아직 없어서 건너뛴다.
- 외부로 데이터를 보내는 `http` 핸들러는 허용목록(`allowedHttpHookUrls`) 없이 두지 않는다.

## 관련 자료
- [[hooks]]: 이벤트 묶음과 위치·병합(이 문서는 핸들러 축). 현행 이벤트 수는 [[claude-code]]
- [[hook-noise]]: 매 턴 발동의 비용
- [[enforcement-placement-and-promotion]]: 프롬프트 규칙과 hook 사이의 배치·승격 판단
- [[ttakkari-kb-harness-collection-2026-11-18]]: 2026-11 수집본 위치와 한계

## 출처
- Hooks reference, https://code.claude.com/docs/en/hooks (원문 .md, 2026-12-27 직접 확인). 최초 작성은 2026-11-10 수집본(확인일 2026-11-18) 기반
- Claude Code CHANGELOG 2.1.304: 스킬 hook 등록 상한 (2026-12-27 확인)
