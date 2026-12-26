---
name: cross-harness-confusion-anti-patterns
topic: 멀티 하네스(Claude Code·Antigravity·Codex) 운영 시 6대 혼동 및 침묵 실패 안티 패턴
category: 04-anti-patterns
added: 2026-10-16
last_verified: 2026-12-27
volatility: runtime
source: Antigravity 공식 docs·changelog · Claude Code 공식 docs/이슈 · Codex 공식 docs · 로컬 하네스 검증(2026-10-16)
tags: [anti-patterns, cross-harness, silent-failure, antigravity, codex, claude-code, sandbox]
status: revised-2026-12-27
revision_note: ③은 Antigravity CLI 1.5.16(2026-11-24)이 ~/.agents/skills를 전역 위치로 공식 지원하면서 무효가 되어 "버전 경계 없는 경로 가정"으로 다시 썼다. ⑤는 10-19 강제 종료가 현행 문서에서 확인되지 않고 "deprecated지만 계속 동작"으로 바뀌어 정정했다. ②에 Gemini CLI 소비자 서비스 종료를 추가했다. 2026-12-27 감사 반영: §7의 AHE 단일 preprint 단정을 삭제하고 [[harness-structure-vs-prose]] 링크로 낮췄다. ④의 Antigravity 규칙 한도 수치는 기준일 1회 표기와 [[antigravity]] 링크로 바꿨다.
verification_note: ③⑤ 정정 근거는 R3 X3·X5·X19와 V-R3 #13·#15의 원문 대조(2026-12-27). ①④⑥은 2026-10-16 관측을 유지하며 이번에 재검증하지 않았다(④의 24KB·20,000토큰 예산은 R3 X7에서 유지 확인).
---

# 멀티 하네스 운영 6대 혼동 및 침묵 실패 안티 패턴

## 핵심 한 줄
멀티 하네스 환경의 가장 치명적인 실패는 에러 메시지가 뜨며 멈추는 것이 아니라, 잘못된 하네스 규격 가정으로 인해 조향 수단이 **조용히 무시(silent discard)**되거나 샌드박스에서 **침묵 차단(silent block/hang)**되는 것이다.

---

## 1. 안티 패턴 ①: 모델 = 실행 하네스 혼동 (Model = Harness Equivalence Trap)

### 증상 및 오해
- "현재 세션 모델이 Claude 3.7 Sonnet이니 프로젝트 루트에 `CLAUDE.md`를 두면 되겠지."
- "Antigravity에서 Claude 모델을 호출하고 있으니 `UserPromptSubmit` 훅과 `Bash` 도구 매처(`matcher: "Bash"`)를 작성하자."

### 침묵 실패 기제
1. **규칙 파일 무시**: Antigravity 하네스는 프로젝트 트리를 스캔할 때 `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md`만을 인식한다. 모델이 Claude라 하더라도 `CLAUDE.md`는 일반 파일로 취급되어 컨텍스트에 전혀 주입되지 않는다 (`spec_verified`).
2. **도구 이름 불일치로 인한 훅 영구 미발동**: Claude Code의 터미널 도구 이름은 `Bash`이지만, Antigravity의 터미널 도구 이름은 `run_command`이다. `hooks.json`에 `"matcher": "Bash"`를 지정하면 에러 없이 정상 로드되지만, 실제로는 어떤 도구 호출과도 매칭되지 않아 가드가 영구 침묵한다 (`runtime_verified`).
3. **페이로드 프로토콜 파싱 실패**: Claude Code 훅은 환경 변수(`CLAUDE_TOOL_NAME` 등)와 JSON 문자열을 혼용하지만, Antigravity 훅은 stdin/stdout을 통한 엄격한 protojson camelCase (`conversationId`, `stepIdx`, `toolCall`) 프로토콜을 요구한다. Claude 스타일 스크립트는 JSONDecodeError를 일으키거나 무시된다.

### 올바른 규약
> **Model ≠ Execution Harness 원칙**: 모델이 무엇이든 실행을 제어하는 주체는 하네스다. Antigravity 하네스에서 동작한다면 모델 종류와 무관하게 Antigravity 런타임 규격(`GEMINI.md`/`AGENTS.md`, `run_command` 매처, `hooks.json`)을 적용해야 한다.

---

## 2. 안티 패턴 ②: Gemini 제품군 경계 혼동 (Product Family Ambiguity)

### 증상 및 오해
- "Gemini CLI의 확장 기능(`gemini-extension.json`)을 Antigravity 플러그인 폴더에 복사하면 동작하겠지."
- "원시 Gemini API SDK(`google-genai`) 문서를 보고 Antigravity SDK 스크립트를 작성하자."
- "Vertex AI Agent Platform의 파이프라인 개념을 Antigravity 로컬 런타임에 직접 대입하자."

### 침묵 실패 기제
Antigravity는 오픈소스 도구 및 클라우드 서비스와 파일 스키마, 설정 위치, 런타임 아키텍처가 완전히 다르다 (`local_observed`, `spec_verified`):

```
[구분해야 할 Google 제품군 경계]
├── Google Antigravity (App 2.0, CLI agy, IDE, Python SDK google-antigravity)
│   └── 규격: .agents/, ~/.gemini/config/, ~/.gemini/antigravity-cli/, plugin.json
├── Gemini CLI (오픈소스 CLI. 소비자 대상 서비스는 2026-06-18 종료, Antigravity CLI로 이전)
│   └── 규격: gemini-extension.json 매니페스트 사용 (Antigravity 플러그인과 비호환)
├── Gemini API 원시 SDK (google-genai)
│   └── 규격: LLM 텍스트/멀티모달 호출 라이브러리 (에이전트 루프, 샌드박스, 훅 런타임 부재)
└── Google Cloud Vertex AI Agent Platform
    └── 규격: 엔터프라이즈 관리형 클라우드 에이전트 인프라 (로컬 디스크 기반 하네스와 무관)
```

1. `gemini-extension.json`은 Antigravity의 `plugin.json`과 매니페스트 필드가 달라 플러그인 로더가 이를 건너뛰고 비활성화한다.
2. `google-genai` 라이브러리는 도구 루프, 샌드박스 실행기, 라이프사이클 훅을 제공하지 않으므로 Antigravity Python SDK(`google-antigravity`)의 대화 루프 계약을 흉내 낼 수 없다.

> 2026-12-27 보강: Gemini CLI와 Gemini Code Assist IDE 확장은 Google AI Pro·Ultra·무료 개인 사용자 요청 처리를 2026-06-18에 중단했고, Antigravity CLI가 Skills·Hooks·Subagents를 승계했다. 유료 API 키와 Enterprise 경로는 유지된다. 벤더 스스로 "there won't be 1:1 feature parity right out of the gate"라고 썼다 [R3:X1, V-R3 #12]. 확장은 `agy plugin import gemini`로 플러그인으로 변환한다 [R3:X2].

### 올바른 규약
설정 파일과 코드를 작성하기 전 대상 환경이 Google Antigravity인지 오픈소스 Gemini CLI인지 명확히 확인하고, Antigravity 공식 스키마(`plugin.json`, `.agents/`)만을 사용한다.

---

## 3. 안티 패턴 ③: `~/.agents/skills` 경로를 버전 경계 없이 가정하기 (Version-blind Path Assumption)

> **정정 이력**: 2026-10-16판은 "Antigravity는 `~/.agents/skills`를 전역 스캔하지 않는다"를 치명적 함정으로 적었다. 이 서술은 Antigravity CLI 1.5.16(2026-11-24) 이후 **무효**다. 당시 관측은 그 시점 버전에서 맞았지만, 버전 조건 없이 적은 것이 이 안티패턴 자체였다.

### 현재 사실 (2026-12-27 확인)
| 런타임 | `~/.agents/skills` | 근거 |
|---|---|---|
| Antigravity CLI ≥1.5.16 | 읽는다. 공식 표기 "Global (cross-tool Agent Skills location; all workspaces)". 같은 이름이면 `~/.gemini/config/skills/`가 우선 | [R3:X5 · antigravity.google/docs/skills · changelog v1.5.16, V-R3 #13] |
| Antigravity App | 지원 시작 버전 **확인 필요** | R3 미확인 목록 |
| Codex | 읽는다(`$HOME/.agents/skills`, 같은 name도 병합하지 않음) | [R3:C4] |
| Cursor(Grok Build)·Copilot·OpenCode | 읽는다. 일부는 `~/.claude/skills`도 함께 읽는다 | [R3:X10·X14·X18] |
| Claude Code | **읽지 않는다.** 공식 memory 문서가 "Not read: ... anything under a `.agents/` directory"라고 명시 | [R3:X19, V-R3 #15] |

### 침묵 실패 기제 (두 방향)
1. **낡은 부정 가정**: 1.5.16 이후에도 "Antigravity는 못 읽는다"고 보고 `~/.gemini/...` 정션을 추가로 걸면, 같은 스킬이 두 경로로 잡힌다. 이름이 같으면 `~/.gemini/config/skills/` 쪽이 이기므로, 한쪽만 고친 사본이 조용히 우선될 수 있다.
2. **과잉 긍정 가정**: "`~/.agents/skills`가 교차 런타임 표준이 됐다"고 보고 Claude Code용 스킬까지 그곳에만 두면 Claude Code에서는 에러 없이 누락된다.
3. **이중 노출**: Cursor처럼 `~/.claude/skills`와 `~/.agents/skills`를 모두 읽는 런타임에서는 정션으로 겹친 스킬이 중복 노출될 수 있다. 다른 런타임의 중복 제거 정책은 확인 필요다 [R3 시사점 2].

### 올바른 규약
- 경로 사실에는 런타임·표면(CLI·App)·버전·확인일을 함께 적는다. 정본은 [[capability-matrix]]에 둔다.
- 정본 스킬 위치는 한 곳으로 정하고, 다른 런타임에는 그 런타임이 공식으로 읽는 경로 하나로만 연결한다. 같은 스킬이 한 런타임에 두 경로로 보이지 않는지 목록 명령으로 확인한다.
- 위치 결정의 세부는 [[cross-harness-portability-and-steering]]을 따른다.

---

## 4. 안티 패턴 ④: `.agents/rules/`의 침묵 규칙 폐기 (Silent Rule Discard)

### 증상 및 오해
- "규칙 파일이니 마크다운으로 내용만 적어서 `.agents/rules/coding-style.md`에 넣어두면 되겠지."
- "프런트매터 필드명을 camelCase(`modelDecision: true`)로 작성하자."
- "규칙이 많으니 `.agents/rules/frontend/react.md`처럼 하위 폴더로 깔끔하게 정리하자."
- "모든 팀 코딩 컨벤션을 50KB 분량으로 상세히 담아 규칙 파일 하나에 몰아넣자."

### 침묵 실패 기제
Antigravity 규칙 엔진은 아래 4가지 조건에서 경고 없이 규칙을 **조용히 폐기(Silent Discard)**하거나 강등한다 (`spec_verified`):

| 결함 유형 | 실패 동작 기제 | 결과 |
|---|---|---|
| **Frontmatter 누락** | Standalone `GEMINI.md`/`AGENTS.md`는 frontmatter가 없어야 하지만, `.agents/rules/*.md` 모듈식 규칙은 YAML frontmatter가 필수다. frontmatter가 없으면 파서가 무효 파일로 판단하고 스킵한다. | 룰 완전 미적용 (Silent Drop) |
| **camelCase 필드명** | Antigravity rules 파서는 `trigger: model_decision` 등 kebab/snake-case 명세를 엄격히 요구한다. camelCase로 작성 시 트리거 조건을 인식하지 못해 비활성 상태로 방치된다. | 룰 트리거 불발 |
| **하위 폴더 배치** | `.agents/rules/` 디렉터리는 1단계 플랫 파일(`*.md`)만 스캔한다. `rules/frontend/` 같은 서브디렉터리는 재귀 탐색되지 않는다. | 룰 탐색 누락 |
| **단일 파일 한도** | 규칙 파일마다 바이트 상한이 있다(2026-12-27 기준 24KB, 현행 값은 [[antigravity]]). 초과 시 경고 없이 **라인 경계에서 강제 절단(truncate)**된다. 파일 뒷부분의 핵심 제약이 날아간다. | 후반부 룰 유실 |
| **공유 예산 초과** | Always-on 및 글로벌 규칙은 전용 토큰 예산(`defaultRulesBudget`, 값은 [[antigravity]])을 공유한다. 총합이 예산을 넘으면 초과된 파일은 인라인 주입에서 **"파일 경로 포인터"로 강등(demote)**된다. | 프롬프트 미주입 (온디맨드 열람으로 전락) |

### 올바른 규약
- `.agents/rules/*.md`는 반드시 1단계 깊이에 배치하고 올바른 YAML frontmatter(`name`, `description`, `trigger`)를 포함한다.
- 규칙 파일은 파일당 한도 안으로 압축하고 상시 규칙 총합을 공유 예산 안에 두며(현행 값은 [[antigravity]]), 정기적으로 `/context` 명령의 `Tracked file sections`로 확인한다.

---

## 5. 안티 패턴 ⑤: 종료 공지 날짜를 실제 동작으로 단정하기 (Announced-date Literalism)

> **정정 이력**: 2026-10-16판은 마이그레이션 문서의 "stop working on October 19, 2026" 문구를 근거로 레거시 workflows가 10-19에 멈춘다고 적었고, 신형 workflows는 "미발표"로 두었다. 2026-12-27 확인 결과 두 서술 모두 현행 문서와 다르다.

### 현재 사실 (2026-12-27 확인)
- 현행 마이그레이션 문서: "Legacy Markdown workflows are deprecated." FAQ: "No. Your existing Markdown workflows keep working while you transition." [R3:X3, V-R3 #13]
- 10-19 종료 문구는 현행 페이지와 changelog 2026-10-15~10-22 항목에서 **발견되지 않았다**. 증거 미발견이지 종료가 없었다는 증명은 아니다.
- 신형은 Dynamic Workflows(`/run-workflow`)다. 에이전트가 짧은 Python 스크립트로 `parallel()`·`pipeline()`을 써서 여러 에이전트를 조정하고, 스크립트는 실행 전 승인을 받는다. App 2.32.0(2026-11-13), CLI `run_workflow` 도구 1.5.9(2026-11-14) [R3:X4, App 날짜는 V-R3 #13 확인].

### 침묵 실패 기제
1. **공지 날짜 = 동작 변경이라는 가정**: 공지된 종료일이 지나면 기능이 사라졌다고 보고 멀쩡히 돌던 워크플로를 지우거나, 반대로 종료일이 미뤄진 것을 모르고 "아직 기한 전"이라며 전환을 미룬다. 둘 다 현행 문서와 런타임을 다시 보지 않아서 생긴다.
2. **유령 기능과 실재 기능의 혼동**: 미발표 기능을 설계에 넣는 것도, 이미 출시된 기능(Dynamic Workflows)을 "미발표"로 계속 피하는 것도 같은 실패다.

### 올바른 규약
- 종료·출시 날짜는 "공지일", "관측된 동작", "확인일"을 따로 적는다.
- 레거시 workflows는 동작 중이어도 deprecated이므로 Agent Skills(`.agents/skills/<name>/SKILL.md`)로 계속 전환한다(`/migrate-workflows`).
- 스크립트형 오케스트레이션이 필요하면 Dynamic Workflows를 쓰되, Python API가 런타임 전용이라 다른 런타임으로 이식되지 않는다는 점을 기록한다 [R3 시사점 표].

---

## 6. 안티 패턴 ⑥: 중첩 Worker Sandbox EPERM 및 `$(...)` Prefix 매칭 해제의 운영 장애 일반화 (Sandbox Denial Misattribution & Prefix Breaking)

### 증상 및 오해
- **증상 1 (원인 과잉 일반화)**: 중첩 에이전트 워커나 샌드박스 환경 내부에서 `ls ~/.gemini` 또는 `ls ~/.agents` 상위 폴더를 실행했을 때 `Operation not permitted (EPERM)` 또는 `/tmp` 쓰기 거부가 발생하자, 이를 "Antigravity CLI 자체의 버그" 또는 "백엔드 배포 장애"로 단정하고 시스템을 고치려 들거나 불필요하게 샌드박스를 우회(bypass)하려 함.
- **증상 2 (프리픽스 매칭 파괴)**: 샌드박스 내에서 사용자 승인을 최소화(Always Allow)하고자 하면서 명령행에 `$(...)` 명령 치환, 백틱(`` `...` ``), `$VAR` 셸 변수, 파이프(`|`), 또는 래퍼(`sudo`, `eval`, `xargs`)를 남발함.

### 침묵 실패 기제
1. **샌드박스 국소 제약의 플랫폼 장애 오인**:
   - 샌드박스 격리 에러(`EPERM`)는 해당 하네스 프로세스가 위치한 로컬 워커 환경의 읽기/쓰기 화이트리스트 정책에 기인한 정상적인 방어 동작이다.
   - 이를 백엔드 서비스의 다운이나 툴 미지원으로 일반화하면, 멀쩡한 런타임을 재배포하거나 샌드박스 보안 규칙을 무력화하는 위험한 조작을 유발한다.
2. **명령 프리픽스 매칭(Prefix Matching) 해제와 무인 행(Hang)**:
   - Antigravity 및 현대 하네스의 샌드박스 자동 승인 엔진은 바이너리와 서브커맨드의 정적 접두사(예: `git status`, `npm test`)를 기반으로 권한을 캐싱하고 자동 통과시킨다 (`local_observed`).
   - 그러나 명령행에 `$(...)` 치환, 백틱, 동적 변수 확장(`${VAR}`), 복잡한 중첩 셸 체인이 포함되면, 보안 엔진은 전체 명령 문자열의 결정론적 안전성을 보장할 수 없어 **프리픽스 매칭을 즉각 해제**하고 매번 사용자 대화형 승인 창을 띄운다.
   - 비대화형(unattended/remote) 운영 환경에서는 아무도 승인 버튼을 누를 수 없으므로, 작업이 무한 대기(hang)되거나 타임아웃으로 침묵 종료된다.

### 올바른 규약
- 샌드박스 거부 발생 시: 환경, 실행 명령, 실패 단계, 구체적 에러 메시지를 분리 기록하고, 임시 쓰기 공간이 필요하면 전역 `/tmp` 대신 할당된 허용 디렉터리(`TMPDIR=<outbox 또는 scratch>`)를 사용한다.
- 샌드박스 자동 승인 유지: 명령행은 `command subcommand arg1 arg2` 형태의 단순 정적 접두사를 유지하고, 복잡한 파이프라인이나 계산 로직은 샌드박스 내 실행 가능한 단일 파이썬/셸 스크립트 파일로 캡슐화하여 호출한다.

---

## 7. 근저 학술 물리 및 설계 원칙

> **상세 이론**: [[harness-structure-vs-prose]] · [[context-rot-length-vs-performance]]

1. **산문적 기대(Prose Assumption)가 침묵 실패를 낳는다**:
   - "모델이 똑똑하니 폴더 구조나 파일 이름이 조금 달라도 알아서 잘 읽겠지"라는 기대는 LLM의 실제 동작과 어긋난다.
   - 구조적 명세(경로, frontmatter, 필드 이름)를 어긴 파일은 모델의 추론 능력과 무관하게 하네스 로딩 단계에서 걸러진다. 구조가 산문보다 낫다는 일반 명제는 preprint 근거의 방향 신호일 뿐이다. 세부와 반례는 [[harness-structure-vs-prose]].
2. **예산 초과와 컨텍스트 오염(Context Rot)**:
   - 파일 한도 무시, 규칙 예산 초과, 레거시 워크플로(단일 파일 12,000자 한도)의 무분별한 로드는 컨텍스트를 무관한 토큰으로 채워 성능을 떨어뜨릴 수 있다 (Chroma 2025, [[context-rot-length-vs-performance]]).
   - 침묵 폐기(demote to file pointer)는 하네스가 에이전트의 컨텍스트 붕괴를 막기 위해 취하는 방어적 메커니즘이므로, 엔지니어는 규칙을 압축하고 필요한 것만 온디맨드로 여는 Progressive Disclosure를 준수해야 한다.

---

## 관련 자료
- [[cross-harness-portability-and-steering]] — 교차 하네스 조향 수단 선택 트리
- [[antigravity-harness-architecture]] — Antigravity 표면 및 로딩 체계
- [[antigravity-skills-and-workflows-migration]] — Antigravity 스킬 구조와 workflows 전환
- [[stale-assumption-family]] — 런타임 특화 가정의 계열 지도
- [[capability-matrix]] — 런타임별 기능·경로 정본
- [[description-bloat]] — 설명 비대화 및 컨텍스트 낭비 안티 패턴
- [[instruction-file-decay]] — 지시문 파일의 부패 및 낡은 규칙 문제
- [[fake-multi-agent-verification]] — 읽었다와 따랐다의 분리

## 출처
- **2026-12-27 재확인 (③⑤② 정정 근거, 원문 직접 대조)**:
  - https://antigravity.google/docs/skills/ — `~/.agents/skills` Global 등재 [R3:X5]
  - https://antigravity.google/changelog/ — CLI v1.5.16(2026-11-24) `~/.agents/skills` discovery, App v2.32.0(2026-11-13) Dynamic Workflows [R3:X4·X5]
  - https://antigravity.google/docs/migration/workflows-to-skills/ — "deprecated", "keep working" [R3:X3]
  - https://antigravity.google/docs/dynamic-workflows/ [R3:X4]
  - https://code.claude.com/docs/en/memory.md — `.agents/` 미로드 명시 [R3:X19]
  - https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (2026-05-19) [R3:X1]
  - 연구 파일: evidence/harness-engineering-20261227/research/R3-openai-cross.md, 검증 V-R3.md #12·#13·#15
- **공식 문서 (`spec_verified`, 2026-10-16)**:
  - https://antigravity.google/docs/migration/workflows-to-skills/ (`Workflows to skills migration`)
  - https://antigravity.google/docs/skills/ (`Agent skills`)
  - https://antigravity.google/docs/cli/commands/context/ (`Context command`)
- **로컬 내장 스킬 및 환경 검증 (`local_observed`, `runtime_verified`, 2026-10-16)**:
  - `~/.gemini/antigravity-cli/builtin/skills/agy-customizations/` (`SKILL.md`, `docs/{rules,hooks,skills,json_configs}.md`)
  - `~/.codex/references/skills-layout.md`
  - macOS 샌드박스 환경 내 명령 실행 및 에러 동작 관측
