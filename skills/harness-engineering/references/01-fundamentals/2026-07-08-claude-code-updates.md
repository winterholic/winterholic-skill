---
name: 2026-07-08-claude-code-updates
topic: 2026년 7~8월 Claude Code 하네스 관련 메커니즘 변경 (v2.1.212–2.1.239)
category: 01-fundamentals
added: 2026-08-25
source: https://code.claude.com/docs/en/changelog (수집 에이전트 WebFetch + 검증 에이전트 원문 grep 대조)
tags: [changelog, subagents, hooks, permissions, skills, 2026-07, 2026-08]
volatility: runtime
status: historical
revision_note: 2026-12-27 historical 전환. 현재 상태는 claude-code 런타임 프로파일로 옮겼다. 동시 실행 20 캡(현행 64), fork의 기본 활성화 상태, Todo 제거 대상 모델 범위, 5단계·depth 계보 미해결 항목에 정정을 붙였다.
verification_note: 항목 내용은 신뢰도 높음. 버전 태깅은 1차 대조로 정정했으나 일부 미대조 잔존(2026-08-25 기록 그대로).
---

# 2026-07~08 Claude Code 하네스 변경 다이제스트

> 현재 상태는 [[claude-code]] 또는 [[claude-fable-5-2]] 를 보라. 이 문서는 2026-08-25 시점 기록이다(historical).
>
> **정정(2026-12-27, CHANGELOG·sub-agents 문서 직접 확인)**: ① 동시 실행 캡은 v2.1.349에서 **20에서 64로** 바뀌었다(메모리 4GB 이하 32). 아래 §2의 "20 캡"은 현행이 아니다. ② 중첩 기본 depth 3은 현행 문서와 일치한다. 6월 "5단계"와의 계보 불일치는 해소되지 않았지만 현행 값은 3층이다. ③ fork 모드는 현재 기본으로 켜져 있고 사용자는 `/subtask`로 fork한다. ④ Todo·Task 도구는 현재 Opus 4.7·Sonnet 4.6·Haiku 4.5 이하에서만 기본 제공된다(R2:D16). ⑤ `DirectoryAdded` hook은 현행 hooks 문서 35종 목록에 있다. ⑥ §6의 1M→200K 스위치는 이번에 재확인하지 않았다. 현행 auto-compact 기본 창은 대부분의 1M 모델에서 약 400K다(v2.1.334).

## 핵심 한 줄
7~8월 변경은 **단일 방향이 아니다** — 안전·자원 가드레일은 강화되고 위임(서브에이전트) 제약은 완화됐으며, 그 사이에 **컨텍스트 격리 전제를 흔드는 신규 프리미티브(subagent forking)** 가 들어왔다.

> ⚠️ **버전 태깅 신뢰도 경고.** 이 문서의 1차 수집은 changelog를 요약 모델을 통해 읽어 **18건 중 8건에서 버전 번호가 어긋났다.** 아래는 검증 에이전트가 원문 grep으로 정정한 값이다. **표기 없는 항목을 버전 민감 근거로 쓰기 전에는 원문을 한 번 더 대조하라.**
> 또한 이 라운드는 **현장 각도 수집자가 사망**해(StructuredOutput 재시도 초과) **공식 문서 한 각도만 반영**돼 있다. 실사용 반증은 비어 있다.

---

## 1. ★ 컨텍스트 격리 전제를 흔드는 변경 — subagent forking

**v2.1.232: subagent forking 기본 활성화.** `subagent_type: "fork"` 서브에이전트가 **부모의 전체 대화와 prompt cache를 상속**한다.

⇒ 기존 코퍼스의 **"서브에이전트 = 깨끗한 컨텍스트"** 전제([[../02-components/subagents]], [[../03-patterns/context-reset-vs-compaction]])가 **부분 무효화**된다. 이제 두 종류가 공존한다:
- **격리형** — fresh context. 부모 오염 없음. 기존 전제 그대로
- **fork형** — 부모 대화 상속. 컨텍스트 리셋 효과 **없음**, 대신 캐시 재사용과 맥락 연속성

**부품 선택 시 반드시 구분해야 한다.** "서브에이전트를 쓰면 컨텍스트가 깨끗해진다"는 조언은 이제 fork형에 대해 거짓이다.

관련: **v2.1.212** — `/fork`는 대화를 **별도 백그라운드 세션**으로 복사(`claude agents`에 독립 행), 기존 in-session 서브에이전트 실행은 **`/subtask`로 개명**. Task 툴의 `mode` 파라미터 deprecated(무시). 서브에이전트는 부모 세션의 permission mode를 기본 상속.

## 2. 서브에이전트 자원 정책이 7~8월에 여러 번 뒤집혔다

| 버전 | 변경 |
|---|---|
| v2.1.212 | 세션당 spawn **200 캡 신설**(`CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION`, `/clear`로 리셋) + WebSearch 세션당 200 캡 |
| v2.1.217 | **동시 실행 20 캡**(`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`) / 중첩 서브에이전트 **기본 비활성** *(2026-12-27 정정: v2.1.349에서 64로 변경)* |
| v2.1.219 | 중첩 **depth 3 기본**(이전 1). `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`로 비활성화 |
| v2.1.224 | **세션당 200 spawn 캡 제거** — 장시간 세션이 새 에이전트를 거부하지 않음(동시성·depth 제한은 유지) |

⚠️ **미해결 충돌**: 기존 코퍼스의 *"중첩 서브에이전트 5단계 캡"*(2026-06 공식 whats-new, [[2026-06-claude-code-updates]]·[[../02-components/subagents]])과 changelog의 *"depth 1이 기본이었다 → 3으로 상향"* 이 **숫자 계보상 이어지지 않는다.** 5 → (217)비활성 → (219)3 인지, 6월의 "5단계"가 background chain 한정의 별개 축인지 **미확인**. 기존 파일을 고치기 전에 확인이 필요하다.

## 3. "모델이 좋아져서 스캐폴딩을 뺐다"의 검증 가능한 버전

**v2.1.233 — Todo/task-tracking 툴(TaskCreate/Get/Update/List, TodoWrite)이 Opus 4.8·Sonnet 5·Fable 5·Mythos 5 및 이후 모델에서 제공 중단.** `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`로 복구.

이것이 [[../04-anti-patterns/vendor-narrative-provenance]]의 마케팅성 서사와 다른 점: **블로그 문장이 아니라 코드에서 제거됐고, 복구 스위치가 문서화돼 있어 A/B가 가능하다.** 하네스 부품 제거의 실측 가능한 사례로 쓸 수 있다.

같은 계열 — **v2.1.215**: Claude가 `/verify`·`/code-review` 스킬을 **스스로 실행하지 않음**(사용자 명시 호출 필요). 자동 발동 정책의 후퇴이며 [[../03-patterns/skills-in-practice-anthropic]]의 anti-railroading이 제품에 반영된 사례. **v2.1.232**: 커스텀 서브에이전트 생성 권유 시작 팁과 `/powerup` 넛지 제거. **v2.1.222**: ultraplan 제거.

## 4. 신규 hook 이벤트

**`DirectoryAdded` (v2.1.219)** — `/add-dir` 또는 SDK `register_repo_root` control request가 세션 도중 새 작업 디렉터리를 등록한 뒤 발화. [[../02-components/hooks]]에 없는 이벤트.
(payload 스키마는 공식 hooks 레퍼런스 미열람 — **확인 필요**)

## 5. 권한·샌드박스 시맨틱 정정 (fail-closed 방향)

- **v2.1.214** — `Edit(src/**)` 같은 **단일 세그먼트 `dir/**` allow 룰**이 트리 어디에 있든 중첩 `dir/` 하위 쓰기를 자동 승인하던 버그 수정 → `<cwd>/dir`로만 한정. **기존 `Tool(param:value)` 권한 룰 항목의 시맨틱이 바뀌었다.** 함께 10,000자 초과 Bash 명령은 항상 prompt, FD 리다이렉트 형식은 fail-closed
- **v2.1.212** — plan mode가 `touch`·`rm` 등 파일 변경 Bash 명령을 permission prompt나 SDK `canUseTool` 콜백 **없이 자동 실행**하던 버그 수정. **plan mode를 안전 경계로 신뢰해 온 하네스 설계에 직접 영향**
- **v2.1.216** `sandbox.filesystem.disabled` / **v2.1.219** `sandbox.network.strictAllowlist` / **v2.1.232** `sandbox.ripgrep` 범위 제한
- **v2.1.214** `EndConversation` 툴

## 6. 컨텍스트 강제 축소

**v2.1.223** — `CLAUDE_CODE_DISABLE_1M_CONTEXT`가 고정 목록이 아니라 **1M 네이티브 윈도를 가진 모든 Claude 모델**을 auto-compaction으로 200K에 묶도록 변경. 미인식 모델 ID도 가정 윈도 내로 강제(`CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT=1`로 해제).
⇒ [[2026-06-claude-code-updates]]의 "1M 컨텍스트로 context anxiety가 구세대화됐다"는 메모에 **운영상 반대 압력**이 붙었다. 1M이 있어도 200K로 묶는 스위치를 제품이 제공한다.

## 7. 완전 신규 컴포넌트 3종 (코퍼스에 카테고리 자체가 없음)

**(a) self-hosted environments** — **v2.1.224** `claude self-hosted-runner`로 자기 머신·컨테이너를 Claude Code web/mobile/desktop 세션의 실행처로 전환(Team·Enterprise). v2.1.238에 `--defer-shutdown-max-min`, `--proxy-authorization-command/--proxy-authorization-file`.

**(b) cross-session messaging — 서브에이전트가 아닌 세션 간 토폴로지**
- **v2.1.224** `SendMessage`·`ListAgents` 최초 도입(macOS/Linux), `crossSessionInbound`·`dialogExpiry` 설정(권한 우회 수신분 승인 보류)
- **v2.1.229** `ListAgents`가 끊긴 Remote Control 세션을 `offline`, 클라우드 세션을 `cloud`로 라벨링
- **v2.1.232** 프롬프트에서 `@`로 다른 세션을 이름으로 멘션 → `SendMessage`로 직접 도달
- **v2.1.238** Windows 지원

⇒ 기존 코퍼스의 멀티에이전트 축은 전부 **부모-자식(서브에이전트)** 이다. **동료-동료(세션 간)** 는 새 축이다.

**(c) `/goal` — loop-engineering의 네이티브화**
- **v2.1.234** 장기 백그라운드 목표 + 30분 체크인(`CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`으로 해제), 복구 불가 에러 시 goal 자동 해제
- **v2.1.236** 체크인 **백오프 30분 → 1시간 → 2시간** (v2.1.239에 재기술)

⇒ [[../03-patterns/loop-engineering]]이 담론 단계에서 **제품 기능**으로 내려왔다. 백오프가 기본이라는 점은 [[../04-anti-patterns/hook-noise]]와 같은 계열의 설계(반복 알림의 학습 효과 0)다.

## 8. 스킬 공급망 보안 — 코퍼스에 없던 카테고리

- **v2.1.228** claude.ai 동기화 스킬 하드닝: 로컬 커맨드·MCP prompt를 **shadow하지 못하고**, description이 **sanitize·labeled**되며, 로컬에서 본문의 `!` 명령 실행과 `@` 파일 확장이 **차단**됨
- **v2.1.224** plugin marketplace `archive` 소스(**SHA-256 pinning**) / **v2.1.229** `command` 소스 / **v2.1.238–239** `headersHelper`

⇒ 스킬을 외부에서 받아 쓰는 순간 **공급망 문제가 된다.** 스킬 신설·배포 결정 트리에 이 축이 없었다.

## 9. 스킬 frontmatter 신규 키

**v2.1.218** — `context: fork` 스킬은 **기본 백그라운드 실행**, `background: false`로 opt-out. frontmatter 불리언에 `yes`/`no`/`on`/`off`/`1`/`0`(대소문자 무관) 허용.
([[../02-components/skills]]에 없는 필드. 공식 문법은 스킬 레퍼런스 미열람 — **확인 필요**)

## 10. 모델·기타

- **v2.1.219** `claude-opus-5`가 기본 Opus, 1M 컨텍스트, fast mode $10/$50. 같은 릴리스에서 Opus 4.7을 fast mode에서 제거
- **v2.1.236** `ANTHROPIC_DEFAULT_MODEL` — `/model` 선택이 우선하며 재시작 후에도 유지(`ANTHROPIC_MODEL`과 다름)
- **v2.1.237** 내장 `Concise` output style

---

## 미확인 / 후속
- **버전-항목 매핑 재대조** — 수집 단계 요약 모델이 명백한 오귀속을 냈다(같은 항목이 두 버전에 중복 기재 등). 검증자가 8건을 정정했으나 전수 대조는 아니다
- **로컬 설치본이 v2.1.220** 이라 v2.1.221 이상(fork 서브에이전트, `context: fork` 스킬, cross-session `@`멘션, self-hosted-runner)은 **문서상 존재 확인일 뿐 동작 확인이 아니다**
- `DirectoryAdded` payload 스키마 · `context: fork`/`background` 공식 문법 · **subagent fork의 컨텍스트 상속 범위** — 전부 레퍼런스 페이지 미열람
- 6월 "중첩 5단계"와 7월 "depth 1→3"의 계보 불일치
- 경쟁사 공식 문서는 이 런에서 조사하지 않음 → [[../05-decision-trees/harness-component-stress-test]]에 일부

## 관련 자료
- [[2026-06-claude-code-updates]] — 직전 다이제스트. 중첩 캡·컨텍스트 항목이 이 문서로 갱신됨
- [[../02-components/subagents]] — fork형 등장으로 전제 재검토 필요
- [[../04-anti-patterns/vendor-narrative-provenance]] — "말과 코드의 불일치" 프레임이 여기 §2 근거로 기각된 경위
- [[../03-patterns/loop-engineering]] — `/goal`이 네이티브화한 대상

## 출처
- https://code.claude.com/docs/en/changelog
- work-history 2026-08-25.md
