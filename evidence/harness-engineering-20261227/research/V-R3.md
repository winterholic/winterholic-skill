# V-R3. R3-openai-cross.md 독립 검증 (2026-12-27)

검증 방법: 원 출처를 curl로 직접 내려받아(Markdown 원문 또는 HTML 원문) 문구를 grep으로 대조했다. WebFetch 요약은 쓰지 않았다. 모든 출처가 HTTP 200으로 열렸다. 검증 대상은 신뢰도 H이거나 하네스 설계 결정에 load-bearing한 claim 15개다.

| # | Claim ID | 판정 | 확인 URL | 근거·메모 |
|---|---|---|---|---|
| 1 | O2 | confirmed | https://developers.openai.com/api/docs/guides/latest-model.md | 세 인용문 모두 원문 그대로 있다. 문서 자체에는 날짜가 없고 2026-12-11은 learn.chatgpt.com 의 GPT-6.3 Astra 공지 날짜에서 온 것이다(그 공지는 "December 11, 2026" 확인). 대상이 "prompt"라는 R3의 한계 서술도 맞다 |
| 2 | O3 | confirmed | https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md | "Remove one group of instructions, examples, or tools at a time, then rerun the same evals." 와 "Do not rewrite a working prompt stack all at once..." 원문 일치. 5단계 마이그레이션 목록도 존재. 문서 날짜 없음(R3 표기와 일치) |
| 3 | O4 | confirmed | 같은 문서 11행 | 10–15%, 41–66%, 33–67% 수치와 "treat these ranges as directional" 단서가 원문 그대로 있다. 벤더 내부 eval이라는 M 등급 처리가 적절하다 |
| 4 | O5 | confirmed | 같은 문서 51행 | "Use ALWAYS, NEVER, must, and only for true invariants such as safety rules ... prefer decision rules." 원문 일치. GPT-5.6 대상 문서라는 범위 한정은 R3가 명시해야 함(표에는 적용 모델 GPT-5.6으로 적혀 있음) |
| 5 | H1 | confirmed | https://openai.com/index/harness-engineering/ | February 11, 2026, Ryan Lopopolo, 0 lines of manually-written code, five months, million lines, roughly 1,500 PRs, three→seven engineers, 3.5 PRs/engineer/day, "Humans steer. Agents execute.", 1/10th 추정 모두 원문 확인 |
| 6 | H3 | confirmed | 같은 글 | "A short AGENTS.md (roughly 100 lines)", "give Codex a map, not a 1,000-page instruction manual" 원문 일치 |
| 7 | H4 | confirmed | 같은 글 | "we write the error messages to inject remediation instructions into agent context" 와 Types → Config → Repo → Service → Runtime → UI 계층 원문 일치 |
| 8 | H5 | confirmed | 같은 글 | "executable docs" 는 원문에 0회. 단 "executable plans"(Repository-local, versioned artifacts (e.g., code, markdown, schemas, executable plans)) 라는 표현은 1회 있다. R3가 이 원문 표현을 직접 인용하지 않은 점은 보완하면 좋다. "doc-gardening" agent 원문 확인 |
| 9 | C2 | confirmed | https://learn.chatgpt.com/docs/agent-configuration/agents-md.md | 전역 override→AGENTS.md 첫 비어있지 않은 파일, 루트→CWD 디렉터리당 최대 1개, "Codex concatenates files from the root down ... Files closer ... appear later", project_doc_max_bytes 32 KiB 모두 원문 일치. "기존 코퍼스 nearest-wins 단일 적용은 틀림" 정정은 근거가 있다 |
| 10 | C5 | confirmed | https://learn.chatgpt.com/docs/build-skills.md | "Starting in 0.176.0" description 제외, 목적 문구, `release`→`write-release-notes`, `omit_skill_descriptions = false`, 2%·8,000자·최대 10,000 토큰 원문 일치. 0.176.0 릴리스일은 이 문서에 없음(R3도 미확인 표기) |
| 11 | C7(+C8) | confirmed | https://learn.chatgpt.com/docs/hooks.md | 열거된 14개 이벤트, command·mcp_tool 핸들러, "Hooks are enabled by default"/`hooks = false`, 비관리 hook 검토·신뢰, 같은 이벤트 command hook 동시 실행, suppressOutput "Parsed today but not yet implemented", CLAUDE_PLUGIN_ROOT/DATA 호환 env 모두 원문 확인. 실제 이벤트 수는 14개이므로 "15개 안팎"은 허용 범위지만 "14개"가 정확하다 |
| 12 | X1 | confirmed | https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ | MAY 19, 2026, June 18, 2026 중단 대상(Google AI Pro·Ultra·무료), "there won't be 1:1 feature parity right out of the gate", Skills·Hooks·Subagents 승계 원문 확인. 다만 R3 확인범위 "full(WebFetch 요약 경유)"는 자기모순 표기다. 요약 경유면 full이 아니다. 이번 검증에서 HTML 원문으로 내용은 확인했다 |
| 13 | X5 | confirmed | https://antigravity.google/docs/skills/ ; https://antigravity.google/changelog/ | `~/.agents/skills/` "Global (cross-tool Agent Skills location; all workspaces)", `~/.gemini/config/skills/` 우선 원문 확인. changelog "v1.5.16 November 24, 2026 ... ~/.agents/skills discovery" 확인. X4의 "v2.32.0 November 13, 2026 Dynamic Workflows" 도 함께 확인. X3의 "Legacy Markdown workflows are deprecated"·"keep working" 도 workflows-to-skills 페이지에서 확인 |
| 14 | X11 | partially | https://docs.grok.com/build/agents-window/reference/third-party-hooks.md ; https://docs.grok.com/build/agents-window/hooks.md | Claude Code hooks 3개 경로 로드, 설정 기본 on, "All matching hooks from every source run", 충돌 시 상위 출처 우선은 원문 확인. 그러나 "Run without a separate trust step" 은 hooks.md의 네이티브 `.cursor/hooks.json` 프로젝트 hook 비교표 문구이고, 같은 문서가 "Require the workspace to be trusted to run" 이라고도 쓴다. Claude hook에 그대로 적용된다는 것은 R3의 추론이다. 또 같은 표에서 TUI 이벤트명은 PascalCase이므로 R3 시사점 표의 "Cursor = camelCase" 는 Agents Window에만 맞다 |
| 15 | X19 | confirmed | https://code.claude.com/docs/en/memory.md ; https://code.claude.com/docs/en/skills.md | "Reading AGENTS.md directly requires Claude Code v2.1.277 or later", CLAUDE.md·.claude/CLAUDE.md·CLAUDE.local.md만 판정에 셈, ~/.claude/CLAUDE.md·managed·.claude/rules 는 세지 않음 원문 확인. skills.md에 `.agents/skills` 0회. 더 강한 근거도 있다: memory.md는 "Not read: ... anything under a `.agents/` directory" 라고 명시한다. 또 `claude-md-and-agents-md` 설정으로 둘 다 읽게 할 수 있어 매트릭스의 "CLAUDE.md, 없으면 AGENTS.md" 는 기본값 한정이다 |

## 부수 확인(표 외)

- O1·O6: latest-model.md에 `gpt-6.3-astra`, Persistent reasoning 최대 24h, 오디오·비디오 이해, "excerpts from the Codex system prompt"(60초 진행 업데이트 포함) 원문 확인. beta 표기는 learn.chatgpt.com 공지에 있음.
- H2: 다이어그램 alt text "What Codex can't see doesn't exist." 확인. H6: "every Friday (20% of the week)", "reviewed in under a minute and automerged" 확인. H7: LogQL·PromQL, Chrome DevTools Protocol, "upwards of six hours" 확인. H8: "Humans may review pull requests, but aren't required to." 와 "This would be irresponsible in a low-throughput environment." 확인.

## 결론

반박된 claim은 없다. 존재하지 않는 문서·기능·버전, 수치 불일치, 발표일 혼동은 발견하지 못했다. 고칠 점은 세 가지다. X1의 확인범위 표기 모순, X11의 trust-step 문구 적용 범위 확대와 Cursor TUI 이벤트명(PascalCase) 누락, C7의 이벤트 수(정확히 14개). X19는 R3가 "부재 증명 아님"으로 낮춰 잡았지만 공식 문서가 `.agents/` 미로드를 명시하므로 더 강하게 써도 된다.
