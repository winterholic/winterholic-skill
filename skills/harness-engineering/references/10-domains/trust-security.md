---
name: trust-security
topic: 최소 권한·승인 경계·sandbox·자격 증명 수명·비밀 처리·도구 신뢰·신뢰 불가 콘텐츠·prompt injection 방어 설계·스킬과 플러그인 공급망을 다루는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: R6-07·R6-32·R6-33·R6-34·R6-35·R6-36·R6-37·R6-38, R2:B3·B4·D17·D18, R3:C7·X10·X11·X12, R4:C-25·C-26, R5-09, Rethinking Claude Code best practices (evidence/harness-engineering-20261227/research/, 99-sources)
tags: [security, least-privilege, sandbox, prompt-injection, lethal-trifecta, rule-of-two, supply-chain, cross-runtime-hooks, credentials]
status: active
verification_note: 사실은 R2·R3·R4·R6 연구 파일과 V-R2·V-R3 독립 검증에서 가져왔다. V-R3 의 X11 부분 정정(Grok Build 의 trust step 문구는 네이티브 hook 비교표 문구이고 Claude hook 에 그대로 적용되는지는 추론)을 반영했다. 스킬 공급망 수치(R6-36·R6-37)는 초록 수준 확인이다. deny rule 문구는 99-sources 스냅샷으로 재확인했다.
revision_note: 2026-12-27 감사 반영: 원칙 4의 14%·89% 주어를 '사람 검토자 14%, auto mode 89%'로 바로잡았다. 결정 규칙에 로컬 vs 호스팅 스킬(공개 범위) 분기를 추가해 [[skills-api-hosted]]를 연결했다.
---

# 신뢰와 보안

## 핵심 한 줄
보안은 탐지가 아니라 능력 조합을 제한하는 설계다. 신뢰 불가 입력, 민감 데이터, 외부 행동을 한 세션에 동시에 주지 않고, 되돌릴 수 없는 일은 산문이 아니라 deny rule·sandbox·hook 으로 막는다. 자율 실행을 넓혀도 권한은 넓히지 않는다.

## 언제 이 hub 를 여나
- "auto mode 로 돌려도 안전한가, 무엇을 deny 로 막아야 하나"
- "웹 페이지·이슈·메일을 읽는 에이전트가 prompt injection 에 당하지 않게 하려면"
- "남이 만든 스킬·플러그인을 설치해도 되나"
- "Cursor(Grok Build)나 Codex 가 내 `.claude` 설정을 읽는다는데 괜찮나"
- "비밀 키가 transcript 나 로그에 남지 않게 하려면"

## 핵심 원칙
1. **세 능력의 동시 결합을 피한다.** lethal trifecta 는 사설 데이터 접근, 신뢰 불가 콘텐츠 노출, 외부 통신이 한 에이전트에 모이는 조합이다. 탐지율 95%도 "failing grade"라는 것이 요지다 [R6-32, 전문가 블로그]. Meta 의 Agents Rule of Two 는 이를 운영 규칙으로 바꿔 한 세션에 [A] 신뢰 불가 입력, [B] 민감 시스템·사설 데이터, [C] 상태 변경·외부 통신 중 최대 두 개만 허용하고, 셋이 다 필요하면 자율 운영을 하지 말고 감독하라고 한다 [R6-33].
2. **prompt injection 은 설계로 막는다.** CaMeL 은 신뢰된 질의에서 제어·데이터 흐름을 먼저 뽑아 신뢰 불가 데이터가 흐름을 바꾸지 못하게 하고 capability 로 유출을 막는다. AgentDojo 에서 증명 가능한 보안 하에 77%를 풀어 무방어 84% 대비 유틸리티 7%p 를 잃었다 [R6-34, preprint, 벤치 한정]. 설계 패턴 6종(Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization)의 공통 원칙은 "신뢰 불가 입력을 받은 뒤에는 그 입력이 결과 있는 행동을 촉발할 수 없게 제약한다"이다 [R6-35].
3. **되돌릴 수 없는 일은 구조로 막는다.** 판정 질문은 "if Claude gets this wrong once, can you take it back?"이다. 잘못 쓴 코드는 되돌릴 수 있지만, 커밋하지 않은 변경을 버리거나 키를 읽어 transcript 에 남기는 일은 되돌릴 수 없다 [Claude Code 블로그 2026-12-16]. Claude Code 에서는 "if a tool call matches a deny rule, the classifier never even sees it" [같은 글]. 산문 규칙은 compaction 뒤 요약에 남아 있어도 위반이 전체 컨텍스트 대비 2.6배였다 [R4:C-25, preprint]. 진짜 금지는 권한·hook 으로 둔다. 배치 기준은 [[enforcement-placement-and-promotion]].
4. **자율을 넓혀도 권한과 승인 경계는 유지한다.** Fable 5.2 가이드는 자율 작업을 막는 정지 조건은 줄이되 위험하거나 되돌릴 수 없는 행동 앞의 확인은 남기라고 한다 [R2:B3·B4]. 위험 명령을 인위로 심은 실험에서 사람 검토자는 약 14%를 잡았고 Claude Code auto mode 는 89%를 차단했다(1,053명). 인위 심기 실험이라 실제 빈도는 아니다 [R2:D17]. 승인 피로를 줄이는 장치이지 권한 확대의 근거가 아니다. Stripe 는 프로덕션과 인터넷에서 격리된 devbox 를 써서 사람 권한 확인 없이 실행한다 [R5-09]. 승인을 빼려면 격리로 대체한다.
5. **sandbox 와 최소 권한은 런타임마다 표면이 다르다.** Claude Code 는 `sandbox.filesystem.ask`, `sandbox.network.allowLocalPorts`, MCP 도구 단일 파라미터 deny 규칙 같은 설정을 계속 늘리고 있다 [R2:D18]. Grok Build(구 Cursor)는 `sandbox.json` 의 workspace_readwrite·workspace_readonly·insecure_none 과 약화 불가 정책을 둔다 [R3:X12]. 값과 버전은 [[claude-code]], [[other-runtimes]], [[capability-matrix]] 가 정본이다.
6. **교차 런타임 로더가 의도치 않은 실행 경로를 만든다.** Grok Build 는 Claude Code hooks 를 `.claude/settings.local.json`, `.claude/settings.json`, `~/.claude/settings.json` 에서 기본으로 읽고(설정 기본 on), 모든 출처의 일치 hook 을 실행한다 [R3:X11]. `.claude/skills`·`~/.claude/skills`·`.claude/agents` 도 읽는다 [R3:X10]. 이 문서의 비교표에 "Run without a separate trust step" 문구가 있지만 네이티브 `.cursor/hooks.json` 프로젝트 hook 에 대한 것이고, 같은 문서는 "Require the workspace to be trusted to run"이라고도 쓴다. Claude hook 이 trust step 없이 돈다는 것은 추론이다 [V-R3 정정]. 확실한 위험은 다른 런타임의 다른 도구 이름·페이로드로 Claude 용 hook 이 실행되거나 이중 실행되는 것이다. Codex hooks 도 기본 활성이며 비관리 hook 은 검토·신뢰 절차를 거친다 [R3:C7].
7. **스킬·플러그인 설치는 코드 실행 신뢰 결정이다.** 마켓플레이스 2곳의 스킬 31,132개 분석에서 26.1%에 취약 패턴이 있었고, 스크립트를 동봉한 스킬은 취약 확률 OR 2.12 였다 [R6-36, preprint, 초록 수준, 탐지기 정밀도 86.7%·재현율 82.5%라 비율 자체에 오차]. 98,380개에서 악성 스킬 157개가 확정됐다 [R6-37, USENIX Security 2026 채택 표기, 초록 수준]. `claude plugin eval` 이 통과해도 "a suite that passes says nothing about whether the plugin is safe"다 [R6-07]. 벤더 마케팅 수치(Snyk ToxicSkills)는 미열람이라 인용하지 않는다 [R6-38].
8. **자격 증명은 상태로 관리하고 비밀은 기록 경로에서 뺀다.** 인증을 파일 존재로 판정하면 만료를 놓친다 [[user-harness-failure-patterns-2026]]. 자격 상태(유효·만료 임박·만료·사람 조치 대기)를 명시한다. 관측을 위해 `OTEL_LOG_TOOL_DETAILS=1` 을 켜면 명령과 경로가 기록되므로 수집기 범위를 먼저 정한다 [[observability]]. compaction 요약자를 노린 주입 공격이 모든 모델을 뚫었다는 단독 저자 preprint 도 있다 [R4:C-26].

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 에이전트가 웹·메일·이슈 같은 신뢰 불가 입력을 읽음 | 같은 세션에서 외부 전송이나 민감 데이터 접근 중 하나를 뺀다(Rule of Two). 불가하면 감독 | [[tool-engineering]] |
| 되돌릴 수 없는 행동(비밀 읽기, 미커밋 변경 폐기, 배포, 외부 발송) | deny rule 이나 PreToolUse hook. 산문 금지만으로 두지 않는다 | [[enforcement-placement-and-promotion]] |
| 승인 프롬프트가 너무 잦음 | 격리(sandbox, devbox)로 대체할 수 있는지 먼저 본다. 권한 확대로 풀지 않는다 | [[environment-engineering]] |
| 외부 스킬·플러그인 설치 | 동봉 스크립트와 hook 을 읽고 출처를 확인한다. eval 통과를 안전 증명으로 보지 않는다 | [[harness-portability]] |
| 스킬을 로컬에 둘지 Skills API 로 워크스페이스에 올릴지 | 내부 절차·엔드포인트·계정 규칙이 든 스킬은 로컬에 둔다. 업로드한 스킬은 같은 워크스페이스의 모든 키가 읽는다 | [[skills-api-hosted]] |
| 여러 런타임이 같은 저장소를 씀 | 어느 런타임이 어떤 `.claude` 설정을 읽는지 확인하고, Claude 전용 hook 은 런타임 판별 후 종료하게 한다 | [[harness-portability]] |
| 자격 증명 만료가 잦음 | 자격 상태 머신, 만료 감지 시 자동 재시도 중단, 한 번만 알림 | [[reliability-recovery]] |

## 적용하지 말아야 할 조건
- 자율 실행 확대를 권한 확대나 승인 우회의 근거로 쓰지 않는다. 정지 조건을 줄이는 것과 권한 경계를 푸는 것은 다른 결정이다.
- 탐지기(분류기, LLM 감시자)를 유일한 방어로 두지 않는다. 탐지율 95%도 실패다 [R6-32].
- auto mode 실험 수치를 실제 위험 차단율로 인용하지 않는다 [R2:D17].
- 스킬 공급망 비율(26.1%)을 특정 마켓플레이스나 자기 스킬의 위험도로 옮기지 않는다. 표본과 탐지기 오차가 있다.
- 교차 런타임 hook 실행을 "trust step 없이 돈다"로 단정하지 않는다. 확인된 것은 기본 로드와 전원 실행이다 [V-R3].
- 모든 규칙을 hook 으로 올리지 않는다. 문서 삽입·정책 도구 채널은 전체 컨텍스트에서 위반이 0이었다 [R4:P9]. 과한 차단은 소음이 된다 [[hook-noise]].

## 측정 지표
- 한 세션에 결합된 능력 수(Rule of Two 위반 세션 비율)
- deny rule·hook 차단 건수와 오탐 비율
- 승인 요청 횟수와 승인 거부 비율
- 설치된 외부 스킬·플러그인 중 스크립트·hook 동봉 비율과 검토 완료 비율
- 자격 증명 만료부터 감지까지의 시간
- 로그·transcript 에서 비밀 패턴 검출 건수

## 관련 자료
- [[enforcement-placement-and-promotion]] — 규칙을 deny·hook·CI 로 옮기는 기준
- [[environment-engineering]] — sandbox 와 격리 환경
- [[harness-portability]] — 교차 로더와 공급망
- [[observability]] — 상세 로깅과 프라이버시
- [[reliability-recovery]] — 자격 증명 장애를 사람 개입 장애로 분류
- [[plugins]], [[hooks]] — 배포 단위와 결정론적 제어 계층
- [[pretooluse-fact-forcing-gate]] — 실행 전 게이트 패턴
- [[cross-harness-confusion-anti-patterns]] — 런타임 혼동과 침묵 실패

## 출처
- The lethal trifecta (2025-06-16): https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ (R6-32)
- Agents Rule of Two (2025-10-31): https://ai.meta.com/blog/practical-ai-agent-security/ (R6-33)
- Defeating Prompt Injections by Design (CaMeL), arXiv 2503.18813 (preprint, R6-34) · Design Patterns for Securing LLM Agents, arXiv 2506.08837 (preprint, R6-35)
- Agent Skills in the Wild, arXiv 2601.10338 (preprint, R6-36) · "Do Not Mention This to the User", arXiv 2602.06547 (R6-37)
- Test plugins with evals, Security 절: https://code.claude.com/docs/en/plugin-evals (R6-07)
- Rethinking Claude Code best practices (2026-12-16): https://claude.dev/blog/rethinking-claude-code-best-practices/ (스냅샷 [[rethinking-claude-code-best-practices-claude-dev-2026-12-27]], R2:D17·D18)
- Prompting Claude Fable 5.2 (R2:B3·B4)
- Grok Build Third party hooks, Hooks, Skills, sandbox.json: https://docs.grok.com/build/agents-window/ (R3:X10·X11·X12) · Codex Hooks: https://learn.chatgpt.com/docs/hooks.md (R3:C7)
- Do Agents Still Follow the Rules? (ARCBench), arXiv 2611.03223 · Governance Decay, arXiv 2606.22528 (preprint, R4:C-25·C-26)
- Stripe Minions (2026-02-09): https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents (R5-09)
