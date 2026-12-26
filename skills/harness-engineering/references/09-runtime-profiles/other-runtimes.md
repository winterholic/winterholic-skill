---
name: other-runtimes
topic: 그 밖의 런타임 프로파일: Grok Build(구 Cursor), GitHub Copilot, OpenCode, Gemini CLI의 지시 파일·스킬·hook 로딩과 교차 로드 위험
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: https://docs.grok.com/build/agents-window/ · https://docs.github.com/en/copilot · https://opencode.ai/docs/ · https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
tags: [grok-build, cursor, copilot, opencode, gemini-cli, cross-runtime, hooks, skills, double-load]
status: active
verification_note: 근거는 R3 docs-page claim이며 X1·X11은 V-R3가 2026-12-27에 원문 대조했다(X11은 부분 정정). 작성자는 이 문서들을 직접 다시 받지 않았다. Cursor와 Grok Build의 소유 관계, Grok Build의 compaction·장기 실행·메모리 기능은 미확인이다.
---

# 그 밖의 런타임 프로파일

## 핵심 한 줄
Grok Build(구 Cursor), Copilot, OpenCode는 `.claude/skills`·`~/.agents/skills` 같은 다른 런타임 경로를 기본으로 읽는다. 특히 Grok Build는 `.claude/settings.json`의 Claude Code hooks까지 기본으로 로드하므로, Claude Code용 가드 hook이 다른 도구 이름과 페이로드로 실행되거나 이중 실행될 수 있다.

## Grok Build (구 Cursor)
- **리브랜드.** `cursor.com/docs/*`가 `docs.grok.com/build/agents-window/*`로 308 리다이렉트되고 공식 changelog 상단에 "Cursor is now Grok Build" 배너가 있다. 인수 경위 같은 소유 관계는 2차 보도 스니펫만 봤다. **소유 관계 미확인** [R3:X8].
- **규칙.** `.cursor/rules/*.mdc`만 읽고 `.md`는 무시한다. alwaysApply·globs·description 조합으로 4가지 적용 방식. 중첩 AGENTS.md를 지원하며 "combined with parent directories, with more specific instructions taking precedence." Team→Project→User 순 우선. 터미널 UI(TUI)는 `.grok/rules`, `.cursor/rules`, `.claude/rules/*.md`까지 읽는다 [R3:X9]. `.md` 무시는 조용한 실패 계열이다.
- **스킬.** `.agents/skills`, `.cursor/skills`, `~/.agents/skills`, `~/.cursor/skills`에 더해 "For compatibility, Grok Build also loads skills from Claude and Codex directories: .claude/skills/, .codex/skills/, ~/.claude/skills/, and ~/.codex/skills/." `~/.agents/skills`는 Agents Window와 TUI가 모두 읽는 유일한 경로 [R3:X10].
- **hooks.** Claude Code hooks를 세 경로(`.claude/settings.local.json`, `.claude/settings.json`, `~/.claude/settings.json`)에서 로드한다. "Include Third-Party Plugins, Skills, and Other Configs" 설정이 기본 on. 모든 출처의 일치 hook이 실행되고 충돌 시 상위 출처가 우선한다 [R3:X11, V-R3#14].
  - **정정(V-R3#14).** "Run without a separate trust step"은 네이티브 `.cursor/hooks.json` 프로젝트 hook에 관한 비교표 문구이고, 같은 문서가 "Require the workspace to be trusted to run"이라고도 쓴다. 이 문구가 Claude hooks에 그대로 적용된다는 것은 R3의 추론이다. 이벤트명은 Agents Window가 camelCase, TUI는 PascalCase다.
- 서브에이전트는 `.claude/agents/`·`~/.claude/agents/`도 읽는다 [R3:X11].
- **샌드박스.** `sandbox.json`(`workspace_readwrite`·`workspace_readonly`·`insecure_none`, readBoundary). 엔터프라이즈 정책과 하드코딩 보안 규칙은 약화할 수 없다. Agent SDK(2026-10-20): 폴더형 에이전트와 `agent-sdk eval` [R3:X12].
- compaction, goal·장기 실행, 로컬 Memories의 현존 여부는 미조사·미확인이다.

## GitHub Copilot
- "coding agent"가 "Copilot cloud agent"로 이름이 바뀌었다 [R3:X13].
- **지시 파일.** `.github/copilot-instructions.md`, `applyTo` glob 파일, AGENTS.md("the nearest AGENTS.md file in the directory tree will take precedence"), 또는 루트의 단일 CLAUDE.md·GEMINI.md. 같은 AGENTS.md가 Codex(누적)와 Copilot(nearest)에서 다르게 해석될 수 있다 [R3:X13].
- **스킬.** 프로젝트 `.github/skills`·`.claude/skills`·`.agents/skills`, 개인 `~/.copilot/skills`·`~/.agents/skills`. 클라우드 샌드박스에는 dotfiles 저장소의 `.copilot/skills`로만 개인 스킬이 전달된다. "Supported locations depend on the surface." [R3:X14].
- **hooks.** `.github/hooks/*.json`(CLI·cloud agent), `~/.copilot/hooks/*.json`(CLI). 이벤트는 camelCase(`sessionStart`, `userPromptSubmitted`, `preToolUse`, `postToolUse`, `postToolUseFailure`, `agentStop`, `subagentStop`, `errorOccurred` 등). cloud agent는 일부만 지원. "Do not assume that the same events, input, or output work unchanged across surfaces." [R3:X15].
- **서브에이전트.** Copilot CLI에서 저장소 지시는 세션 에이전트에는 들어가지만 "are not included for a custom subagent by default". Claude Code non-fork 서브에이전트(CLAUDE.md 상속)와 기본값이 반대다. 내장 에이전트는 explore, general-purpose, code-review, research, rubber-duck, security-review [R3:X16].
- CLI: auto-compaction, `/compact`, `/context`, Autopilot mode, `/sandbox enable`, `--cloud`. 폴더 신뢰는 경로 권한·샌드박스와 별개. Copilot Memory는 저장소 사실을 코드 인용과 함께 저장 [R3:X17]. 플러그인 스펙은 미열람.

## OpenCode
- AGENTS.md를 전역 다음에 CWD에서 홈 방향으로 모두 로드한다. AGENTS.md가 없는 디렉터리는 CLAUDE.md로 대체하고, 전역이 없으면 `~/.claude/CLAUDE.md`를 쓴다. 같은 디렉터리에서는 AGENTS.md가 우선이라 심링크는 한 번만 로드된다 [R3:X18].
- 스킬은 `.opencode/skills`와 호환 경로 `.claude/skills`·`.agents/skills`·`~/.claude/skills`·`~/.agents/skills` [R3:X18].

## Gemini CLI
- 소비자 대상(Google AI Pro·Ultra·무료 개인) 요청 처리를 2026-06-18에 중단했다. 유료 API 키와 Enterprise 경로는 유지. 기능은 Antigravity CLI가 승계하며 1:1 기능 동등성은 처음부터 보장되지 않는다 [R3:X1, V-R3#12]. 이전 절차는 [[antigravity]].

## 공통 위험: 교차 로드
1. **이중 로드.** Grok Build는 `~/.claude/skills`와 `~/.agents/skills`를 모두 읽고, Copilot·OpenCode도 `.claude/skills`를 읽는다. 정션으로 두 경로에 같은 스킬을 두면 중복 노출될 수 있다. Codex는 같은 name도 병합하지 않는다. 다른 런타임의 중복 제거 정책은 미확인이다 [R3 시사점, R3:C4].
2. **hook 교차 실행.** `.claude/settings.json`에 둔 hook이 Grok Build에서도 기본으로 실행된다. 도구 이름(Bash 대 Shell)과 페이로드 차이로 가드가 조용히 통과하거나 오작동할 수 있다. 보안 가드 hook은 런타임을 식별해 분기하거나 런타임별로 따로 둔다 [R3:X11 기반 추론].
3. **지시 파일 의미 차이.** nearest(Copilot, 스펙)와 누적(Codex, OpenCode, Grok Build)이 섞인다. 공유 AGENTS.md는 하위 파일이 상위를 덮어쓴다는 가정 없이 써야 안전하다.

## 관련 자료
- [[capability-matrix]] — 런타임 비교표
- [[claude-code]] · [[codex]] · [[antigravity]] — 주요 런타임 프로파일
- [[harness-portability]] — 이식 hub
- [[cross-harness-confusion-anti-patterns]] — 런타임 혼동 실패 유형

## 출처
- Grok Build: rules·skills·hooks·third-party hooks·subagents·sandbox — https://docs.grok.com/build/agents-window/ (R3:X8-X12, V-R3#14)
- Copilot: custom instructions·agent skills·hooks·custom agents·CLI — https://docs.github.com/en/copilot (R3:X13-X17)
- OpenCode: rules·skills — https://opencode.ai/docs/rules/ , https://opencode.ai/docs/skills/ (R3:X18)
- Gemini CLI 전환 공지 — https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (2026-05-19, V-R3#12)
