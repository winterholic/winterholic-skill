---
name: mcp
topic: MCP — 외부 시스템을 표준 방식으로 연결하는 프로토콜, 2026-07-28 stateless 개정 이후의 설계 전제
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://modelcontextprotocol.io/ · https://modelcontextprotocol.io/specification/2026-07-28/changelog (mcp-spec-2026-07-28 경유) · https://code.claude.com/docs/en/mcp (원문 .md 직접 수신, 2026-12-27)
tags: [mcp, tools, stateless, transports, tool-search, mcp-skills, security]
status: revised-2026-12-27
revision_note: 2026-07-28 사양 개정(프로토콜 세션 제거, initialize 핸드셰이크 제거, SSE 재개 제거, Roots·Sampling·Logging deprecate)을 본문 전제로 반영하고 개정 전 Transports 서술을 걷어 냈다. Claude Code v2 클라이언트 런타임(v2.1.323), 설치 범위·우선순위, tool search 기본값, MCP 서버 제공 스킬, 확인 못 한 외부 수치 정리를 추가했다.
verification_note: 사양 개정 세부는 mcp-spec-2026-07-28 문서(changelog 원문 확인, SEP 개별 문서 미열람)를 따른다. Claude Code 동작은 mcp 문서 원문으로 2026-12-27 확인했다.
---

# MCP: Model Context Protocol

## 핵심 한 줄
MCP는 외부 도구·데이터를 연결하는 오픈 프로토콜이다. 2026-07-28 개정으로 코어가 stateless가 됐으므로, "연결을 유지하며 상태를 가진 서버"를 전제로 설계하지 않는다. 호출 사이 상태는 서버가 발급한 handle을 일반 도구 인자로 넘긴다.

## 1. 정의
> "MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems." (modelcontextprotocol.io)

공식 소개는 "AI 애플리케이션용 USB-C"에 비유한다. Claude, ChatGPT, VS Code, Cursor 계열 등 여러 클라이언트가 지원한다.

## 2. 2026-07-28 개정이 바꾼 설계 전제
직전 리비전(2025-11-25)과 비하위호환이다. 상세와 SEP 번호는 [[mcp-spec-2026-07-28]]에 있다.

| 이전 전제 | 현행 |
|---|---|
| 프로토콜 수준 세션, `Mcp-Session-Id` | 제거. list 엔드포인트가 연결마다 달라지지 않는다 |
| `initialize` 핸드셰이크 | 제거(stateless). `server/discover` 신설 |
| SSE 재개(`Last-Event-ID`) | 제거. Streamable HTTP POST에 `Mcp-Method`·`Mcp-Name` 헤더 필수 |
| sampling으로 서버가 모델 호출 | deprecated. LLM 제공자 API를 직접 쓴다 |
| roots로 작업 디렉터리 전달 | deprecated |
| logging | deprecated. stderr나 OpenTelemetry |
| 실험적 tasks | 코어 밖 공식 확장 `io.modelcontextprotocol/tasks` |

서버를 새로 만든다면 상태를 도구 인자로 드러내고, 장기 작업은 tasks 확장의 폴링 모델을 쓴다. 기존 서버는 아래 클라이언트 호환 동작 덕에 당장 깨지지는 않지만 deprecated 기능에 기대는 설계는 옮긴다.

## 3. Claude Code에서의 현행 동작
[Official Doc · mcp · 2026-12-27]
- **클라이언트 런타임**: v2.1.323부터 MCP TypeScript SDK 2.x 기반 v2 런타임만 쓰며 2026-07-28 리비전을 지원한다. 서버가 지원하면 새 리비전으로, 아니면 이전 핸드셰이크로 연결한다. `MCP_SDK_GENERATION=v1`은 호환 모드다.
- **전송**: HTTP(Streamable HTTP, `streamable-http`는 `http`의 별칭), stdio, WebSocket. SSE는 deprecated이며 v2.1.265부터 HTTP를 먼저 시도하고 안 되면 SSE로 바꾼다. JSON 설정에 `url`만 있고 `type`이 없으면 stdio로 읽혀 실패한다.
- **설치 범위**: local(`~/.claude.json`, 이 프로젝트), project(`.mcp.json`, 저장소 공유, 승인 필요), user(`~/.claude.json`, 모든 프로젝트). 같은 서버가 여러 곳에 있으면 local, project, user, 플러그인, claude.ai 커넥터 순으로 하나만 쓰고 필드는 병합하지 않는다.
- **tool search**: 기본 on. 시작 시 도구 이름과 서버 지시만 로드하고 정의는 필요할 때 불러온다. 서버별 고정 도구 상한은 없고 실제 한계는 컨텍스트 예산이다. 정의 비용 논의는 [[tool-definition-cost-and-on-demand-loading]].
- **MCP 서버 제공 스킬**: 서버가 도구와 함께 스킬을 제공할 수 있다(v2.1.331+, 이름은 `<server>:<skill>`). 2027-01-21부터 Team·Enterprise에서 기본 on 예정이라고 문서가 적는다.
- **권한**: MCP 도구별 allow/ask/deny. v2.1.352부터 도구의 단일 파라미터 단위 규칙(예 `mcp__github__create_pull_request(repo:acme*)`)도 쓴다 [R2:D18].
- **OAuth**: v2 런타임은 예상 밖 issuer를 거부하고, 토큰 엔드포인트가 HTTPS나 localhost가 아니면 자격 증명을 보내지 않는다.

## 4. Skills와 MCP의 경계
| 상황 | 선택 |
|---|---|
| 외부 서비스·사내 시스템의 동적 데이터, 쓰기 작업 | MCP |
| 절차, 방법론, 정적 도메인 지식 | 스킬 |
| 서비스 사용법 절차가 서비스와 함께 배포돼야 함 | MCP 서버 제공 스킬 |

판단 트리는 [[mcp-vs-skill]]. MCP는 도구 정의가 컨텍스트를 차지하므로, 도구가 많은 서버는 tool search가 꺼진 환경에서 비용이 커진다.

## 5. 보안
- Claude Code 플러그인 보안 문서는 플러그인이 띄우는 MCP 서버, LSP 서버, hook 프로세스가 샌드박스 밖에서 사용자 권한으로 돈다고 적는다. 권한 규칙은 Claude의 도구 호출에만 적용된다. 직접 추가한 stdio 서버도 같은 신뢰 판단 대상이다.
- project 범위 `.mcp.json` 서버는 승인 전엔 연결되지 않는다. 저장소를 클론했다는 이유만으로 승인하지 않는다.
- 패키지 버전을 고정하지 않은 MCP 설정은 공급망 위험이다. 정적 점검은 사용자 셋업의 `mcp-dependency-review` 스킬이 맡는다.
- 이전 판의 "MCP 서버 840개 이상", "Snyk 13% critical" 같은 수치는 1차 출처를 찾지 못해 본문에서 뺐다.

## 6. 다른 런타임
Codex는 `codex mcp-server` 명령과 바이너리를 없애고 app-server로 대체했다. Codex를 MCP 서버로 쓰던 하네스는 깨진다 [R3:C16]. Antigravity는 원격 서버에 `serverUrl` 표기를 쓴다. 비교는 [[capability-matrix]]와 [[antigravity-subagents-mcp-permissions]].

## 언제 이 컴포넌트를 쓰지 않는가
- 모델이 셸이나 기존 CLI로 같은 일을 할 수 있을 때. 도구 정의 비용과 서버 운영 부담만 늘 수 있다. 도구 수를 줄인 사례들은 [[tool-definition-cost-and-on-demand-loading]]에 있다.
- 필요한 것이 절차나 지식뿐일 때. 스킬이 싸다.
- 서버 측에 연결 상태를 유지해야만 동작하는 설계. 현행 사양과 맞지 않는다.
- sampling, roots, logging에 기대는 새 서버. deprecated 기능이다.
- 출처를 검증할 수 없는 서버. 사용자 권한으로 실행된다.

## 관련 자료
- [[mcp-spec-2026-07-28]]: 개정 내용과 무효화된 전제(이력)
- [[mcp-vs-skill]] · [[tool-definition-cost-and-on-demand-loading]] · [[skills]] · [[plugins]] · [[hooks]]
- [[capability-matrix]] · [[trust-security]] · [[antigravity-subagents-mcp-permissions]]

## 출처
- Model Context Protocol, https://modelcontextprotocol.io/ (2026-05-26 확인): 정의
- MCP Specification 2026-07-28 changelog, https://modelcontextprotocol.io/specification/2026-07-28/changelog (mcp-spec-2026-07-28 문서 경유, 2026-08-25 확인)
- Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp (원문 .md, 2026-12-27 확인): v2 런타임, 전송, 범위, tool search, MCP 스킬, OAuth
- Plugin security and trust, https://code.claude.com/docs/en/plugins/security (2026-12-27 확인): 서버 프로세스는 샌드박스 밖, 권한 규칙은 도구 호출에만
- Claude Code CHANGELOG 2.1.352(MCP 파라미터 단위 권한 규칙) [R2:D18] · Codex SDK [R3:C16]
