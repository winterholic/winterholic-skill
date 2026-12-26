---
name: codex
topic: OpenAI Codex 런타임 프로파일: AGENTS.md 누적 연결, description 없는 스킬 목록, hook 14종, 서브에이전트, 메모리, /import
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: https://learn.chatgpt.com/docs/agent-configuration/agents-md.md · https://learn.chatgpt.com/docs/build-skills.md · https://learn.chatgpt.com/docs/hooks.md
tags: [codex, openai, runtime, agents-md, skills, hooks, subagents, memories, import, sandbox]
status: active
verification_note: 근거는 R3가 원문 Markdown으로 수집하고 V-R3가 2026-12-27에 원문과 다시 대조한 claim이다. 작성자는 Codex 문서를 직접 다시 받지 않았다. Codex CLI 0.176.0 릴리스일, IDE·App에서도 description 생략이 기본인지, 서브에이전트의 AGENTS.md 상속 여부는 미확인이다.
revision_note: 2026-12-27 감사 반영: 이미 정정된 문서를 '정정 대상'으로 가리키던 괄호를 지웠다(A1 F9).
---

# OpenAI Codex 런타임 프로파일

## 핵심 한 줄
Codex는 AGENTS.md를 루트에서 CWD까지 디렉터리당 하나씩 이어붙이고(32 KiB 상한) 가까운 파일이 뒤에 와서 우선한다. CLI 0.176.0부터 초기 스킬 목록에 description을 넣지 않는다. hook은 14개 이벤트에 기본 활성화이며 Claude 플러그인 호환 환경변수를 설정한다.

## 기준 버전과 확인 범위
- Codex 문서는 `learn.chatgpt.com/docs/`로 옮겨졌고 Codex는 ChatGPT 데스크톱 앱 안의 표면이 됐다(2026-12-14). CLI와 IDE 확장은 따로 존속한다 [R3:C1]. 기존 코퍼스의 `developers.openai.com/codex/...` 링크는 일부 404다.

## 지시 파일 로딩
- 전역: `~/.codex`의 `AGENTS.override.md` 또는 `AGENTS.md` 중 처음으로 비어 있지 않은 파일.
- 프로젝트: 루트에서 CWD까지 각 디렉터리에서 override, AGENTS.md, fallback 순으로 최대 1개. "Codex concatenates files from the root down ... Files closer to your current directory override earlier guidance because they appear later in the combined prompt." `project_doc_max_bytes` 기본 32 KiB에서 추가를 멈춘다. CWD 아래 디렉터리는 읽지 않는다 [R3:C2, V-R3#9].
- **스펙 표현과 구분.** agents.md 스펙은 "the closest one takes precedence"라고만 쓰고 로드 방식(누적/단일)을 정하지 않는다 [R3:C3]. Copilot은 "nearest AGENTS.md takes precedence"라고 쓴다 [R3:X13]. 기존 코퍼스의 "Codex nearest-wins 단일 적용, CLAUDE.md와 정반대"는 틀렸다. Codex도 누적형이다. 차이는 디렉터리당 1파일, override 파일, 바이트 상한, CWD 아래 미로드다.

## 스킬
- 경로: CWD에서 저장소 루트까지 각 디렉터리의 `.agents/skills`, `$HOME/.agents/skills`, `/etc/codex/skills`, 시스템 번들. 같은 name이어도 병합하지 않는다. 심링크를 따라간다. `agents/openai.yaml`로 `allow_implicit_invocation`과 도구 의존성을 선언한다 [R3:C4].
- **CLI 0.176.0부터 초기 스킬 목록에서 description 제외**, name과 위치만 넣는다. 목적은 "keep the initial prompt short and prevent unrelated descriptions from triggering a skill." 작업 내용이 description에만 있으면 명시 호출하거나 이름을 작업형으로 바꾸라고 권한다(`release` → `write-release-notes`). `omit_skill_descriptions = false`로 되돌린다. 목록 예산은 컨텍스트의 2%(미상이면 8,000자), 최대 10,000토큰 [R3:C5, V-R3#10].
- Responses API의 스킬 discovery는 name과 description을 모두 보여 준다. OpenAI 안에서도 표면마다 노출 방식이 다르다 [R3:C6].

## hooks
- 이벤트 14개: SessionStart(startup·resume·clear·compact·fork), SessionEnd, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse, PreCompact, PostCompact, SubagentStart, SubagentStop, Stop, Interrupt, PreModelRequest, PostModelRequest [R3:C7, V-R3#11. R3 요약의 "15개 안팎"은 14개로 정정].
- 핸들러는 command와 `mcp_tool`. 기본 활성화(`[features] hooks = false`로 끔). 비관리 hook은 검토·신뢰 후 실행. 같은 이벤트의 command hook은 동시에 실행된다. `suppressOutput`은 "parsed but not yet implemented" [R3:C7].
- 위치: `/etc/codex/hooks.json`, `~/.codex/hooks.json`, 신뢰된 `.codex/hooks.json`, config.toml `[hooks]`, 플러그인 `hooks/hooks.json`.
- 플러그인 hook에는 `PLUGIN_ROOT`·`PLUGIN_DATA`와 함께 호환용 `CLAUDE_PLUGIN_ROOT`·`CLAUDE_PLUGIN_DATA`를 설정한다. 번들 스크립트가 바뀌면 재검토를 요구한다 [R3:C8].

## 서브에이전트·병렬
- 기본 활성화. 직접 요청이나 AGENTS.md·스킬 지시가 있을 때만 생성한다(ChatGPT Ultra는 능동 위임). 미설정이면 부모의 모델·reasoning effort, 샌드박스·승인 설정을 상속한다. 비대화형에서 새 승인이 필요하면 실패한다 [R3:C9].
- 커스텀 에이전트는 `~/.codex/agents/` 또는 `.codex/agents/`의 TOML. 동시 수는 `agents.max_concurrent_threads_per_session`(구 `max_threads`). 쓰기 병렬은 주의하고 읽기 위주 병렬을 권한다 [R3:C9].
- AGENTS.md 지시를 서브에이전트가 상속하는지는 문서에서 찾지 못했다(미확인).

## 메모리
- 로컬 Codex는 별도 로컬 메모리 저장소를 둔다. "Keep required team guidance in AGENTS.md or checked-in documentation. Treat memories as a helpful recall layer, not as the only source for rules that must always apply." [R3:C13]. Claude Code v2.1.348의 MEMORY.md 지위 변경과 같은 방향이다.

## 장기 실행
- App의 Persistent mode(GPT-6.3 Astra, reasoning effort 고정, 토큰 소모 큼). "The original /goal workflow relied on reminders between turns to resume unfinished work." 지원 모델에서는 `/goal`과 `/persistent`가 모두 Persistent mode를 켠다. CLI·IDE는 `/goal` Goal mode. goal 텍스트가 첫 프롬프트이자 완료 기준이며 Outcome·Constraints·Verification 3요소를 권한다 [R3:C10]. 하네스 쪽 재촉 루프가 모델 쪽 모드로 흡수되는 사례다.

## 권한·샌드박스
- 샌드박스(무엇을 할 수 있나)와 승인 정책(언제 묻나)은 별개 축. macOS Seatbelt, Linux·WSL2 bubblewrap, Windows 네이티브. Auto-review(`approvals_reviewer = "auto_review"`)는 별도 AI 리뷰어가 승격 요청을 검토하며 데스크톱 앱 기본값이다. "The reviewer can make mistakes. Keep your sandbox and workspace restrictions in place." `approval_policy = "untrusted"`는 더 이상 지원하지 않는다 [R3:C11].
- Rules(Starlark `prefix_rule`, `match`/`not_match`를 inline unit test로)는 experimental [R3:C12].

## 이식·도구
- `/import`: Claude Code·Cursor에서 지시 파일→AGENTS.md, settings.json→config.toml, 스킬, 슬래시 명령→스킬, hooks, 서브에이전트, MCP, Claude Code 프로젝트 메모리, 최근 30일 채팅(최대 50개)을 가져온다. 가져온 뒤 권한·hook 동작 차이·셸 보간 프롬프트를 검토하라고 명시한다. 변환 충실도는 미검증 [R3:C14].
- 플러그인은 ChatGPT와 공용 디렉터리, 스킬·MCP·hooks·UI 확장 번들 [R3:C15]. `codex mcp-server` 명령은 제거됐고 app-server로 대체 [R3:C16]. OTel 로그 내보내기(`[otel]`, 기본 꺼짐), compaction 횟수 지표 `task.compact` [R3:C17].
- 스킬 eval 블로그: 10-20개 프롬프트 CSV(`should_trigger` 열, 음성 대조군 포함), `codex exec --json` JSONL로 결정론적 검사 후 루브릭 채점. 예시 경로가 구버전 `.codex/skills`라 현 문서(`.agents/skills`)와 어긋난다 [R3:D7].

## 기존 코퍼스 정정
| 기존 서술 | 현행 | 근거 |
|---|---|---|
| Codex AGENTS.md nearest-wins 단일 적용 | 루트→CWD 누적 연결, 가까운 파일이 뒤 | R3:C2 |
| Codex hooks 제한적(PreToolUse git guard 정도) | 14개 이벤트, 기본 on, 신뢰 검토, Claude 호환 env | R3:C7·C8, V-R3#11 |
| description 튜닝은 범용 스킬 원칙 | Codex CLI 기본은 description 미노출. Claude Code·Responses API 한정 최적화 | R3:C5 |
| `developers.openai.com/codex/...` 문서 링크 | `learn.chatgpt.com/docs/` | R3:C1 |

## 관련 자료
- [[openai-gpt-models]] — Codex에서 도는 모델의 행동
- [[capability-matrix]] — 런타임 비교
- [[cross-harness-portability-and-steering]] — 이식 판정
- [[harness-portability]] — 이식 hub

## 출처
- Custom instructions with AGENTS.md — https://learn.chatgpt.com/docs/agent-configuration/agents-md.md (V-R3#9 원문 대조)
- Build skills — https://learn.chatgpt.com/docs/build-skills.md (V-R3#10)
- Hooks — https://learn.chatgpt.com/docs/hooks.md (V-R3#11)
- Subagents, Memories, Long-running work, Sandbox, Import — learn.chatgpt.com/docs (R3 docs-page)
- AGENTS.md spec — https://agents.md/ (R3:C3)
- 연구 claim: R3:C1-C17, D7, 검증 V-R3#9·#10·#11 (`evidence/harness-engineering-20261227/research/`)
