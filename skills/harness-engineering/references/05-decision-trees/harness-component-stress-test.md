---
name: harness-component-stress-test
topic: 하네스 부품을 뺄지 둘지 — "이 부품이 방어하던 가정이 아직 참인가"로 판정한다
category: 05-decision-trees
added: 2026-08-25
source: anthropic.com/engineering 2026-03-24 (판정 원칙) + Codex 공식 문서(이식 후보) + agents.md
last_verified: 2026-12-27
volatility: principle
tags: [decision-tree, scaffolding, permissions, subagents, 2026-08]
status: revised-2026-12-27
revision_note: 2026-12-27 개정. AGENTS.md 절의 "Codex·CLAUDE.md와 정반대인 nearest-wins" 서술을 정정했다(스펙은 nearest takes precedence, Codex 구현은 루트→CWD 누적 연결). 경량화·제거 절차의 정본을 harness-lightening-and-removal 로 옮기고 이 문서는 판정 원칙과 이식 후보의 근거 파일로 남겼다. 진입 조건에 모델 교체 시점을 추가했다.
verification_note: Codex 권한·서브에이전트 서술은 2026-08-25 기준이다. 2026-12-27 기준 Codex 문서는 learn.chatgpt.com 으로 이전됐고 approval_policy "untrusted"는 더 이상 지원되지 않는다(R3:C1·C11). 현재 기능의 정본은 09 런타임 프로파일이다.
---

# 하네스 부품 스트레스 테스트

## 핵심 한 줄
"하네스를 줄일까 늘릴까"는 잘못된 질문이다. 올바른 질문은 **"이 부품은 모델이 혼자 못하는 무엇을 가정하고 있으며, 그 가정이 아직 참인가"** 다.

> 근거 문장(Anthropic 공식): *"Every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing."*
> 배경과 채널별 조건절 차이는 [[../04-anti-patterns/vendor-narrative-provenance]]에 있다.
>
> **절차의 정본은 [[harness-lightening-and-removal]]이다** (2026-12-27). 이 문서는 판정 원칙과 근거, 다른 생태계의 이식 후보를 담는다. 언제 이 트리를 돌리나: 모델을 바꿀 때가 1순위 시점이다. Anthropic(2026-12-16 블로그)과 OpenAI(GPT-5.6·6.3 가이드) 모두 모델 전환 때 지시를 다시 보고, 한 묶음씩 빼서 같은 eval로 다시 재라고 한다.

---

## 결정 트리

```
이 부품을 뺄까?
│
├─ ① 이 부품이 막고 있던 실패모드를 한 문장으로 말할 수 있나?
│   └─ 말 못한다 → 애초에 근거 없이 넣은 것. 빼고 관찰한다.
│
├─ ② 그 실패모드가 지금 모델에서도 재현되나? (실제로 빼고 돌려본다)
│   ├─ 재현된다 → 유지. 모델 세대가 아니라 능력 경계의 문제다.
│   └─ 재현 안 된다 → ③으로
│
├─ ③ 그 부품의 비용이 남은 lift보다 큰가?
│   │   비용은 pass-rate가 아니라 「해결 태스크당 토큰」·「벽시계」·「실패 지문」으로 잰다
│   │   → [[../03-patterns/harness-cost-measurement]]
│   ├─ 크다 → 제거
│   └─ 작다 → 유지(비용이 싸면 굳이 뺄 이유가 없다)
│
└─ ⛔ 예외 — 아래는 위 판정과 무관하게 유지한다
    · 보안 · 컴플라이언스
    · 파괴적 명령 차단 (되돌릴 수 없는 조작)
    · 조직이 강제해야 하는 워크플로
```

**⛔ 예외 항목의 근거**: 되돌릴 수 없는 조작은 **교훈 문장이 아니라 장치로 막아야 한다.** 벤더 자신도 "6개월마다 다 지워보라"고 말할 때 이 세 가지는 제외했다.

## 판정 시 흔한 오독 3가지

1. **조건부 권고를 무조건 권고로 읽기** — "모델이 좋아지면 덜 처방적이어도 된다"는 문장의 전제는 **모델 세대**다. 같은 문서가 다른 곳에서 planner·evaluator는 유지하라고 말한다.
2. **과잉 제약 제거 ≠ 컴포넌트 제거** — 벤더 권고의 실제 내용은 대개 전자다. *"Avoid making them overconstrained, except in highly important areas."*
3. **날짜 없는 인용** — 2025년 문장과 2026년 문장이 정반대 방향을 가리킨다. 인용에 반드시 날짜와 대상 모델 세대를 붙인다.

---

## 이식 후보 — 다른 생태계가 다르게 푼 것

### ★ 권한 평면의 generator-evaluator 분리 (Codex `approvals_reviewer = "auto_review"`)

샌드박스 이탈·차단된 네트워크 요청·권한 프롬프트·부작용 있는 툴 호출을 **사람에게 띄우는 대신 리뷰어 에이전트가 위험도로 판정**한다.
- low / medium → 정책대로 진행
- high → 충분한 사전 인가가 있고 deny 룰이 없을 때만
- **critical → 무조건 거부**

⇒ [[../03-patterns/generator-evaluator-separation]]은 **산출물** 평면에 적용된 것이다. 이건 같은 발상을 **권한** 평면에 적용한 것이라 이름표 바꾸기가 아니다.
미확인: 리뷰어가 어떤 모델로 돌고 위험도 기준을 사용자가 커스터마이즈할 수 있는지 — **이식 설계에 직접 필요한 정보인데 확인 못 했다.**

### 샌드박스와 승인을 직교 2축으로 분리 (Codex)
- `sandbox_mode` = `read-only`(비 VCS 폴더 기본) | `workspace-write`(VCS 폴더 기본) | `danger-full-access`
- `approval_policy` = `on-request` | `never` | `untrusted` | **`granular`**(샌드박스 승인·실행 규칙·MCP 프롬프트·권한 요청·스킬 스크립트를 **카테고리별로** 제어)

네트워크 매칭 시맨틱이 명문화돼 있다 — exact host는 자기 자신만, `*.example.com`은 서브도메인만(apex 제외), `**.example.com`은 apex+서브도메인, **`deny`가 항상 `allow`를 이김**, `allow_local_binding=false` 기본으로 loopback·사설 IP 차단.
⇒ 툴 이름 기반 allow/ask/deny 리스트만 있는 하네스와 비교되는 지점: **"무엇을 못 하게 하는가"를 OS 샌드박스 축과 대화 승인 축으로 쪼갰다.**
(Linux 샌드박스는 **0.115부터 bwrap+seccomp**. "Landlock+bubblewrap"은 구버전 서술이다.)

### 서브에이전트에 권한·추론예산까지 선언 (Codex)
`~/.codex/agents/` · `.codex/agents/`의 TOML. 필수 3필드(`name`/`description`/`developer_instructions`) + 선택 필드로 **부모보다 좁은 `sandbox_mode`**, **서브에이전트별 `mcp_servers` 스코프**, `model` + `model_reasoning_effort`(low~ultra).
⇒ "서브에이전트 = 컨텍스트 격리"에 더해 **권한 격리·툴 표면 격리·추론예산 격리**를 같은 선언에 묶는다.
반환 계약도 명시적이다 — **raw 중간출력이 아니라 요약만 부모로 반환하고, 부모는 전원 완료까지 대기해 통합**(fan-in 동기). 공식 문서는 병렬 탐색과 컨텍스트 오염 방지를 **함께** 이유로 든다(둘 중 하나가 아니다).

### AGENTS.md — 같은 문제를 다르게 푼 사례
Linux Foundation 산하 Agentic AI Foundation이 스튜어드십, OpenAI Codex·Amp·Jules·Cursor·Factory 협업 규격. 필수 필드 없는 순수 마크다운.
**스펙의 우선순위는 nearest**: *"The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything."* 스펙은 어느 쪽이 우선인지만 말하고 누적 로드인지 단일 로드인지는 정하지 않는다.
**(2026-12-27 정정) 구현은 런타임마다 다르다.** Codex는 루트에서 CWD까지 디렉터리당 1개씩 이어붙이고 가까운 파일이 뒤에 와서 앞의 지시를 덮는다(32 KiB 상한) [공식 문서 · learn.chatgpt.com agents-md, R3:C2, V-R3]. 따라서 "CLAUDE.md 누적 로드와 정반대"라는 이전 서술은 틀렸다. Codex와 Claude Code는 둘 다 누적이고, 단일 nearest 적용으로 읽히는 표현은 스펙과 Copilot 문서 쪽이다(R3:X13). 런타임별 비교는 [[cross-harness-portability-and-steering]]의 상시 지침 행.

> ⚠️ **규격 채택 선언과 런타임 동작은 다르다.** 6만+ 저장소 채택·28+ 도구 지원이라고 표기되지만, 각 도구가 nearest-wins까지 구현하는지는 규격이 보증하지 않는다. 실제로 GitHub CLI 팀이 자기 레포 루트의 AGENTS.md가 읽히지 않는다고 이슈(cli/cli#14075, 2026-08-05)를 스스로 냈다. **"파일을 뒀다"와 "로드됐다"를 구분할 관측 수단이 없다는 것이 현장의 실제 실패 지점이다.**

## 관련 자료
- [[../04-anti-patterns/vendor-narrative-provenance]] — 판정 원칙의 출처와 오독 방지
- [[../03-patterns/harness-cost-measurement]] — ③단계에서 무엇을 재는가
- [[../03-patterns/generator-evaluator-separation]] — 권한 평면 이식의 원본
- [[harness-lightening-and-removal]] — 경량화·제거 절차의 정본
- [[skill-vs-hook-vs-claude-md]] · [[enforcement-placement-and-promotion]] — 부품을 **넣을** 때의 결정 트리(이 문서는 **뺄** 때)
- [[../01-fundamentals/2026-07-08-claude-code-updates]] — Todo 툴 제거가 이 트리의 실사례

## 출처
- https://www.anthropic.com/engineering/harness-design-long-running-apps (판정 원칙 verbatim)
- https://learn.chatgpt.com/docs/agent-approvals-security (본문 fetch)
- https://learn.chatgpt.com/docs/agent-configuration/subagents (본문 fetch)
- https://agents.md (본문 fetch, 2026-08-25 조회)
- https://learn.chatgpt.com/docs/agent-configuration/agents-md.md (Codex 누적 연결, 2026-12-27 원문 대조 V-R3)
- https://github.com/cli/cli/issues/14075
- work-history 2026-08-25.md
