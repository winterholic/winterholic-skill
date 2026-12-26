---
name: cross-harness-portability-and-steering
topic: Claude Code · Antigravity · Codex 교차 하네스 조향 수단 선택 및 이식 판정(portable/dual-adapter/native) 결정 트리
category: 05-decision-trees
added: 2026-10-16
source: Antigravity 공식 docs · Claude Code 공식 docs · OpenAI Codex 공식 docs · multi-skill-adaptor 내부 명세
last_verified: 2026-12-27
volatility: runtime
tags: [cross-harness, decision-tree, steering, portability, antigravity, codex, claude-code]
status: revised-2026-12-27
revision_note: 2026-12-27 개정. Codex AGENTS.md를 루트→CWD 누적 연결로 정정, ~/.agents/skills 공통 전역 경로와 Claude Code의 .agents/ 미로드 반영, Codex hooks "제한적"·workflows 10-19 종료 서술 정정. 2026-12-27 감사 반영: "Claude Code는 name == dirname 강제" 삭제(로컬 검사 규칙으로 귀속), 12,000자를 레거시 workflows 한도로 귀속하고 스킬은 본문 500줄 권장선으로, AHE 단일 preprint 단정을 링크로 완화, §4에 조건별 결론, 도구명 Agent, 수치·매트릭스 중복을 09 프로파일·capability-matrix 링크로 바꿔 21KB에서 축소.
verification_note: 2026-10-16 Antigravity 공식 문서·로컬 번들(spec_verified, local_observed). 2026-12-27분은 연구 R3와 독립 검증 V-R3 원문 대조. Antigravity App의 ~/.agents/skills 지원 버전과 런타임별 같은 이름 스킬 중복 제거 정책은 미확인.
---

# 교차 하네스 조향 수단 선택 및 이식 판정 결정 트리

## 핵심 한 줄
조향 설계의 0순위는 모델이 아니라 **실행 하네스(Claude Code, Antigravity, Codex)**를 식별하는 것이다. 그다음 컴포넌트별로 계약이 보존되는지(portable / dual-adapter / native) 판정하고, 스킬 도달 경로를 런타임 조합에 맞춰 설계한다. 이 순서를 어기면 파일이 조용히 무시되는 침묵 실패가 난다.

이 문서는 판정 절차만 담는다. 런타임별 현행 값(hook 이벤트 수, rules 한도, 스킬 경로, 버전 조건)은 [[capability-matrix]], [[claude-code]], [[antigravity]], [[codex]]에 있다.

---

## 1. 0단계: 실행 하네스 식별 (모델 ≠ 실행 하네스)

```
현재 프로세스를 구동하는 실행 런타임이 무엇인가?
 ├─ Claude Code CLI                → CLAUDE.md / .claude/ hooks / Bash 도구 규격
 ├─ Antigravity (App/CLI/IDE/SDK)  → GEMINI.md·AGENTS.md / .agents/hooks.json / run_command 도구 규격
 └─ OpenAI Codex CLI               → AGENTS.md / ~/.codex/config.toml / approval_policy 규격
```

시스템 프롬프트 주입, 디렉터리 탐색, 도구 호출 가로채기, 샌드박스 강제는 하네스가 한다. Antigravity에서 모델을 Claude로 바꿔도 Antigravity 규격을 따르고, 거기 둔 `CLAUDE.md`나 Claude Code 전용 hook은 조용히 무시된다 (`spec_verified`, `local_observed`).

---

## 2. 1단계: Antigravity 안에서 조향 수단 고르기

한도·이벤트 목록·필드 형식은 [[antigravity-rules-and-hooks]]와 [[antigravity]]가 정본이다. 여기서는 어디에 둘지만 고른다.

```
새 조향을 어디에 둘 것인가?
├─ ① 되돌릴 수 없는 명령 차단, 네트워크·파일 쓰기 통제인가?
│   └─ Permissions & Terminal Sandbox (Deny > Ask > Allow)
├─ ② 모델이 방심해도 결정론적으로 강제해야 하는가?
│   └─ Lifecycle Hooks (.agents/hooks.json 또는 ~/.gemini/config/hooks.json)
├─ ③ 모든 세션에 상시 적용할 프로젝트 기본 규약인가?
│   └─ Standalone Rules (GEMINI.md / AGENTS.md). 예산을 넘으면 포인터로 강등된다
├─ ④ 특정 glob이나 상황에만 필요한 규칙인가?
│   └─ Scoped Rules (.agents/rules/*.md, frontmatter trigger, 1단계 플랫 배치)
├─ ⑤ 다단계 절차·런북·체크리스트인가?
│   └─ Agent Skills (.agents/skills/<name>/SKILL.md)
│        - description 필수. name은 선택(기본은 디렉터리명). Claude Code도 같다
│        - name == dirname 일치는 사용자 로컬 check-skill.py 규칙이다 (`local_observed`).
│          여러 런타임과 그 검사를 함께 통과하려면 name을 디렉터리명과 같게 명시하는 편이 안전하다
│        - Agent Skills 표준 권장선: 본문 500줄 미만. 넘는 문서는 references/로 분리
│        - 레거시 Markdown workflows(.agents/workflows/, 단일 파일 12,000자 한도)의 공식 대체재.
│          2026-12-27 기준 문서는 "deprecated지만 계속 동작"이라 쓴다. 10-19 강제 종료는 증거 미발견(R3:X3)
└─ ⑥ 깊은 탐색처럼 컨텍스트 격리가 필요한 부차 작업인가?
    └─ Subagents (invoke_subagent / define_subagent / .agents/agents/<name>.md)
```

name 규칙의 근거: [[antigravity-skills-and-workflows-migration]] §2, [[skills]].

---

## 3. 2단계: 컴포넌트별 이식 판정

판정은 `multi-skill-adaptor`의 3단계 분류를 따른다. 기준은 실행 계약이 대상 하네스에서 그대로 보존되는가다.

- **`portable`**: 정본 한 벌을 링크나 공통 스펙으로 두 개 이상 하네스가 그대로 발견하고 실행한다.
- **`dual-adapter`**: `references/`·`scripts/`는 한 벌, 진입점(SKILL.md, 설정 sidecar, hook 래퍼)은 하네스별로 얇게 나눈다.
- **`native`**: 특정 하네스 고유 구조(Claude fork 컨텍스트, Antigravity protojson overwrite, Codex approvals_reviewer)에 묶여 옮기면 계약이 깨진다.

각 셀의 현행 경로·이벤트 수·버전 조건은 [[capability-matrix]]에 있다. 아래 표는 판정과 그 이유만 적는다.

| 컴포넌트 | 판정 | 판정 이유와 주의점 | 검증 상태 |
|---|---|---|---|
| 상시 지침 | `dual-adapter` | Claude Code·Codex 모두 상위→하위 누적이다(Codex는 가까운 파일이 뒤에 와서 우선, "nearest wins"는 agents.md 스펙·Copilot 표현). Claude Code는 CLAUDE.md가 없을 때만 AGENTS.md를 읽는다. 공통 규약은 AGENTS.md에, 전용 규약은 분리 | `spec_verified` (R3:C2·C3·X19) |
| 조건부 규칙 | `dual-adapter` | path-scoped rules, `.agents/rules`(frontmatter 필수), 서브디렉터리 AGENTS.md로 표현이 다르다 | `spec_verified` |
| 에이전트 스킬 | `portable` 또는 `dual-adapter` | 표준 frontmatter와 `references/` 구조는 portable. `context: fork` 같은 전용 필드에 기대면 dual-adapter. Codex CLI 최신 기본값은 초기 목록에 description을 넣지 않으니 이름에 작업 동사를 넣는다(R3:C5). 경로는 §4 | `local_observed`, R3:C4·C5·X5 |
| 생명주기 hook | `native` | 이벤트 이름, 페이로드 필드, 도구 이름(`run_command` 대 `Bash`)이 다르다. Codex hook은 "제한적"이 아니다(R3:C7). Grok Build는 `.claude/settings.json` hook을 기본 실행하므로 보안 hook은 런타임 식별 후 분기한다(R3:X11). 로직은 셸 스크립트로 공유, 등록은 하네스별 | `runtime_verified` |
| 서브에이전트 | `dual-adapter` | 선언 방식이 다르다(Claude Code `Agent` 도구 `subagent_type`, Antigravity 도구 호출, Codex TOML). 지시 상속 기본값이 런타임마다 달라 위임 메시지에 필요한 지시를 직접 넣는다 | `spec_verified` |
| MCP | `portable` | 설정 포맷(JSON/TOML)만 다르고 서버와 stdio 프로토콜은 같다 | `spec_verified` |
| 권한·샌드박스 | `native` | OS 샌드박스 구현과 정책 문법이 다르다. 공통화하지 않는다 | `spec_verified` |
| 스크립트형 워크플로 | `native` | Claude Code dynamic workflows, Antigravity Dynamic Workflows, Codex Agents API는 같은 범주지만 스크립트 API가 런타임 전용이다(R3:X3·X4) | `spec_verified` (2026-12-27) |

### `multi-skill-adaptor`와의 경계
이 스킬은 어느 하네스에 어떤 컴포넌트로 둘지 판정하고, `multi-skill-adaptor`는 그 판정을 디스크에 구현한다(frontmatter 감사, 링크 생성, Codex sidecar 생성과 loader 검증).

---

## 4. 스킬 도달 경로: 정본을 어디에 둘까

`~/.agents/skills`는 Codex, Antigravity CLI ≥1.5.16, Grok Build, Copilot, OpenCode가 공통으로 읽는 전역 경로가 됐다. Claude Code는 `.agents/` 아래를 읽지 않는다고 공식 문서에 적혀 있다(R3:C4·X5·X10·X14·X18·X19). 런타임별 현행 지원 여부는 [[capability-matrix]] "지시 파일과 스킬" 표가 정본이다.

```
[정본] ~/.claude/skills/<name>/          ← Claude Code가 직접 스캔
          │
          └─ 링크 ─▶ ~/.agents/skills/<name>   ← Codex · Antigravity CLI ≥1.5.16
                                               · Grok Build · Copilot · OpenCode
[주의] Grok Build · Copilot · OpenCode는 .claude/skills 도 읽는다 → 이중 노출 가능
[보조] Antigravity App, CLI 1.5.16 미만: ~/.gemini/config/skills/ 또는 프로젝트 .agents/skills/
```

### 조건별 결론
1. **Claude Code를 포함하는 조합**: 정본은 `~/.claude/skills`에 두고 `~/.agents/skills`에 링크를 건다. Claude Code만 공통 경로를 읽지 않기 때문이다.
2. **Claude Code를 쓰지 않는 조합**: 정본을 `~/.agents/skills`에 바로 둔다. 링크가 필요 없다.
3. **`.claude/skills`와 `~/.agents/skills`를 함께 읽는 런타임(Grok Build·Copilot·OpenCode)을 쓸 때**: 같은 스킬이 두 번 노출될 수 있다. 중복 제거 정책은 런타임마다 미확인이다. Codex는 같은 name도 병합하지 않는다(R3:C4). 해당 런타임에서 목록을 직접 띄워 확인하고, 문제가 되면 그 런타임 쪽 경로 하나를 끈다.
4. **Antigravity App을 쓸 때**: App이 `~/.agents/skills`를 읽기 시작한 버전은 미확인이다. App에서 스킬이 안 보이면 `~/.gemini/config/skills/`에 링크하거나 등록한다. 같은 이름이면 그쪽이 우선한다.
5. **Codex 프로젝트 스킬**: CWD에서 저장소 루트까지의 `.agents/skills`와 `/etc/codex/skills`도 읽고 심링크를 따라간다(R3:C4).

<details>
<summary>역사 메모: CLI 1.5.16 이전 Antigravity 등록법 (2026-10-16 기록)</summary>

당시 Antigravity는 CWD에서 `.git` 루트까지의 `.agents/`만 스캔했고 `~/.agents/skills`를 자동 발견하지 않았다 (`local_observed`). 그래서 프로젝트 루트 `.agents/skills.json`에 `{"entries": [{"path": "~/.claude/skills"}]}`를 선언하거나, CLI는 `~/.gemini/antigravity-cli/skills/<name>`, App/IDE는 `~/.gemini/config/skills/<name>`에 정션을 맺었다. CLI 1.5.16(2026-11-24)에서 전역 discovery가 들어오며 CLI 쪽은 해소됐다(R3:X5, V-R3).
</details>

---

## 5. 설계 원칙의 근거

- **구조 대 산문**: 교차 하네스 설계에서 문구 튜닝보다 파일 배치와 인터페이스 구조에 힘을 싣자는 방향은 preprint 근거의 방향 신호다. 단일 연구라 확정 명제가 아니다. 세부 수치와 반례는 [[harness-structure-vs-prose]].
- **상시 로드 최소화**: 규칙을 전부 상시 로드하지 않고 조건부 규칙·스킬로 나누는 이유는 [[context-rot-length-vs-performance]].

---

## 관련 자료
- [[capability-matrix]] · [[claude-code]] · [[antigravity]] · [[codex]] — 런타임별 현행 값의 정본
- [[antigravity-harness-architecture]] · [[antigravity-rules-and-hooks]] — Antigravity 표면·로딩, rules 한도와 hook 규격
- [[antigravity-skills-and-workflows-migration]] — Antigravity 스킬 구조와 레거시 workflows(deprecated, 동작 지속) 전환
- [[cross-harness-confusion-anti-patterns]] — 멀티 하네스 혼동과 침묵 실패
- [[harness-portability]] — 이식 hub
- [[skill-vs-hook-vs-claude-md]] · [[steering-mechanisms-official]] · [[harness-component-stress-test]] · [[harness-decision-framework]] — Claude Code 조향 선택과 공통 결정 질문

## 출처
- **공식 문서 (`spec_verified`, 2026-10-16)**: https://antigravity.google/docs/skills/ · https://antigravity.google/docs/migration/workflows-to-skills/ · https://antigravity.google/docs/cli/commands/context/ · https://code.claude.com/docs/en/skills · https://code.claude.com/docs/en/hooks
- **로컬 규격 (`local_observed`, 2026-10-16)**: Antigravity CLI 내장 `agy-customizations` 스킬 문서, `multi-skill-adaptor` 판정 매트릭스, Codex 개인 스킬 배치 문서
- **2026-12-27 개정 근거 (연구 R3 원문, 독립 검증 V-R3)**: https://learn.chatgpt.com/docs/agent-configuration/agents-md.md · https://agents.md/ · https://learn.chatgpt.com/docs/build-skills.md · https://learn.chatgpt.com/docs/hooks.md · https://antigravity.google/changelog/ · https://code.claude.com/docs/en/memory.md ("Not read: ... anything under a `.agents/` directory")
