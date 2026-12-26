# R3. OpenAI + Cross-runtime 연구 (2026-12-27)

연구자 역할: OpenAI + Cross-runtime Researcher. 기존 코퍼스 기준점: CHANGELOG 2026-11-18, `05-decision-trees/cross-harness-portability-and-steering.md`(2026-10-16), `01-fundamentals/antigravity-harness-architecture.md`(2026-10-16). 이 문서는 그 이후 변경과 기존 서술의 오류만 다룬다. 스킬 파일은 수정하지 않았다.

확인 방법 메모: OpenAI 문서는 `developers.openai.com/*.md` 와 `learn.chatgpt.com/docs/*.md`(Codex 문서가 이전된 위치)의 Markdown 원문을 직접 내려받아 읽었다. Antigravity와 Cursor(Grok Build) 문서는 HTML/Markdown 원문을 직접 받았다. "docs-page"는 해당 공식 페이지 본문을 직접 읽었다는 뜻이다.

## 요약(10줄 이내)

1. OpenAI "Harness engineering"(2026-02-11) 원문 확인. 핵심은 "저장소가 기록 시스템, AGENTS.md는 약 100줄짜리 목차, 커스텀 린트 오류 메시지가 에이전트에게 수정 지시를 주입, 정리는 백그라운드 에이전트가 지속 수행"이다. "executable docs"라는 표현은 원문에 없다.
2. OpenAI 공식 마이그레이션 지침은 "작동하는 프롬프트에서 시작해 한 묶음씩 제거하고 같은 eval을 다시 돌려라, 한꺼번에 다시 쓰지 마라"이다(GPT-5.6 가이드, GPT-6.3 가이드 모두). 기존 "스트레스 테스트" 원칙과 같은 방향이다.
3. **기존 코퍼스 오류 1**: Codex AGENTS.md는 "nearest-wins 단일 적용"이 아니다. 루트에서 CWD까지 디렉터리당 1개씩 이어붙이고(32 KiB 상한) 가까운 파일이 뒤에 와서 우선한다. nearest-wins는 agents.md 스펙과 Copilot의 표현이다.
4. **기존 코퍼스 오류 2**: Codex hooks는 "제한적"이 아니다. 15개 안팎 이벤트, 기본 활성화, 신뢰 검토, Claude 호환 환경변수(`CLAUDE_PLUGIN_ROOT`)까지 갖췄다.
5. **기존 코퍼스 무효화 3**: `~/.agents/skills` 는 이제 Codex·Antigravity·Cursor(Grok Build)·Copilot·OpenCode가 공통으로 읽는 전역 스킬 위치다. Claude Code 공식 문서에서는 이 경로를 찾지 못했다.
6. Codex CLI 0.176.0부터 초기 스킬 목록에서 description을 빼고 name과 위치만 넣는다. description으로 트리거를 튜닝하는 방식은 Codex로 그대로 옮겨지지 않는다.
7. Antigravity "2026-10-19 workflows 종료"는 실제로 강제 종료로 확인되지 않았다. 현재 문서는 "deprecated지만 계속 동작"이라고 쓴다. 신형 workflows는 Dynamic Workflows(Python 스크립트로 에이전트 오케스트레이션, App 2.32.0, 2026-11-13)다.
8. 런타임 지형이 바뀌었다. Gemini CLI는 소비자 대상 서비스가 2026-06-18에 종료되어 Antigravity CLI로 넘어갔다. Cursor는 Grok Build로 리브랜드되었다. Codex는 ChatGPT 데스크톱 앱 안으로 통합되었다. OpenAI Evals 대시보드는 2026-11-30에 종료되고 eval은 Promptfoo로 옮겨 갔다.
9. 교차 호환 로더가 보편화되었다. Cursor는 `.claude/settings.json` hooks와 `.claude/skills`·`.claude/agents` 를 기본으로 읽는다. Codex는 Claude Code와 Cursor 설정을 import한다. Claude Code는 v2.1.277부터 AGENTS.md를 읽는다. 이식성 문제가 "도달 경로 설계"에서 "의도치 않은 이중 로드·공급망 노출"로 이동했다.

## Claim 표

근거유형 약어는 공통 규칙을 따른다. 확인일은 모두 2026-12-27.

### A. OpenAI: 모델·프롬프트 지침

| ID | 주장 | 근거유형 | 출처 제목+URL | 발표일 | 확인일 | 적용 모델·버전 | 적용 런타임·버전 | 확인범위 | 신뢰도 | 한계 | 적용할 reference/결정 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| O1 | 현재 최신 플래그십은 GPT-6.3 Astra(`gpt-6.3-astra`). 새 API 기능은 Persistent reasoning(최대 24h, beta), 네이티브 오디오·비디오 이해 | Official Doc | Using GPT-6.3 — https://developers.openai.com/api/docs/guides/latest-model.md ; What's new GPT-6.3 Astra — https://learn.chatgpt.com/docs/whats-new/gpt-63-astra.md | 2026-12-11 | 2026-12-27 | GPT-6.3 Astra | API·Codex·ChatGPT | docs-page | H | 모델 특성은 벤더 서술. "더 적은 back-and-forth"는 마케팅 성격 | 신규 `01-fundamentals/openai-model-lineage` 포인터 |
| O2 | 마이그레이션 지침 verbatim: *"Start with your existing prompt. Try removing broad instructions about formatting, coding style, and frontend design one at a time."* / *"Compare each change on the same tasks with the reasoning settings you use in production."* / *"we advise leaning on robust evals ... to test the performance of new models"* | Official Doc | 같은 문서(latest-model.md) | 2026-12-11 | 2026-12-27 | GPT-6.3 Astra (6.2→6.3) | API·Agents API | docs-page(원문 Markdown) | H | 스킬·AGENTS.md 재평가를 직접 언급하지는 않음. 대상은 "prompt" | `harness-component-stress-test`에 "모델 전환 시 제거-재측정" 공식 근거로 추가 |
| O3 | GPT-5.6 가이드 verbatim: *"Remove one group of instructions, examples, or tools at a time, then rerun the same evals."* 마이그레이션 5단계 중 *"Do not rewrite a working prompt stack all at once. Otherwise you cannot tell whether a behavior change came from the model, reasoning setting, prompt, tool set, or runtime."* | Official Doc | Prompting guidance for GPT-5.6 Sol — https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md | 미확인(문서에 날짜 없음) | 2026-12-27 | GPT-5.6 계열 | API | docs-page | H | 5.6 대상 문서. 6.x에도 적용된다는 명시는 없음 | 모델 전환 절차의 정본 인용. 변수 1개씩 바꾸기 원칙 |
| O4 | *"In a sample of internal coding-agent eval runs, configurations with leaner system prompts improved evaluation scores by roughly 10–15% while reducing total tokens by 41–66% and cost by 33–67%."* 같은 문서가 "directional로 취급하라"고 단서를 붙임 | Official Eng Research(벤더 내부 eval) | 같은 문서 | 미확인 | 2026-12-27 | GPT-5.6 | 내부 코딩 에이전트 | docs-page | M | 내부 eval이라 재현 불가. 벤더 자기 보고 | `fable-5-harness-implications`의 과잉 명세 위험과 같은 방향. 수치는 "벤더 내부, 방향성"으로만 인용 |
| O5 | *"Use ALWAYS, NEVER, must, and only for true invariants such as safety rules ... For judgment calls ... prefer decision rules."* | Official Doc | 같은 문서 | 미확인 | 2026-12-27 | GPT-5.6 | API | docs-page | H | — | `rule-over-enforcement` 류와 교차 벤더 합의로 연결 |
| O6 | 6.3 프롬프트 지침에 "Codex system prompt 발췌"가 공개됨(독립 판단, 부분 완료 보고, 60초 간격 진행 업데이트 등) | Official Doc | latest-model.md #prompting-best-practices | 2026-12-11 | 2026-12-27 | GPT-6.3 Astra | Codex | docs-page | H | 발췌만 공개. 전체 시스템 프롬프트 아님 | 참고용. 사용자 하네스 규칙과의 중복 점검 재료 |

### B. OpenAI: "Harness engineering" 블로그

| ID | 주장 | 근거유형 | 출처 | 발표일 | 확인일 | 모델 | 런타임 | 확인범위 | 신뢰도 | 한계 | 적용 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 저자 Ryan Lopopolo. 손으로 쓴 코드 0줄, 5개월, 약 100만 줄, PR 약 1,500개, 엔지니어 3명에서 7명, 1인당 하루 평균 3.5 PR. 원칙 "Humans steer. Agents execute." | Industry case(벤더 자사 사례) | Harness engineering: leveraging Codex in an agent-first world — https://openai.com/index/harness-engineering/ | 2026-02-11 | 2026-12-27 | 미명시(Codex 당시 모델) | Codex | full | M | 내부 베타 제품, 외부 재현 없음. "1/10 시간"은 자체 추정 | 신규 case-study 후보 `06-case-studies/openai-agent-first-repo` |
| H2 | 저장소가 기록 시스템(system of record). *"Repository-local, versioned artifacts ... are all it can see."* Slack·Google Docs·암묵지는 저장소에 인코딩해야 쓸 수 있음. 다이어그램 제목 "What Codex can't see doesn't exist." | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | H(주장 존재) / M(일반화) | 단일 저장소 사례 | `memory-overuse`·`instruction-file-decay`와 연결: 지식은 메모리보다 버전 관리되는 docs/ |
| H3 | 큰 단일 지시 파일은 실패(맥락 부족, 지침이 지침 구실을 못 함, 빨리 썩음, 검증 불가). *"A short AGENTS.md (roughly 100 lines)"* 를 목차로. *"give Codex a map, not a 1,000-page instruction manual."* docs/ 아래 design-docs·exec-plans(active/completed/tech-debt)·product-specs·references·generated 구조 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | H | 100줄은 그 팀의 값이지 규범 아님 | `progressive-disclosure`·CLAUDE.md 200줄 공식 기준과 교차 근거 |
| H4 | 커스텀 린트와 CI가 문서 최신성·교차링크·구조, 구조화 로깅·명명·파일 크기를 기계적으로 강제. *"Because the lints are custom, we write the error messages to inject remediation instructions into agent context."* 계층 의존 방향(Types→Config→Repo→Service→Runtime→UI)을 강제 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | H | — | **신규 패턴 후보**: "린트 오류 메시지 = 에이전트 조향 채널". hook과 별개의 결정론적 조향 수단으로 `skill-vs-hook-vs-claude-md` 트리에 추가 검토 |
| H5 | "executable docs" 라는 표현은 원문에 없음. 가장 가까운 개념은 저장소 안에 진행·결정 로그를 둔 실행 계획(exec-plans), 그리고 낡은 문서를 찾아 수정 PR을 여는 반복 "doc-gardening" 에이전트 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | H | 과제 지시문의 용어가 원문에 없다는 사실 자체를 기록 | 인용 시 "executable docs" 대신 원문 용어 사용 |
| H6 | 엔트로피 관리: 매주 금요일 20%를 "AI slop" 정리에 썼으나 확장되지 않음. 편차를 찾아 품질 등급을 갱신하고 리팩터링 PR을 여는 반복 백그라운드 작업으로 대체. 대부분 1분 안에 리뷰되고 자동 병합. golden principles를 저장소에 인코딩 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | M | 자동 병합은 고처리량 전제 | `instruction-file-decay`의 처방 후보(주기적 GC 에이전트) |
| H7 | 관측성: 워크트리마다 앱 인스턴스와 임시 로컬 관측 스택(LogQL·PromQL), Chrome DevTools Protocol을 에이전트에 연결. 단일 Codex 실행이 6시간 이상 작업 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | M | — | 검증 루프 설계 참고 |
| H8 | 리뷰 대부분을 에이전트 간 리뷰로 이동. *"Humans may review pull requests, but aren't required to."* 병합 게이트 최소화. 저자 스스로 *"would be irresponsible in a low-throughput environment"* 라고 한정 | Industry case | 같은 글 | 2026-02-11 | 2026-12-27 | — | Codex | full | H(한정 조건 포함) | 병목이 human QA로 이동했다고 명시. 장기 아키텍처 일관성은 "모른다"고 명시 | **충돌 표시**: 사용자 원칙 "fluency는 증거가 아님·독립 검증"과 긴장. 저처리량 개인 저장소엔 비적용이라는 원문 단서를 함께 인용 |

### C. OpenAI: Codex 런타임 기능

| ID | 주장 | 근거유형 | 출처 | 발표일 | 확인일 | 모델 | 런타임 | 확인범위 | 신뢰도 | 한계 | 적용 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Codex 문서가 `learn.chatgpt.com/docs/` 로 이전되었고 Codex는 ChatGPT 데스크톱 앱 안의 표면이 됨("Chat and Work are now in one place", 2026-12-14). Codex CLI·IDE 확장은 별도로 존속 | Official Doc | Codex llms.txt — https://developers.openai.com/codex/llms.txt ; What's new — https://learn.chatgpt.com/docs/whats-new.md | 2026-12-14 | 2026-12-27 | — | ChatGPT desktop / Codex CLI | docs-page | H | — | 기존 문서의 `developers.openai.com/codex/...` 링크 갱신 필요 |
| C2 | **AGENTS.md 탐색**: 전역(`~/.codex`의 AGENTS.override.md 또는 AGENTS.md 중 첫 비어있지 않은 것) → 프로젝트 루트에서 CWD까지 각 디렉터리에서 override, AGENTS.md, fallback 순으로 최대 1개 → *"Codex concatenates files from the root down ... Files closer to your current directory override earlier guidance because they appear later in the combined prompt."* `project_doc_max_bytes` 기본 32 KiB에서 추가 중단 | Official Doc | Custom instructions with AGENTS.md — https://learn.chatgpt.com/docs/agent-configuration/agents-md.md | 미확인 | 2026-12-27 | — | Codex CLI/App/IDE | docs-page | H | — | **기존 코퍼스 정정**: `cross-harness-portability-and-steering` 매트릭스와 `harness-component-stress-test`의 "Codex nearest-wins 단일 적용 / CLAUDE.md와 정반대"는 틀림. Codex도 누적형이다. 차이는 (a) 디렉터리당 1파일 (b) override 파일 (c) 바이트 상한 (d) CWD 아래는 읽지 않음 |
| C3 | agents.md 스펙: *"the closest one takes precedence"*, FAQ "편집 중인 파일에 가장 가까운 파일이 이김", *"explicit user chat prompts override everything"*. 스키마 없음. Agentic AI Foundation(Linux Foundation) 관리 | Official Doc(스펙 사이트) | AGENTS.md — https://agents.md/ | 미확인 | 2026-12-27 | — | 다수 | docs-page | H | 스펙은 "우선"만 말하고 로드 방식(누적/단일)은 정하지 않음 | 스펙(nearest wins) ≠ Codex 구현(누적 연결)임을 매트릭스에 분리 표기 |
| C4 | **Skills**: `.agents/skills` 를 CWD에서 저장소 루트까지 각 디렉터리, `$HOME/.agents/skills`, `/etc/codex/skills`, 시스템 번들에서 읽음. 같은 name이어도 병합하지 않음. 심링크 따라감. `agents/openai.yaml` 로 `allow_implicit_invocation`·도구 의존성 선언 | Official Doc | Build skills — https://learn.chatgpt.com/docs/build-skills.md | 미확인 | 2026-12-27 | — | Codex CLI/App/IDE | docs-page | H | — | 매트릭스의 Codex 스킬 경로를 `~/.agents/skills` 공식 경로로 확정 |
| C5 | **Codex CLI 0.176.0부터 초기 스킬 목록에서 description 제외**(name과 위치만). 목적은 *"keep the initial prompt short and prevent unrelated descriptions from triggering a skill."* 작업 내용이 description에만 있으면 명시 호출하거나 이름을 작업형으로 바꾸라고 권고(`release` → `write-release-notes`). `omit_skill_descriptions = false` 로 되돌림. 목록 예산은 컨텍스트의 2%(미상이면 8,000자), 최대 10,000 토큰 | Official Doc | 같은 문서 | 미확인(0.176.0 릴리스일 미확인) | 2026-12-27 | — | Codex CLI ≥0.176.0 | docs-page | H | IDE·App에도 같은 기본값인지 문서상 불명확 | **신규 이식성 제약**: `skill-description-tuning`의 description 튜닝은 Claude Code 고유 최적화가 됨. 교차 스킬은 이름 자체를 트리거 신호로 설계 |
| C6 | Responses API 스킬은 discovery에서 name과 description을 모두 보여 줌(Codex CLI 기본값과 다름). `POST /v1/skills` 업로드, 버전 번들 | Official Doc | Skills — https://developers.openai.com/api/docs/guides/tools-skills.md | 미확인 | 2026-12-27 | — | Responses API / Agents API | docs-page | H | — | OpenAI 안에서도 표면별 스킬 노출 방식이 다름 |
| C7 | **Hooks**: 이벤트 `SessionStart`(startup/resume/clear/compact/fork), `SessionEnd`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`, `PostCompact`, `SubagentStart`, `SubagentStop`, `Stop`, `Interrupt`, `PreModelRequest`, `PostModelRequest`. 핸들러는 command와 `mcp_tool`. 기본 활성화(`[features] hooks = false` 로 끔). 비관리 hook은 검토·신뢰 후 실행. 같은 이벤트의 command hook은 동시 실행. 위치 `/etc/codex/hooks.json`, `~/.codex/hooks.json`, 신뢰된 `.codex/hooks.json`, config.toml `[hooks]`, 플러그인 `hooks/hooks.json` | Official Doc | Hooks — https://learn.chatgpt.com/docs/hooks.md | 미확인 | 2026-12-27 | — | Codex CLI/App/IDE | docs-page | H | `suppressOutput`은 "parsed but not yet implemented" | **기존 코퍼스 정정**: 매트릭스의 "Codex hooks: PreToolUse git guard 등 제한적"은 낡음. 판정을 native에서 "부분 portable(스키마 유사)"로 재검토 |
| C8 | 플러그인 hook에 `PLUGIN_ROOT`·`PLUGIN_DATA` 와 함께 *"Codex also sets CLAUDE_PLUGIN_ROOT and CLAUDE_PLUGIN_DATA for compatibility with existing plugin hooks."* 번들 스크립트가 바뀌면 재검토 요구 | Official Doc | 같은 문서 | 미확인 | 2026-12-27 | — | Codex | docs-page | H | — | Claude Code 플러그인 hook의 Codex 이식 가능성 근거 |
| C9 | **Subagents**: 기본 활성화. 직접 요청이나 AGENTS.md·스킬 지시가 있을 때만 생성(ChatGPT Ultra는 능동 위임). 미설정 시 부모의 모델·reasoning effort 상속. 샌드박스·승인 설정 상속. 비대화형에서 새 승인이 필요하면 실패. 커스텀 에이전트는 `~/.codex/agents/` 또는 `.codex/agents/` TOML. `agents.max_concurrent_threads_per_session`(구 `max_threads`). 쓰기 병렬은 주의, 읽기 위주 병렬 권장 | Official Doc | Subagents — https://learn.chatgpt.com/docs/agent-configuration/subagents.md | 미확인 | 2026-12-27 | GPT-6.3 Astra / 6.2 Sol / 6-Luna 권장 매핑 | Codex | docs-page | H | — | `multi-agent-what-works`("쓰기는 단일 스레드")와 교차 벤더 합의 |
| C10 | **장기 실행**: App의 Persistent mode(GPT-6.3 Astra, ∞ 버튼, reasoning effort 고정, 토큰 소모 큼). *"The original /goal workflow relied on reminders between turns to resume unfinished work."* 지원 모델에서는 `/goal` 과 `/persistent` 모두 Persistent mode를 켬. CLI·IDE는 `/goal` Goal mode. goal 텍스트가 첫 프롬프트이자 완료 기준. Outcome·Constraints·Verification 3요소 권장 | Official Doc | Long-running work — https://learn.chatgpt.com/docs/long-running-work.md | 2026-12-11 전후 | 2026-12-27 | GPT-6.3 Astra(Persistent) | Codex App / CLI / IDE | docs-page | H | "Resting 중 토큰 0"은 벤더 서술 | 하네스 측 재촉 루프(Stop hook 재주입)가 모델 측 persistent reasoning으로 흡수되는 사례. `loop-engineering`에 "하네스 루프 → 모델 모드 대체" 항목 |
| C11 | **Sandbox/approval**: 샌드박스(무엇을 할 수 있나)와 승인 정책(언제 묻나)은 별개 축. macOS Seatbelt, Linux/WSL2 bubblewrap, Windows 네이티브. Auto-review(`approvals_reviewer = "auto_review"`)는 별도 AI 리뷰어가 승격 요청을 검토하며 데스크톱 앱 기본값. *"The reviewer can make mistakes. Keep your sandbox and workspace restrictions in place."* `approval_policy = "untrusted"` 는 더 이상 지원하지 않음 | Official Doc | Sandbox — https://learn.chatgpt.com/docs/sandboxing.md ; Auto-review — https://learn.chatgpt.com/docs/sandboxing/auto-review.md ; Agent approvals & security — https://developers.openai.com/codex/agent-approvals-security.md | 미확인 | 2026-12-27 | — | Codex | docs-page | H | — | 기존 `harness-component-stress-test`의 auto_review 항목 유지. "untrusted 제거"를 추가 |
| C12 | Rules(Starlark `prefix_rule`, `match`/`not_match` 를 "inline unit tests"로 둠)는 샌드박스 밖 명령 제어용이며 *"Rules are experimental and may change."* | Official Doc | Rules — https://learn.chatgpt.com/docs/agent-configuration/rules.md | 미확인 | 2026-12-27 | — | Codex | docs-page | H | experimental | "규칙에 내장 테스트"는 권한 규칙 검증 패턴으로 차용 가치 |
| C13 | Memories: 로컬 Codex는 별도 로컬 메모리 저장소. *"Keep required team guidance in AGENTS.md or checked-in documentation. Treat memories as a helpful recall layer, not as the only source for rules that must always apply."* | Official Doc | Memories — https://learn.chatgpt.com/docs/customization/memories.md | 미확인 | 2026-12-27 | — | Codex | docs-page | H | — | `memory-overuse`와 교차 벤더 합의 |
| C14 | Import: Codex CLI `/import` 는 Claude Code·Cursor에서 지시 파일→AGENTS.md, settings.json→config.toml, 스킬, 슬래시 명령→스킬, hooks, 서브에이전트, MCP, Claude Code 프로젝트 메모리, 최근 30일 채팅(최대 50개)을 가져옴. 가져온 뒤 검토할 것으로 권한·hook 동작 차이·셸 보간 프롬프트를 명시 | Official Doc | Import from another agent — https://learn.chatgpt.com/docs/import.md | CLI 0.147.0 무렵(2026-07 말) | 2026-12-27 | — | Codex CLI / ChatGPT desktop | docs-page | H | 변환 충실도는 미검증 | `multi-skill-adaptor` 수작업 이식의 일부를 벤더 네이티브 import가 대체 가능. 단, hook 의미 차이는 벤더도 경고 |
| C15 | 플러그인: ChatGPT와 Codex가 공용 플러그인 디렉터리. 스킬·MCP·hooks·UI 확장 번들. "Agent Plugins" 이식형 매니페스트(CLI 0.147.0) | Official Doc | Plugins — https://learn.chatgpt.com/docs/plugins.md ; What's new(July 27–31) | 2026-07 말 | 2026-12-27 | — | Codex | docs-page | M | Agent Plugins 매니페스트 스펙 원문은 미열람 | 매트릭스 plugin 행 |
| C16 | `codex mcp-server` 명령과 `codex-mcp-server` 바이너리 제거. app-server로 대체 | Official Doc | Codex SDK — https://learn.chatgpt.com/docs/codex-sdk.md | 미확인 | 2026-12-27 | — | Codex | docs-page | H | — | Codex를 MCP 서버로 쓰던 하네스는 깨짐 |
| C17 | OTel 로그 내보내기(`[otel]`, 기본 꺼짐), compaction 횟수 지표 `task.compact`(remote/local) | Official Doc | Advanced config — https://learn.chatgpt.com/docs/config-file/config-advanced.md | 미확인 | 2026-12-27 | — | Codex | docs-page | H | — | 관측성 행 |

### D. OpenAI: API·SDK·eval

| ID | 주장 | 근거유형 | 출처 | 발표일 | 확인일 | 모델 | 런타임 | 확인범위 | 신뢰도 | 한계 | 적용 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | Agents API: *"gives your application access to the Codex harness through an OpenAI-managed API."* 세션·오케스트레이션·compaction·복구를 OpenAI가 관리. `multi_agent.enabled`, `max_concurrent_subagents` | Official Doc | Agents API — https://developers.openai.com/api/docs/guides/agents-api/overview.md ; Multi-agent — .../agents-api/multi-agent.md | 미확인 | 2026-12-27 | gpt-6-astra 예시 | Agents API(beta) | docs-page | H | — | "하네스를 API로 구매" 축. Anthropic managed agents와 같은 범주로 비교 표에 추가 |
| D2 | 서버 측 compaction: `context_management.compact_threshold`. 결과물인 compaction item은 암호화되어 있고 사람이 읽을 수 없음. `additional_tools` 로 추가한 도구 선언이 반복 compaction 뒤에도 보존 | Official Doc | Compaction — https://developers.openai.com/api/docs/guides/compaction.md | 미확인 | 2026-12-27 | — | Responses API | docs-page | H | 불투명한 요약이라 손실 프로파일을 검사할 수 없음 | `context-compaction-implementations`에 "불투명 서버측 compaction" 유형 추가 |
| D3 | 프롬프트 캐싱(GPT-5.6+): 최소 1,024토큰, 쓰기 1.25×(30분)·2.5×(12시간), 읽기 0.1×(일부 6.x는 0.05×), 명시 breakpoint(요청당 쓰기 최대 4개). `configuration_update` 아이템으로 대화 중 reasoning effort를 바꿔도 접두부 보존. 도구는 append-only 관리(`tool_choice:"none"`, `allowed_tools`, tool search) | Official Doc | Prompt caching — https://developers.openai.com/api/docs/guides/prompt-caching.md | 미확인 | 2026-12-27 | GPT-5.6+ / GPT-6.x | Responses API / Agents API | docs-page | H | 가격 수치는 변동 가능 | `prompt-caching-strategy`·`tool-definition-cost`에 교차 벤더 수렴 근거: 명시 breakpoint와 쓰기 비용 구조가 Anthropic과 유사해짐 |
| D4 | Tool search: `tool_search` 도구와 `defer_loading: true`. namespace·MCP 서버 단위로 묶으면 처음엔 이름·설명만 노출. `gpt-5.4` 이상만 지원 | Official Doc | Tool search — https://developers.openai.com/api/docs/guides/tools-tool-search.md | 미확인 | 2026-12-27 | ≥gpt-5.4 | Responses API | docs-page | H | — | `tool-definition-cost-and-on-demand-loading`에 OpenAI 구현 추가 |
| D5 | OpenAI Evals 대시보드 기반 trace grading은 2026-11-30 종료. 에이전트 eval은 Agents SDK trace 검사 후 Promptfoo로 반복 테스트화. *"Promptfoo is part of OpenAI."* | Official Doc | Evaluate agent traces — https://developers.openai.com/api/docs/guides/trace-grading.md ; Evaluate agent workflows — .../agent-evals.md ; Get started with Promptfoo — .../promptfoo-codex.md | 2026-11-30(종료일) | 2026-12-27 | — | API | docs-page | H | — | 기존 `prompt-evaluation-methodology`의 OpenAI Evals 참조가 있으면 낡음 표시 |
| D6 | Agent eval 절차: 대표 입력과 실패 사례 선정 → 최종 응답과 **중간 행동(도구 호출·handoff)** 검사 정의 → 변경 전후 실행, trace 비교로 회귀 단계 특정 | Official Doc | Evaluate agent workflows — https://developers.openai.com/api/docs/guides/agent-evals.md | 미확인 | 2026-12-27 | — | Agents SDK | docs-page | H | — | R6(eval 방법)과 교차 |
| D7 | 스킬 eval 블로그: eval = *"a prompt → a captured run (trace + artifacts) → a small set of checks → a score"*. 성공을 Outcome·Process·Style·Efficiency로 나눔. 스킬 하나에 10–20개 프롬프트 CSV(`should_trigger` 열, 음성 대조군 포함). `codex exec --json` JSONL 이벤트로 결정론적 검사 후 루브릭 채점 | Official Eng Research(벤더 블로그) | Testing Agent Skills Systematically with Evals — https://developers.openai.com/blog/eval-skills.md | 미확인(Markdown에 날짜 없음) | 2026-12-27 | — | Codex CLI | full | H | 예시 경로가 구버전 `.codex/skills`(현 문서는 `.agents/skills`). 문서 간 드리프트 | `two-instance-skill-authoring`·skill-comply 측정에 "트리거 양성/음성 CSV + 실행 trace 검사" 표준 절차로 추가 |

### E. Cross-runtime (Antigravity·Gemini CLI·Cursor/Grok Build·Copilot·OpenCode·Claude Code)

| ID | 주장 | 근거유형 | 출처 | 발표일 | 확인일 | 모델 | 런타임 | 확인범위 | 신뢰도 | 한계 | 적용 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| X1 | Gemini CLI와 Gemini Code Assist IDE 확장은 Google AI Pro·Ultra와 무료 개인 사용자 대상 요청 처리를 2026-06-18에 중단. Antigravity CLI가 Agent Skills·Hooks·Subagents·Extensions(플러그인으로)를 승계. *"there won't be 1:1 feature parity right out of the gate"*. 유료 API 키와 Enterprise 경로는 유지 | Official Doc(벤더 블로그) | An important update: Transitioning Gemini CLI to Antigravity CLI — https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ | 2026-05-19 | 2026-12-27 | — | Gemini CLI → agy | full(WebFetch 요약 경유) | H | OSS 저장소 존속 여부는 원문에 없음(미발견) | **기존 코퍼스 정정**: `antigravity-harness-architecture`의 "Gemini CLI(오픈소스 커뮤니티 CLI)" 서술에 소비자 종료 사실 누락 |
| X2 | Antigravity CLI는 GEMINI.md·AGENTS.md 규칙을 그대로 쓰고 `agy plugin import gemini` 로 확장을 플러그인으로 변환(레거시 commands는 스킬로). 워크스페이스 스킬은 `.gemini/skills/` 에서 `.agents/skills/` 로 옮겨야 함. MCP `httpUrl`/`sseUrl` 미지원, `serverUrl` 사용 | Official Doc | Migrating from Gemini CLI — https://antigravity.google/docs/cli/gcli-migration/ | 미확인 | 2026-12-27 | — | agy CLI | docs-page | H | — | 이식 매트릭스 Gemini 열 |
| X3 | Antigravity 현재 문서: *"Legacy Markdown workflows are deprecated."* FAQ *"No. Your existing Markdown workflows keep working while you transition."* 신형은 Dynamic Workflows | Official Doc | Workflows to skills migration — https://antigravity.google/docs/migration/workflows-to-skills/ | 미확인 | 2026-12-27 | — | Antigravity App/CLI | docs-page | H | 2026-10-19 종료 문구는 현재 페이지에서 미발견. App changelog 2026-10-15~10-22 항목에도 workflows 종료 기록 미발견 | **기존 코퍼스 정정**: `cross-harness-confusion-anti-patterns` ⑤와 매트릭스 "신형 워크플로: 미발표"를 갱신. 10-19 강제 종료는 "증거 미발견", 동작 지속은 공식 문구로 확인 |
| X4 | Dynamic Workflows(`/run-workflow`): 에이전트가 짧은 Python 스크립트를 써서 `parallel()`/`pipeline()` 으로 다수 에이전트를 조정. 각 에이전트는 별도 대화, JSON Schema 구조화 결과 반환, 서로와 스크립트를 보지 못함. 스크립트는 실행 전 승인. App 2.32.0(2026-11-13), CLI `run_workflow` 도구 1.5.9(2026-11-14) | Official Doc | Dynamic Workflows — https://antigravity.google/docs/dynamic-workflows/ ; Changelog — https://antigravity.google/changelog/ | 2026-11-13 | 2026-12-27 | — | Antigravity App ≥2.32.0, CLI ≥1.5.9 | docs-page | H | — | **신규 패턴**: "코드로 쓴 오케스트레이션"이 네이티브 기능이 됨. 사용자 하네스의 Workflow 스크립트 패턴과 같은 범주 → 이식 매트릭스에 "scripted orchestration" 행 추가 검토 |
| X5 | Antigravity 스킬 위치에 `~/.agents/skills/` 가 *"Global (cross-tool Agent Skills location; all workspaces)"* 로 공식 등재. 같은 이름이면 `~/.gemini/config/skills/` 가 우선. CLI 1.5.16(2026-11-24) changelog "discovery of user-global skills in ~/.agents/skills" | Official Doc | Agent skills — https://antigravity.google/docs/skills/ ; Changelog | 2026-11-24 | 2026-12-27 | — | Antigravity CLI ≥1.5.16(App 지원 시점은 미확인) | docs-page | H | gcli-migration 표에는 아직 이 경로가 없음(문서 간 불일치) | **기존 코퍼스 무효화**: `cross-harness-confusion-anti-patterns` ③과 `cross-harness-portability-and-steering` §4의 "Antigravity 치명적 함정"은 CLI ≥1.5.16 기준으로 해소 |
| X6 | Antigravity `/goal`: 정지를 막고 자기 감사를 요구, 증거 기반 완료, *"there's no iteration cap"*, 서브에이전트 대기 시에는 강제 지속 안 함. 권한은 바꾸지 않음 | Official Doc | Goal command — https://antigravity.google/docs/commands/goal/ | 미확인 | 2026-12-27 | — | Antigravity App/CLI | docs-page | H | — | 반복 상한 없는 goal 루프 = 비용 폭주 위험. `loop-design-check`류 판단에 런타임별 상한 차이 기록 |
| X7 | Antigravity 그 밖의 변경: `/compact`(App 2.24.0, 2026-10-15), Stop hook `continuation_active`(CLI 1.5.6), PostToolUse `overwriteResult`(CLI 1.5.21), OpenTelemetry 내보내기(App 2.39.0), workspace trust 출시 시작(App 2.43.0), AGENTS.md 안 `@path` 참조. Rules 예산(파일당 24KB, always_on 합계 20,000토큰 초과 시 포인터 강등)은 유지 | Official Doc | Changelog ; Rules — https://antigravity.google/docs/rules/ | 2026-10-15~12-22 | 2026-12-27 | Gemini 4 계열 | Antigravity | docs-page(changelog 요약문) | M | changelog 요약 수준. 세부 스펙은 미열람 | 기존 antigravity 문서에 "2026-10-16 이후 변경" 부록 |
| X8 | Cursor가 Grok Build로 리브랜드. cursor.com/docs/* 는 docs.grok.com/build/agents-window/* 로 308 리다이렉트, 공식 changelog 상단에 "Cursor is now Grok Build" | Official Doc(리다이렉트·배너) + Community(소유 관계) | https://cursor.com/changelog ; https://docs.grok.com/build/agents-window/rules.md | 2026-11-30(2차 보도 기준) | 2026-12-27 | — | Grok Build(구 Cursor) | docs-page(배너·리다이렉트). 인수 경위는 snippet | M | SpaceX의 Cursor 인수 시점 등은 2차 보도 스니펫만 봄 | 매트릭스 열 이름을 "Cursor(Grok Build)"로 |
| X9 | Cursor(Grok Build) 규칙: `.cursor/rules/*.mdc`(`.md` 는 무시), alwaysApply/globs/description 조합으로 4가지 적용 방식. 중첩 AGENTS.md 지원 *"combined with parent directories, with more specific instructions taking precedence."* Team→Project→User 순 우선. 터미널 UI는 `.grok/rules`, `.cursor/rules`, `.claude/rules/*.md` 까지 읽음 | Official Doc | Rules — https://docs.grok.com/build/agents-window/rules.md | 미확인 | 2026-12-27 | — | Grok Build Agents Window / TUI | docs-page | H | — | `.md` 무시는 Antigravity `.agents/rules` 침묵 폐기와 같은 계열의 조용한 실패 |
| X10 | Cursor(Grok Build) 스킬: `.agents/skills`, `.cursor/skills`, `~/.agents/skills`, `~/.cursor/skills` 와 *"For compatibility, Grok Build also loads skills from Claude and Codex directories: .claude/skills/, .codex/skills/, ~/.claude/skills/, and ~/.codex/skills/."* 중첩 디렉터리 스킬은 해당 하위 경로로 범위 제한. `~/.agents/skills` 는 두 표면(Agents Window·TUI)이 모두 읽는 유일한 경로 | Official Doc | Agent skills — https://docs.grok.com/build/agents-window/skills.md | 미확인 | 2026-12-27 | — | Grok Build | docs-page | H | — | 한 머신에서 같은 스킬이 여러 경로로 중복 노출될 위험 |
| X11 | Cursor(Grok Build)는 **Claude Code hooks를 기본으로 로드**(`.claude/settings.local.json`, `.claude/settings.json`, `~/.claude/settings.json`). "Include Third-Party Plugins, Skills, and Other Configs" 설정이 기본 on. 모든 출처의 일치 hook이 실행되고 충돌 시 상위 출처 우선. Agents Window에서 프로젝트 hook은 *"Run without a separate trust step"*(TUI는 `/hooks-trust` 필요). 서브에이전트는 `.claude/agents/`·`~/.claude/agents/` 도 읽음 | Official Doc | Third party hooks — https://docs.grok.com/build/agents-window/reference/third-party-hooks.md ; Hooks — .../hooks.md ; Subagents — .../subagents.md | 미확인 | 2026-12-27 | — | Grok Build | docs-page | H | 신뢰된 workspace 조건은 별도 문구로 존재. 기본값 on의 보안 영향은 벤더가 직접 논하지 않음 | **신규 안티패턴 후보**: "의도치 않은 교차 런타임 hook 실행". Claude용 hook이 다른 런타임의 다른 도구 이름·페이로드로 실행되거나 이중 실행됨 |
| X12 | Cursor(Grok Build) 샌드박스 `sandbox.json`(`workspace_readwrite`/`workspace_readonly`/`insecure_none`, readBoundary). 엔터프라이즈 정책과 하드코딩 보안 규칙은 약화 불가. Agent SDK(2026-10-20): 폴더형 에이전트(instructions.md·tools/·skills/·mcp-connections/·channels/)와 `agent-sdk eval` | Official Doc | sandbox.json reference — https://docs.grok.com/build/agents-window/reference/sandbox.md ; Changelog 2026-10-20 | 2026-10-20 | 2026-12-27 | — | Grok Build | docs-page | H | — | 매트릭스 sandbox 행 |
| X13 | GitHub Copilot: "coding agent"는 "Copilot cloud agent"로 명칭 변경. 지시 파일 `.github/copilot-instructions.md`, `applyTo` glob 파일, AGENTS.md(*"the nearest AGENTS.md file in the directory tree will take precedence"*), 또는 루트의 단일 CLAUDE.md·GEMINI.md | Official Doc | Adding repository custom instructions — https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions | 미확인 | 2026-12-27 | — | Copilot cloud agent / CLI / IDE | docs-page | H | — | 같은 AGENTS.md가 Codex(누적)와 Copilot(nearest)에서 다르게 해석될 수 있음 |
| X14 | Copilot 스킬: 프로젝트 `.github/skills`·`.claude/skills`·`.agents/skills`, 개인 `~/.copilot/skills`·`~/.agents/skills`. 클라우드 샌드박스에는 dotfiles 저장소의 `.copilot/skills` 로만 개인 스킬 전달. *"Supported locations depend on the surface."* | Official Doc | Agent skills — https://docs.github.com/en/copilot/concepts/agents/about-agent-skills | 미확인 | 2026-12-27 | — | Copilot | docs-page | H | — | 로컬과 클라우드에서 스킬 도달 범위가 다름 |
| X15 | Copilot hooks: `.github/hooks/*.json`(CLI·cloud agent), `~/.copilot/hooks/*.json`(CLI). 이벤트 camelCase(`sessionStart`, `userPromptSubmitted`, `preToolUse`, `postToolUse`, `postToolUseFailure`, `agentStop`, `subagentStop`, `errorOccurred` 등). cloud agent는 일부만 지원. *"Do not assume that the same events, input, or output work unchanged across surfaces."* | Official Doc | Hooks for GitHub Copilot — https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-hooks | 미확인 | 2026-12-27 | — | Copilot | docs-page | H | — | 같은 벤더 안에서도 표면별 hook 부분집합 |
| X16 | Copilot CLI에서 저장소 지시는 세션 에이전트에는 포함되지만 *"are not included for a custom subagent by default"*. 내장 에이전트(explore, general-purpose, code-review, research, rubber-duck, security-review) | Official Doc | Custom agents — https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-custom-agents | 미확인 | 2026-12-27 | — | Copilot CLI | docs-page | H | — | Claude Code non-fork 서브에이전트(CLAUDE.md 상속)와 반대 기본값. `subagent-context-inheritance`에 런타임 비교 추가 |
| X17 | Copilot CLI: auto-compaction, `/compact`, `/context`, Autopilot mode, `/sandbox enable` 로컬 샌드박스, `--cloud` 클라우드 샌드박스, 폴더 신뢰는 경로 권한·샌드박스와 별개. Copilot Memory(저장소 사실을 코드 인용과 함께 저장) | Official Doc | About Copilot CLI — https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli ; About Copilot Memory — .../copilot-memory | 미확인 | 2026-12-27 | — | Copilot CLI | docs-page | H | — | 매트릭스 |
| X18 | OpenCode: AGENTS.md를 전역 다음에 CWD에서 홈 방향으로 모두 로드. AGENTS.md가 없는 디렉터리는 CLAUDE.md로 대체, 전역이 없으면 `~/.claude/CLAUDE.md`. 같은 디렉터리에선 AGENTS.md 우선이라 심링크는 한 번만 로드. 스킬은 `.opencode/skills` 와 호환 경로 `.claude/skills`·`.agents/skills`·`~/.claude/skills`·`~/.agents/skills` | Official Doc | Rules — https://opencode.ai/docs/rules/ ; Skills — https://opencode.ai/docs/skills/ | 미확인 | 2026-12-27 | — | OpenCode | docs-page | H | — | AGENTS.md↔CLAUDE.md 심링크 전략이 OpenCode에선 안전함을 공식 확인 |
| X19 | Claude Code는 v2.1.277 이상에서 CLAUDE.md·CLAUDE.local.md가 CWD와 상위에 없으면 AGENTS.md를 직접 읽음. `~/.claude/CLAUDE.md`·managed·`.claude/rules/` 는 이 판정에서 세지 않음. 스킬 경로 문서에는 `.claude/skills` 계열만 있고 `.agents/skills` 는 미발견 | Official Doc | Memory — https://code.claude.com/docs/en/memory.md ; Skills — https://code.claude.com/docs/en/skills.md | 미확인 | 2026-12-27 | — | Claude Code ≥2.1.277 | docs-page(grep 범위) | M | `.agents/skills` 미발견은 문서 grep 결과일 뿐 부재 증명 아님 | R1 계열과 교차 확인 필요. 매트릭스 Claude Code 열 |

## 하네스 설계 시사점

### 범용 원칙 (런타임 무관, 교차 벤더 합의로 강화된 것)

1. **모델 전환 = 제거 실험**. OpenAI(O2·O3)와 기존 Anthropic 계열 근거가 같은 절차를 말한다. 모델을 바꾸면 기존 산문 지시를 한 묶음씩 제거하고 같은 eval로 재측정한다. 한꺼번에 다시 쓰면 원인을 분리할 수 없다(O3 verbatim). `harness-component-stress-test`의 트리거 조건에 "모델 전환 시점"을 명시할 근거다.
2. **절대 규칙은 불변식에만**(O5). 판단 영역은 결정 규칙으로 쓴다.
3. **저장소가 기록 시스템, 지시 파일은 목차**(H2·H3). 메모리는 회상 계층일 뿐 필수 규칙의 유일한 출처가 되면 안 된다(C13). Anthropic 쪽 progressive disclosure와 같은 결론이다.
4. **린트 오류 메시지는 조향 채널이다**(H4). 기존 조향 수단 트리(CLAUDE.md / skill / hook / permission)에 "커스텀 린트·CI 메시지" 칸이 없다. 이 칸은 런타임에 관계없이 이식되는 유일한 결정론적 조향 수단이다. 모든 에이전트가 같은 린터 출력을 읽기 때문이다. arXiv 2604.25850 "구조는 전이되고 산문은 전이되지 않는다"와 정합한다.
5. **쓰기는 단일 스레드, 읽기만 병렬**(C9, 기존 `multi-agent-what-works`와 일치).
6. **eval은 최종 결과와 중간 행동을 모두 검사**(D6·D7). 스킬 eval은 should_trigger 양성/음성 CSV 10–20개와 실행 trace의 결정론적 검사가 최소 단위다.

### 런타임별 구현 차이 (같은 이름, 다른 의미)

| 축 | 차이 | 근거 |
|---|---|---|
| AGENTS.md 계층 | 스펙·Copilot = nearest takes precedence. Codex = 루트→CWD 누적 연결(디렉터리당 1개, 32 KiB). OpenCode = CWD→홈 누적. Cursor = 부모와 결합, 구체적인 것 우선. Claude Code = CLAUDE.md 없을 때만 AGENTS.md | C2·C3·X9·X13·X18·X19 |
| 스킬 트리거 신호 | Claude Code·Responses API = name+description. **Codex CLI ≥0.176 = name+위치만** | C5·C6 |
| 서브에이전트 지시 상속 | Claude Code non-fork = CLAUDE.md 상속(기존 코퍼스). Copilot CLI 커스텀 서브에이전트 = 저장소 지시 기본 미포함. Codex = 모델·effort·샌드박스 상속(지시 상속은 문서상 불명) | X16·C9 |
| hook 이벤트 명명 | Claude·Codex = PascalCase. Cursor·Copilot = camelCase. Antigravity = 6개 이벤트, protojson camelCase 필드 | C7·X11·X15 |
| goal 루프 상한 | Antigravity = 반복 상한 없음. Codex = Persistent mode는 모델 측, Goal mode는 리마인더 방식. Claude Code = 백오프(기존 코퍼스) | X6·C10 |
| 프로젝트 hook 신뢰 | Codex = 신뢰된 프로젝트 레이어만, 비관리 hook은 검토 필수. Cursor Agents Window = 별도 신뢰 단계 없음(TUI는 `/hooks-trust`) | C7·X11 |

### 네이티브 기능으로 대체 가능한 커스텀 하네스

| 커스텀 하네스 | 대체 후보 네이티브 기능 | 판단 |
|---|---|---|
| Stop hook으로 "계속해" 재주입하는 루프 | Codex Persistent mode / `/goal`, Antigravity `/goal` | 대체 가능. 단 Antigravity는 상한 없음, Codex Persistent는 토큰 소모 큼. 예산 가드는 여전히 하네스 몫 |
| 스크립트형 멀티에이전트 오케스트레이션 | Antigravity Dynamic Workflows, Agents API `multi_agent` | 같은 범주. 이식은 안 됨(Python API가 런타임 전용) |
| `multi-skill-adaptor` 수작업 이식 | Codex `/import`, Antigravity `/migrate-agent-se…`·`agy plugin import`, Cursor·Copilot·OpenCode의 `.claude/*` 호환 로딩 | 경로 도달은 상당 부분 대체. 의미 보존(hook 페이로드·권한·셸 보간)은 벤더들 스스로 "검토하라"고 경고(C14) |
| 승인 피로를 줄이는 커스텀 권한 hook | Codex Auto-review, Antigravity/Cursor Auto mode | 대체 가능하나 벤더 스스로 "리뷰어는 틀릴 수 있다, 샌드박스 유지"(C11). 파괴적 명령 차단 hook은 유지(`harness-component-stress-test` 예외 3종과 일치) |
| 커스텀 trace 로깅 hook | Codex OTel, Antigravity OTel 내보내기, Agents API tracing | 대체 가능 |

### 이식성 제약 (새로 생긴 것)

1. **`~/.agents/skills` 가 사실상 교차 런타임 전역 경로가 됨**(C4·X5·X10·X14·X18). 다만 Claude Code 문서에서는 미발견(X19). 정본 위치 결정에 직접 영향이 있다. 현재 코퍼스 §4의 도달 경로도(`~/.claude/skills` 정본 + 정션)를 재평가해야 한다.
2. **이중 로드 위험**. Cursor는 `~/.claude/skills` 와 `~/.agents/skills` 를 모두 읽고, OpenCode·Copilot도 `.claude/skills` 를 읽는다. 정션으로 두 경로에 같은 스킬을 두면 중복 노출될 수 있다. Antigravity는 경로 기준 중복 제거를 하지만(기존 코퍼스), 다른 런타임의 중복 제거 정책은 미확인이다. Codex는 같은 name도 병합하지 않는다(C4).
3. **description 튜닝 비이식성**(C5). 교차 스킬은 이름에 작업 동사를 넣어 이름만으로 매칭되게 설계한다.
4. **hook 교차 실행**(X11). `.claude/settings.json` 에 둔 hook이 Grok Build에서도 기본으로 실행된다. 도구 이름(Bash vs Shell)과 페이로드 차이 때문에 가드가 조용히 통과하거나 오작동할 수 있다. 보안 가드 hook은 런타임 식별 후 분기하거나 런타임별로 따로 둔다.

### 기존 원칙·코퍼스와 충돌하는 것 (별도 표시)

| # | 기존 서술 | 새 근거 | 처리 제안 |
|---|---|---|---|
| ⚠1 | Codex AGENTS.md "nearest-wins 단일 적용", "CLAUDE.md 누적 로드와 정반대"(`cross-harness-portability-and-steering` 매트릭스, `harness-component-stress-test`) | C2: Codex는 루트→CWD 누적 연결 | 정정 필요. nearest wins는 스펙·Copilot 의미로 한정 |
| ⚠2 | Codex 생명주기 훅 "PreToolUse git guard 등 제한적", 판정 native | C7·C8: 15개 안팎 이벤트, Claude 호환 env | 매트릭스 갱신. 판정 재검토 |
| ⚠3 | Antigravity `~/.agents/skills` 자동 발견 안 됨(안티패턴 ③, §4 "치명적 함정") | X5: 공식 전역 경로(CLI ≥1.5.16) | 버전 조건부로 무효화 |
| ⚠4 | Antigravity workflows 2026-10-19 종료, 신형 미발표 | X3·X4: deprecated지만 동작, 신형 = Dynamic Workflows | 갱신 |
| ⚠5 | "Gemini CLI = 오픈소스 커뮤니티 CLI"(제품 경계 절) | X1: 소비자 서비스 2026-06-18 종료 | 갱신 |
| ⚠6 | description 튜닝을 범용 스킬 원칙으로 서술(`skill-description-tuning` 계열) | C5: Codex CLI 기본값은 description 미노출 | "Claude Code·API 한정"으로 범위 표기 |
| ⚠7 | 사용자 원칙 "중요한 주장은 독립 검증, fluency는 증거 아님" | H8: OpenAI는 리뷰 대부분을 에이전트 간으로 넘기고 병합 게이트 최소화 | 충돌로 병기. 원문 단서("저처리량 환경에선 무책임")로 개인 저장소엔 비적용 |
| ⚠8 | 기존 코퍼스의 OpenAI 문서 링크(`developers.openai.com/codex/...`) | C1: 문서 이전 | 링크 점검 |

## 미확인·차단 목록

- **차단 없음(접근 실패)**. 이번 라운드에서 대상 공식 도메인(openai.com, developers.openai.com, learn.chatgpt.com, antigravity.google, docs.grok.com, docs.github.com, opencode.ai, code.claude.com)은 모두 200으로 열렸다. 리다이렉트만 있었다: `cursor.com/docs/*` → `docs.grok.com/build/agents-window/*`(308). `developers.openai.com/codex/{agents-md,long-running,goals,changelog}.md` 는 404였고, Codex llms.txt가 가리키는 `learn.chatgpt.com/docs/` 로 옮겨서 읽었다(대체 사실 명시).
- `cursor.com/docs/context/memories` 는 rules 페이지와 같은 크기로 응답했다. 리다이렉트로 추정하며, Cursor(Grok Build) 로컬 Memories 기능의 현존 여부는 **미확인**이다.
- Codex CLI 0.176.0 릴리스 날짜 **미확인**. IDE·App에도 description 생략이 기본값인지 **미확인**.
- Codex 서브에이전트가 AGENTS.md를 상속하는지 문서에서 **미발견**.
- Antigravity App(데스크톱)이 `~/.agents/skills` 를 읽기 시작한 버전 **미확인**. 확인된 것은 CLI 1.5.16 changelog와 현 skills 문서뿐이다.
- Antigravity workflows "2026-10-19 종료" 공지 원문은 현재 페이지와 changelog에서 **미발견**. 증거 미발견이지 종료가 없었다는 증거는 아니다.
- Gemini CLI 오픈소스 저장소의 현재 상태 **미확인**(공식 블로그에 언급 없음, GitHub 미열람).
- Cursor→Grok Build 소유 관계(SpaceX 인수 시점 등)는 **2차 보도 스니펫만** 봤다. 1차 공지(grok.com/news/cursor-is-now-grok-build)는 미열람.
- OpenAI "Agent Plugins" 매니페스트 스펙 원문, Agents SDK 샌드박스 문서(`agents/sandboxes.md`, 내려받았으나 정독 안 함)는 **미정독**.
- Copilot 플러그인: hooks 문서에 "hooks supplied by plugins"(Copilot app) 언급만 확인. 플러그인 스펙 자체는 **미열람**.
- Cursor(Grok Build)의 compaction·goal/장기 실행 기능은 **미조사**. llms.txt에 "Max mode" 언급만 있다.
- O4의 10–15%/41–66% 수치는 OpenAI 내부 eval이며 외부 재현은 **미발견**.
- 스킬 eval 블로그(D7) 발표일 **미확인**(Markdown 본문에 날짜 없음, 검색 스니펫에도 없음).

## Capability Matrix 초안

범례: 지원 / 부분 / 미지원 / 미확인. 괄호 안은 근거 ID. Claude Code 열의 "코퍼스"는 기존 스킬 references(Internal)를 뜻하며 이번 라운드에서 재검증하지 않았다(X19 제외).

| 기능 | Claude Code | Codex | Antigravity / Gemini CLI | Cursor (Grok Build) | Copilot |
|---|---|---|---|---|---|
| skills | 지원 (코퍼스, X19). `.agents/skills` 미발견 | 지원 (C4·C5·C6). CLI ≥0.176은 description 미노출 | 지원 (X5·X2). `~/.agents/skills` 포함. Gemini CLI는 소비자 종료(X1) | 지원 (X10). `.claude`·`.codex` 스킬도 로드 | 지원 (X14). `.claude/skills`·`.agents/skills` 로드 |
| hooks | 지원 (코퍼스, 이벤트 약 29개) | 지원 (C7·C8). 15개 안팎, 기본 on, 신뢰 검토 | 지원 (X7, 코퍼스). 6개 이벤트 | 지원 (X11). Claude hooks까지 기본 로드 | 지원 (X15). cloud agent는 부분집합 |
| subagents | 지원 (코퍼스) | 지원 (C9). TOML 커스텀 에이전트 | 지원 (X4·X7, 코퍼스). Dynamic Workflows 포함 | 지원 (X11). `.claude/agents` 호환 | 지원 (X16). 내장 6종과 커스텀 프로필 |
| project instructions file | 지원 (X19). CLAUDE.md, 없으면 AGENTS.md | 지원 (C2). AGENTS.md 누적 연결 | 지원 (X2). GEMINI.md·AGENTS.md | 지원 (X9). `.mdc` 규칙과 AGENTS.md | 지원 (X13). copilot-instructions·AGENTS.md·CLAUDE.md·GEMINI.md |
| memory | 지원 (코퍼스, auto memory) | 지원 (C13). 로컬 메모리 저장소 | 부분 (코퍼스의 Knowledge 항목. 이번 라운드 미재확인) | 미확인 (memories URL이 rules로 응답) | 지원 (X17). Copilot Memory |
| MCP | 지원 (코퍼스) | 지원 (C4의 openai.yaml 의존성, C16). `codex mcp-server` 는 제거 | 지원 (X2) | 지원 (X12 Agent SDK mcp-connections, docs 목록) | 지원 (X16 커스텀 에이전트 MCP 설정) |
| compaction | 지원 (코퍼스) | 지원 (C7 Pre/PostCompact, C17, D2 API) | 지원 (X7 `/compact`) | 미확인 | 지원 (X17 auto-compaction·`/compact`) |
| goal/long-run | 지원 (코퍼스 `/goal` 백오프) | 지원 (C10). Persistent mode·`/goal` | 지원 (X6). 반복 상한 없음 | 미확인 | 부분 (X17 Autopilot mode. goal 의미론은 미확인) |
| sandbox/approval | 지원 (코퍼스) | 지원 (C11·C12). 샌드박스·승인 2축과 Auto-review | 지원 (코퍼스, X7 workspace trust) | 지원 (X12 sandbox.json) | 지원 (X17 `/sandbox enable`·`--cloud`·도구 승인 옵션) |
| plugin | 지원 (코퍼스) | 지원 (C15). ChatGPT 공용 디렉터리 | 지원 (X2 `agy plugin import`, X7) | 지원 (X12, docs plugins 페이지) | 부분 (X15. 플러그인 제공 hook 언급만 확인) |
