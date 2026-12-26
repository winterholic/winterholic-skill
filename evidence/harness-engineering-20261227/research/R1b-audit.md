# R1b — Repository Audit B (04·05·06·07·99 references + SKILL/INDEX 구조 + 연관 스킬 경계)

감사일 2026-12-27. 감사 기준 스냅샷: `he-nextgen-20261227` git HEAD `0ac191c`(= 설치본 2026-11-18 동기화). 감사 도중(04:21 KST) 다른 프로세스가 작업 트리의 SKILL.md를 67줄 줄이고 `03-patterns/` 에 4개 파일을 새로 만든 것을 관측했다. 이 문서의 SKILL.md 수치는 HEAD 기준(26,073B·305줄)이다. 스킬 파일은 수정하지 않았다.

## 요약(10줄 이내)

1. 대상 47개 파일(04 12·05 7·06 5·07 6·99 16·01/2026-trends 1)은 INDEX에서 전부 링크되고 깨진 markdown 링크는 0건이다. 하지만 본문 wikilink 중 실재하지 않는 대상 6종이 있고, 이미 존재하는 문서에 `(예정)` 표기가 남은 곳이 2곳 있다(C13).
2. 가장 큰 사실 오류: `skill-vs-hook-vs-claude-md`·`memory-vs-claude-md-vs-skill` 이 "CLAUDE.md 200줄 초과 시 truncate"라고 단정한다. 공식 memory 문서는 CLAUDE.md는 200줄 미만을 권장만 하고, 200줄/25KB에서 잘리는 것은 auto memory `MEMORY.md` 라고 적는다(C08).
3. hook 이벤트 수가 낡았다. 29개라고 적힌 곳이 hooks·hook-noise·skill-vs-hook·INDEX 4축 등 여러 군데인데, 현재 공식 페이지는 35개를 나열한다(C01).
4. description 길이 한도가 런타임별로 갈린다. 플랫폼 API 스펙은 1,024자이고, Claude Code 목록 표시는 description+when_to_use 합산 1,536자 상한(설정 가능)과 컨텍스트 1% 예산이다. `description-bloat` 은 1,024자만 다룬다(C03·C04).
5. `stop-hook-promotion-criteria` 의 A급 4주·FP<20%·2주 재평가는 외부 근거가 없는 내부 운영 기준이다. 사례 표는 2026-05-26 시점에 멈춰 있다. 공식 skills 문서에 "매번 지켜져야 하는 규칙은 hook으로" 라는 승격 기준이 생겨, 해당 파일의 "공식 기준 없음" 서술과 충돌한다(C05·C11).
6. HEAD SKILL.md의 지식 본문 4절(strategic-compact·context-budget·gateguard·living-docs, 합계 7,394B로 본문의 28%)은 CHANGELOG에 출처 기록이 없다(C14). description 915자는 한도 안이지만 본문 "793자" 서술은 낡았다. 날짜가 지난 트리거 2개와, 다른 스킬과 겹치는 트리거 4개가 있다(C12·C16·C17).
7. `2026-trends` 의 대응 액션 표는 이후 코퍼스(서브에이전트 세금, 도구 정의 비용, 벤더 서사 분리)와 충돌한다. 역사보존과 신규 대체가 맞다(C19).
8. 연관 스킬 20개 중 HE를 명시적으로 위임 대상으로 적은 스킬은 6개(skill-creator·skills-estimate·agentic-architecture·multi-skill-adaptor·prompt-caching-strategy·continuous-learning-v2)다. weekly-review·work-history 스킬은 미발견, caveman은 등록 스킬이 아닌 sub-skill, update-config는 파일 없는 내장 스킬이다(C18).

## Claim 표

| ID | 주장 | 근거유형 | 출처 제목+URL | 발표일 | 확인일 | 적용 모델·버전 | 적용 런타임·버전 | 확인범위 | 신뢰도 | 한계 | 적용할 reference/결정 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | Claude Code hooks 공식 페이지 lifecycle 표는 35개 이벤트를 나열한다(Setup·UserPromptExpansion·PreSkillShellCommand·PermissionDenied·PostToolBatch·MessageDisplay·TaskCreated·TaskCompleted·StopFailure·Interrupt·TeammateIdle·InstructionsLoaded·ConfigChange·CwdChanged·DirectoryAdded·FileChanged·Worktree*·PostCompact·Pre/PostModelSwitch·Elicitation* 포함) | Official Doc | Hooks reference, https://code.claude.com/docs/en/hooks | 미표기 | 2026-12-27 | 무관 | Claude Code CLI(버전 미표기) | docs-page(0~200k자 중 앞 100k에서 표 추출, 나머지 미독) | H | WebFetch 요약 모델 경유 목록. 버전별 도입 시점 미확인 | hooks.md, hook-noise, skill-vs-hook-vs-claude-md, 99-sources/hook-events-…-2026-05-26, INDEX 4축의 "29개" 부분개정 |
| C02 | Stop은 차단 가능(exit 2 또는 `decision:"block"`+reason이면 Claude가 계속 작업). Stop/SubagentStop은 `hookSpecificOutput.additionalContext` 도 받는다 | Official Doc | 같은 페이지 | 미표기 | 2026-12-27 | 무관 | Claude Code CLI | docs-page(부분). `stop_hook_active` 정의 절은 읽지 못함 | H | stop_hook_active 의미 미확인 | stop-hook-promotion-criteria 승격 절차에 비차단 additionalContext 경로 추가 검토 |
| C03 | Claude Code 스킬 목록: 항목당 description+when_to_use 합산 1,536자에서 잘림(`skillListingMaxDescChars` 로 변경 가능). 목록 예산은 컨텍스트 윈도우의 1%(`skillListingBudgetFraction`, `SLASH_COMMAND_TOOL_CHAR_BUDGET`). 예산을 넘으면 덜 쓰는 스킬의 description부터 뺀다. `/doctor` 가 목록 비용을 추정하고 `skillOverrides` 의 "name-only" 지정 가능 | Official Doc | Extend Claude with skills, https://code.claude.com/docs/en/skills | 미표기 | 2026-12-27 | 무관(윈도우 크기에 비례) | Claude Code CLI. `/context` Skills 행 보정 v2.1.196+ | docs-page(전문 2회 분할 읽기) | H | 설정 도입 버전 일부 미표기 | description-bloat, skill-description-tuning 부분개정. SKILL.md "비용 근거" 절 재작성 |
| C04 | 플랫폼 Agent Skills 스펙: description 최대 1,024자, name 64자, 메타데이터는 스킬당 약 100토큰 | Official Doc | Agent Skills overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | 미표기 | 2026-12-27 | 지원 모델 목록에 Opus 5.x·Sonnet 5.x·Fable 5.x·4.x 포함 | Claude API/claude.ai/Managed Agents | docs-page(전문) | H | Claude Code 목록 상한(C03)과 다른 표면의 규칙 | description-bloat: 표면별 한도 분리 표기 |
| C05 | 공식 skills 문서의 트러블슈팅: "매번 지켜져야 하는데 Claude가 건너뛴 규칙"은 hook으로 옮기라고 권한다. 판단이 필요한 지침은 과제 전체에 걸리게 다시 쓰고, compaction 뒤에는 스킬을 다시 호출하라고 한다 | Official Doc | 같은 skills 페이지 "Claude stops following a skill" | 미표기 | 2026-12-27 | 무관 | Claude Code CLI | docs-page | H | 정량 기준(기간·FP)은 없음 | stop-hook-promotion-criteria: "공식 승격 기준 없음" verification_note 정정, 질적 기준으로 인용 |
| C06 | compaction 뒤 호출된 스킬은 각각 앞 5,000토큰, 합계 25,000토큰까지 재첨부 | Official Doc | 같은 skills 페이지 | 미표기 | 2026-12-27 | 무관 | Claude Code CLI | docs-page | H | 기존 2026-11-claude-code-updates와 일치(신규 아님) | 유지. SKILL.md 중요 지침은 상단 배치 근거 |
| C07 | 스킬 트리거 정확도 측정 경로: plugin 스킬은 `tool_used: Skill` grader로 `claude plugin eval` 실행. skill-creator의 description tuning은 should-trigger/should-not-trigger 프롬프트로 적중률을 잰다. `claude plugin validate` 는 v2.1.233+ 필요 | Official Doc | 같은 skills 페이지 | 미표기 | 2026-12-27 | 무관 | Claude Code CLI ≥2.1.233(validate) | docs-page | H | 개인 스킬(비 plugin)에 plugin eval 적용 가능성 미확인 | stop-hook FP 측정·description 트리거 평가를 내부 감각 대신 eval로. skill-creator 위임 경계 |
| C08 | CLAUDE.md는 파일당 200줄 미만을 권장할 뿐 잘림을 명시하지 않고 4 MiB 초과 파일은 건너뛴다. 세션 시작 시 앞 200줄 또는 25KB만 로드되는 것은 auto memory `MEMORY.md` 다 | Official Doc | How Claude remembers your project, https://code.claude.com/docs/en/memory | 미표기 | 2026-12-27 | 무관 | Claude Code CLI | docs-page(grep 대조) | H | — | skill-vs-hook-vs-claude-md L35·L61, memory-vs-claude-md-vs-skill L92 정정. memory-overuse "50~150줄" 근거를 공식 200줄/25KB와 대조 |
| C09 | 지시가 서로 모순되면 Claude가 임의로 하나를 고를 수 있다. user 규칙과 project 규칙은 서로를 덮어쓰지 않는다. CLAUDE.md는 system prompt가 아니라 그 뒤의 user message로 전달된다 | Official Doc | 같은 memory 페이지 | 미표기 | 2026-12-27 | 무관 | Claude Code CLI | docs-page | H | — | 기존 "충돌 시 임의 선택" 서술 유지(확증) |
| C10 | `/doctor prompt-audit` 은 낡은 지시, 존재하지 않는 파일·명령 참조, 파일 간 모순을 찾아 수정안을 보고하고, 사용자가 요청하기 전에는 아무것도 고치지 않는다 | Official Doc | 같은 memory 페이지 | 미표기 | 2026-12-27 | "older models용 지시" 탐지 언급 | Claude Code CLI(도입 버전 미확인) | docs-page | H | 도입 버전·정확도 미확인 | instruction-file-decay에 공식 도구로 추가. config-gc와의 경계 |
| C11 | stop-hook-promotion-criteria의 정량 기준(4주 운영·skills-estimate 85+·FP<20%·1주 dry-run·2주 재평가)은 외부 근거가 없다. 사례 표는 "현재 1주차(2026-05-26)"에서 갱신되지 않았다 | Internal | references/05-decision-trees/stop-hook-promotion-criteria.md 본문·frontmatter | 2026-05-26 | 2026-12-27 | — | 사용자 하네스 | full | H(내부 기준이라는 사실) | 기준값의 타당성은 미측정 | 판정: 부분개정. 정량값을 "내부 경험 기본값(조정 가능)"으로 표기 + C05 공식 질적 기준 + C07 측정 경로 |
| C12 | HE description은 915자(1,024·1,536 이하). SKILL.md "진입 경로" 절의 "793자, 22개 스킬 중앙값 876자"는 2026-08-26 값으로 낡았다 | Internal | SKILL.md frontmatter를 python으로 계측 | — | 2026-12-27 | — | Claude Code | full | H | 다른 스킬 중앙값 재계측 안 함 | SKILL.md 진입 경로 절을 CHANGELOG/case-study로 이동 |
| C13 | INDEX: orphan 0, 깨진 markdown 링크 0. 대상 파일 본문의 wikilink 중 실재하지 않는 대상은 learning-loop-diagnosis(3곳)·memory-curation·plugin-marketplace·skills-estimate-methodology·trigger-category-pattern·function-calling-prompt-design 6종이다. 이미 존재하는 hook-noise·skill-description-tuning에 `(예정)` 표기가 남았다. `[[components/…]]` 형식 오경로 4건(description-bloat·hook-noise·memory-overuse) | Internal | grep/find 결과 | — | 2026-12-27 | — | — | full | H | wikilink 해석은 basename 기준 | 링크 정리(부분개정 공통 작업). function-calling-prompt-design은 function-calling-tool-design으로 교체 |
| C14 | HEAD SKILL.md 4절(strategic-compact 1,555B·context-budget 1,781B·gateguard 1,875B·living-docs 2,183B)은 CHANGELOG·INDEX에 기록이 없다. prompt-caching-strategy SKILL.md L124가 "context-budget 보강 아이디어(harness-engineering 패치)"를 언급하므로 이식 계열에서 들어왔을 가능성이 있다 | Internal / Hypothesis | git HEAD SKILL.md, CHANGELOG grep 0건, ~/.claude/skills/prompt-caching-strategy/SKILL.md | — | 2026-12-27 | — | — | full | M(유래는 가설) | 원 출처 미발견. "실험 검증됐다"(gateguard) 근거 미발견 | 4절 → 03-patterns 개별 reference(status partial) + INDEX 등재 |
| C15 | 감사 중 작업 트리에서 SKILL.md −67줄, `03-patterns/{context-budget-live-vs-audit, living-docs-governance, pretooluse-fact-forcing-gate, strategic-compaction-phase-boundaries}.md` 신규(04:21)를 관측했다. INDEX·CHANGELOG에는 아직 등재되지 않았다 | Internal | git status/diff | — | 2026-12-27 | — | — | full | H | 다른 에이전트가 진행 중인 작업이라 최종 상태 아님 | 통합 단계에서 INDEX 등재 누락 여부 재검사 |
| C16 | HE description 트리거 문구 4개가 다른 스킬의 담당과 겹친다. "prompt 캐시 어떻게 보존"(prompt-caching-strategy), "subagent 위임 기준"(agent-delegation), "skill description 트리거 잘 안 됨"·"이 description 길이 괜찮나"(skill-creator의 '트리거가 안 걸려'·'description 다듬어'), "메모리 너무 많아 정리"(config-gc의 '하네스 다이어트') | Internal | 각 SKILL.md description 대조 | — | 2026-12-27 | — | Claude Code | full(description만) | M | 실제 오발동률은 미측정(C07 eval 필요) | description 개정 시 겹치는 문구 제거 또는 "메타 판단만" 한정어 |
| C17 | description의 "10월 19일 workflows 종료/이전"·"/migrate-workflows" 트리거와 SKILL.md 사용 순서 1단계의 10/19 날짜 분기는 오늘(12-27) 기준 이미 지났다 | Internal | SKILL.md L3·L21 | 2026-10-16 | 2026-12-27 | — | Antigravity | full | H | 10/19 이후 실제 동작은 미확인 | Antigravity 문서 재검증 전까지 날짜 분기를 reference로 내리고 description에서 제거 |
| C18 | 존재 확인: weekly-review 스킬 없음, work-history 스킬 없음(Stop hook 스크립트와 로그만 있음), caveman은 `~/.claude/sub-skills/caveman`·`~/.agents/skills/caveman` 에 있고 `~/.claude/skills` 미등록, update-config는 세션 내장 스킬(파일 없음). SKILL.md "본 스킬의 위치"의 weekly-review→HE 흐름은 존재하지 않는 스킬을 전제로 한다 | Internal | find·ls·settings.json hooks 목록 | — | 2026-12-27 | — | Claude Code | full | H | 다른 PC 상태 미확인 | SKILL.md "본 스킬의 위치" 개정. caveman-evolution은 역사보존 |
| C19 | 2026-trends 대응표의 "코드 작성과 리뷰를 다른 에이전트로 분리", "외부 서비스 통합은 MCP 서버로(직접 API X)", "Context Reset은 handoff로"는 이후 코퍼스와 충돌한다. 서브에이전트 세금과 fan-out이 벽시계로 더 빠르지 않았다는 결과(harness-cost-measurement), 도구 정의 비용(tool-definition-cost), Sonnet 5 1M으로 context anxiety가 구세대화됐다는 점(context-reset-vs-compaction verification_note), 벤더 서사 분리(vendor-narrative-provenance)가 그 근거다 | Internal(교차 대조) | references 내부 | 2026-05-26 | 2026-12-27 | Sonnet 4.5/Opus 4.5 시기 서술 | — | full | H | — | 판정: 역사보존 + 신규로대체(2026-12 시점 동향 문서) |
| C20 | INDEX L16은 "mcp 전제 3개 무효화"라고 적지만, CHANGELOG 2026-08-26 기록은 실제 무효화 대상이 transports 한 곳이었다고 정정했다 | Internal | INDEX.md L16, CHANGELOG 2026-08-26 | 2026-08-26 | 2026-12-27 | — | MCP spec 2026-07-28 | full | H | — | INDEX 문구 정정 |
| C21 | INDEX 서문은 "3축 정렬"이라고 하지만 실제로는 4축이고, SKILL.md 파일 구조 절은 "2축 책갈피"라고 적는다. SKILL.md 상위 서술 "references 55→72개"는 낡았다(HEAD 기준 실제 86개, 작업 트리 신규 4개 제외) | Internal | INDEX.md L3, SKILL.md L234·L292, find 집계 | — | 2026-12-27 | — | — | full | H | — | 구조 서술 정합화 |
| C22 | skills-estimate 점수(caveman 91.4, verification 89, systematic 87, handoff 88.9)는 2026-05 루브릭 기준의 내부 수치이고 이후 재채점 기록이 없다. 연관 스킬 SKILL.md 크기는 2026-05 이후 크게 바뀌었다(예: ~/.claude handoff 71,547B, verification 11,556B) | Internal | 06-case-studies 4건, wc -c | 2026-05-26 | 2026-12-27 | — | — | full | M | 재채점하지 않음 | 06 case-study 4건 역사보존(점수 시점 명기) |

## 파일별 감사 표 (a)

척도. Freshness: F=현행 / A=노화(일부 수치·사례 낡음) / S=낡음. Accuracy: H/M/L(이번 대조 결과), ?=미대조. Gen(일반화): G=일반 / U=사용자 셋업 특화 / M=혼합. Rel·Act: H/M/L. Redundancy: 겹치는 파일. Disc=INDEX 등장 횟수/SKILL.md 등장 횟수(basename grep). Evidence: O=공식, P=논문(대부분 preprint), C=커뮤니티, I=내부. RT=런타임 종속(CC=Claude Code, AG=Antigravity, CX=Codex, API, -=없음). Model=모델 종속.

### 04-anti-patterns

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| benchmark-score-credulity | 15,796 | F | H | G | H | 99-sources/benchmark-integrity와 짝 | 3/0 | H | P+O | - | 일부(벤더 각주) | 유지 | 08-26 본문 정독으로 정정 완료. 판별 기준·인용 금지 목록이 실행 가능 |
| cross-harness-confusion-anti-patterns | 16,507 | A | ? | M | M | cross-harness-portability와 부분 | 2/1 | H | O+I | AG·CX·CC | 아니오 | 외부검증필요 | ⑤ 10/19 workflows 종료 날짜 경계가 지남. 작업 트리에서 다른 프로세스가 수정 중(C15) |
| description-bloat | 3,326 | A | M | G | H | skill-description-tuning | 1/0 | M | O+I | CC/API | 아니오 | 부분개정 | 1,024자만 있고 CC 1,536자 상한·1% 예산·least-invoked 드롭 누락(C03·C04). `[[components/skills]]` 오경로 |
| fake-multi-agent-verification | 6,195 | A | M | G | H | silent-source-substitution 계열 | 1/0 | H | C(GitHub issue) | CC | 아니오 | 외부검증필요 | #59968 no-op 동작이 현행 버전에서도 재현되는지 미확인. 이번 세션 설정에서는 서브에이전트가 서브에이전트를 띄울 수 있어 전제가 바뀌었을 수 있음(확인 필요) |
| hook-noise | 3,406 | A | M | G | H | stop-hook-promotion | 3/0 | M | I+C | CC | 아니오 | 부분개정 | "29개" 낡음(C01). 비차단 `additionalContext`·PostToolBatch 등 소음 줄이는 신규 수단 미반영. 오경로 링크 |
| instruction-file-decay | 8,448 | F | M | G | H | rule-over-enforcement(축 다름) | 2/0 | M | C+O | CC/AGENTS.md | 일부 | 부분개정 | 공식 `/doctor prompt-audit`(C10) 추가 가치 큼. 커뮤니티 일화 비중 높음 |
| loop-and-a-dream | 3,025 | A | L | G | L | 03-patterns/loop-engineering, loop-design-check 스킬 | 1/0 | L | I | - | 아니오 | 통합 | 표현 출처 미확인(파일 스스로 명시). loop-engineering과 loop-design-check가 상위 대체 |
| memory-overuse | 3,545 | A | M | U | M | memory-vs-claude-md-vs-skill | 1/0 | M | I+C | CC | 아니오 | 부분개정 | "MEMORY.md 50~150줄"은 내부 관행. 공식은 200줄/25KB 로드 한도와 초과 시 재작성 리마인드(C08) |
| product-layer-silent-regression | 4,661 | F | H | G | H | vendor-narrative | 2/0 | H | O+C | CC | 예(4.6/4.7) | 유지 | 원문 확인·3rd-party 분리 완료. 진단 순서가 실행 가능 |
| rule-over-enforcement | 3,948 | F | M | G | H | iron-laws-pattern | 1/0 | M | I+O | - | 일부(Fable 5 과잉명세와 정합) | 유지 | 원칙 문서. fable-5-harness-implications와 cross-link만 보강 |
| silent-source-substitution | 5,905 | A | H | G | H | fake-multi-agent | 2/0 | H | I(자체 관측) | CC 도구 | 아니오 | 유지 | probe-first 처방은 유효. 도달가능성 표(Reddit 등)는 시점 의존이라 날짜 명기 필요 |
| vendor-narrative-provenance | 11,229 | F | H | G | H | harness-component-stress-test | 2/0 | H | O+C | - | 예(Claude 5 세대) | 유지 | verbatim 확인 완료. "따랐더니 나빴다" 반증 미확보 표기가 정직 |

### 05-decision-trees

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cross-harness-portability-and-steering | 17,697 | A | ? | M | M | cross-harness-confusion, multi-skill-adaptor 스킬 | 2/1 | H | O+I | AG·CX·CC | 아니오 | 외부검증필요 | Antigravity 10/19 이후 상태 미재검증. 작업 트리에서 수정 중(C15) |
| harness-component-stress-test | 7,432 | F | H | G | H | vendor-narrative | 1/0 | H | O | CC·CX | 예(모델 능력 가정) | 유지 | "빼는 결정" 유일 트리. 고신호 |
| mcp-vs-skill | 3,680 | A | M | G | H | tool-definition-cost, skills-api-hosted | 2/1 | M | O | CC/MCP | 아니오 | 부분개정 | MCP Skills 확장(SEP-2640), stateless 스펙, 도구 정의 비용 축 미반영. `[[plugin-marketplace]]` 미존재 |
| memory-vs-claude-md-vs-skill | 5,033 | S | L | U | H | skill-vs-hook, steering-mechanisms-official | 2/0 | M | I+O | CC | 아니오 | 전면개정 | "200줄 초과 truncate" 오류(C08). 4-type 분류는 공식 미확인. rules(path-scoped) 축 없음. 미존재 링크 2개 |
| skill-vs-hook-vs-claude-md | 4,423 | S | L | G | H | steering-mechanisms-official(공식 8종이 상위 대체) | 2/1 | M | I+O | CC | 아니오 | 신규로대체 | revision_note가 "200줄 truncate 미확인"이라 하면서 본문 L35·L61은 truncate 단정(자기모순). hook 29개 낡음. 공식 8종 트리에 통합한 새 트리로 대체하고 원본은 stale+superseded_by |
| steering-mechanisms-official | 3,863 | A | H | G | H | 위 두 트리 | 2/0 | H | O | CC | 아니오 | 부분개정 | 06-18 공식 근거는 유효. 2026-11 이후 skillOverrides·`paths`·`/doctor prompt-audit` 등 조향 수단 갱신 필요 |
| stop-hook-promotion-criteria | 3,962 | S | M | U | H | hook-noise, skill-vs-hook | 2/1 | M | I | CC | 아니오 | 부분개정 | C11. A급 4주·FP 20%는 내부 기본값으로 명시. 공식 질적 기준(C05), Stop 비차단 경로(C02), eval 측정(C07) 추가. 사례 표 갱신 또는 역사 표기. `(예정)` 오표기 |

### 06-case-studies

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| caveman-evolution | 3,192 | S | ? | U | L | — | 1/0 | L | I | CC | 아니오 | 역사보존 | caveman은 현재 등록 스킬이 아님(C18). 점수 시점 2026-05 명기. 미존재 링크 1 |
| handoff-evolution | 3,045 | S | ? | U | M | handoff 스킬 본문 | 1/0 | L | I | CC | 아니오 | 역사보존 | handoff 스킬이 이후 크게 확장됨(71KB). 진화 사례로만 가치 |
| systematic-debugging-evolution | 2,803 | A | ? | U | M | verification-evolution | 2/0 | M | I | CC | 아니오 | 역사보존(→verification과 통합 가능) | 66→87 개선 루프 사례. 미존재 링크 |
| ttakkari-harness-audit-2026-11 | 5,032 | F | M | U | H | orchestrator-worker-effort-scaling | 3/0 | H | I(운영 측정) | 사용자 앱 | 아니오 | 유지 | 측정 기반 사례. 효과 인과 미확인이라는 표기가 정직. 후속 측정 결과 추가 필요 |
| verification-evolution | 2,991 | A | ? | U | M | systematic-debugging-evolution | 2/0 | M | I | CC | 아니오 | 역사보존(→통합 가능) | 2개 진화 사례를 "골격→채점→보강 루프" 한 문서로 합칠 수 있음 |

### 07-llm-theory

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| context-engineering-principles | 3,540 | A | H | G | H | context-rot | 1/0 | M | O | - | 아니오 | 유지 | 원리 문서. Claude 5 세대 규칙(99-sources/context-engineering-claude5)과 cross-link 필요 |
| context-rot-length-vs-performance | 11,322 | A | M | G | H | 99-sources/context-rot-chroma | 9/0 | M | P+O | - | 예(평가 모델 세대) | 부분개정 | RULER·NoLiMa 미확인 유지. 1M 컨텍스트 세대 재평가 자료 필요. `[[function-calling-prompt-design]]` 교체 |
| function-calling-tool-design | 3,794 | A | M | G | M | tool-definition-cost | 1/0 | M | O+P | API/CC | 아니오 | 부분개정 | Tool Search·on-demand loading(11-18 신규)과 연결 안 됨. Toolshed 수치 인용 금지 유지 |
| harness-academic-literature-2026 | 5,600 | A | M | G | M | harness-structure-vs-prose | 2/0 | M | P(preprint, 초록) | - | 일부 | 통합 | 초록만 확인한 6편. structure-vs-prose와 "학술 근거" 한 문서로 합칠 후보. 날짜 캐비앳 2건 미해결 |
| harness-structure-vs-prose | 12,837 | F | M | G | H | 위 | 2/1 | H | P(preprint) | - | 일부 | 유지 | 근거 강도 하향 완료(k=2, CI 없음, non-additive). 핵심 load-bearing 문서 |
| prompt-evaluation-methodology | 4,832 | A | H | G | H | agent-eval·santa-method 스킬 | 1/0 | H | O+P | - | 아니오 | 유지 | 공식 develop-tests 확인. skill trigger eval(C07)과 연결 추가 |

### 99-sources

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| antigravity-docs-rules-hooks-subagents-mcp-permissions-2026-10-16 | 9,107 | A | ? | G | M | 02-components/antigravity-* | 1/0 | L | O | AG | 아니오 | 역사보존(재수집 필요) | 10/19 이후 재확인 안 됨. 작업 트리 수정 중 |
| antigravity-docs-skills-workflows-context-2026-10-16 | 5,949 | A | ? | G | M | 동 | 1/0 | L | O | AG | 아니오 | 역사보존(재수집 필요) | 동 |
| awesome-harness-categories-github-2026-05-26 | 2,457 | S | ? | G | L | 12-standard-components | 1/0 | L | C | - | 아니오 | 역사보존 | 7개월 전 스냅샷. 현행 목록 미대조 |
| benchmark-integrity-papers-2026-08-25 | 4,013 | F | H | G | M | benchmark-score-credulity | 1/0 | L | P | - | 일부 | 유지 | 확인도 등급표가 모범 사례 |
| claude-code-postmortem-anthropic-2026-07-07 | 1,813 | F | H | G | M | product-layer-silent-regression | 1/0 | L | O | CC | 예 | 유지 | 원문 백업 역할 |
| claude-code-whats-new-w23-w26-2026-07-07 | 3,215 | S | H | G | L | 2026-06-claude-code-updates | 1/0 | L | O | CC | 일부 | 역사보존 | 6월 다이제스트 원문. 중첩 캡 계보 불일치 미해결 |
| context-anxiety-anthropic-managed-agents-2026-05-26 | 2,673 | S | H | G | L | context-reset-vs-compaction | 1/0 | L | O | API/CC | 예(Sonnet 4.5) | 역사보존 | 모델 세대 한정 현상 |
| context-engineering-claude5-anthropic-2026-07-24 | 2,783 | F | H | G | H | vendor-narrative | 1/0 | L | O(블로그) | CC | 예(Claude 5) | 유지 | 벤더 블로그. 마케팅성 판정은 vendor-narrative에 있음 |
| context-rot-chroma-2025-07-14 | 6,470 | A | M | G | M | context-rot | 1/0 | L | O(벤더 연구)+P | - | 예 | 유지 | RULER·NoLiMa는 원문 미확인으로 표기 유지 |
| generator-evaluator-anthropic-harness-design-2026-05-26 | 2,462 | A | H | G | M | generator-evaluator-separation | 1/0 | L | O | - | 일부(Opus 4.6 전후) | 유지 | 03-24 원문 조건절(planner·evaluator 유지) 근거 |
| getting-started-with-loops-anthropic-2026-07-07 | 1,524 | A | H | G | L | loop-engineering | 1/0 | L | O | CC | 아니오 | 유지 | 짧은 백업 |
| hn-threads-harness-2026-08-25 | 5,528 | A | H | G | L | instruction-file-decay | 1/0 | L | C | - | 아니오 | 역사보존 | 커뮤니티 색인. 미열람 후보 5건 남음 |
| hook-events-claude-code-docs-2026-05-26 | 2,557 | S | L(현행 기준) | G | M | hooks.md | 1/0 | L | O | CC | 아니오 | 신규로대체 | 29개 → 현행 35개(C01). 2026-12-27 백업 신설 후 이 파일은 stale+superseded_by |
| progressive-disclosure-anthropic-docs-2026-05-26 | 2,615 | A | H | G | M | progressive-disclosure | 1/0 | L | O | API/CC | 아니오 | 부분개정(신규 백업 추가) | 3단계 정의는 유효. CC 목록 예산(C03)은 별도 백업 필요 |
| steering-claude-code-anthropic-2026-07-07 | 1,610 | A | H | G | M | steering-mechanisms-official | 1/0 | L | O | CC | 아니오 | 유지 | — |
| ttakkari-kb-harness-collection-2026-11-18 | 3,536 | F | M | U | M | 2026-11 신규 4건 | 1/0 | L | I | - | 아니오 | 유지 | 수집본 한계(표 소실) 명시. 원문 대조 미완 |

### 추가: 2026-trends 성격 자료

| 파일 | 크기 | Fresh | Acc | Gen | Rel | Redundancy | Disc | Act | Evidence | RT | Model | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-fundamentals/2026-trends | 6,560 | S | M | G | M | 2026-06/07-08/11 updates, fable-5, vendor-narrative | 1/0 | L(액션표가 오도) | O+C | CC | 예(Sonnet 4.5/Opus 4.5) | 역사보존+신규로대체 | 2026-05 시점 6대 트렌드. 액션표가 이후 근거와 충돌(C19). INDEX의 "2026년 트렌드" 키워드가 낡은 문서로 안내함 |

판정 집계(47): 유지 19 · 부분개정 11 · 전면개정 1 · 신규로대체 2 · 통합 2 · 역사보존 10(재수집 필요 2 포함, 통합 가능 2 포함) · 외부검증필요 3. 2026-trends는 역사보존+신규로대체로 셌다.

## SKILL.md·INDEX 구조 감사 (b)

### SKILL.md 절별 바이트(HEAD 26,073B, 305줄)

| 절 | 바이트 | 성격 | 이동 제안 |
|---|---|---|---|
| frontmatter | 1,449 | 라우팅(description 915자) | 유지, 트리거 정리(아래) |
| H1 소개 | 207 | 라우팅 | 유지 |
| 사용 순서(Lazy Load) | 1,985 | 라우팅 + Antigravity 날짜 분기 | 날짜 분기(L21)는 `antigravity-skills-and-workflows-migration` 으로 이동 |
| 실행 예시(bash) | 약 705 | 라우팅 예시 | 축약 가능 |
| INDEX 검색이 비었을 때 A~D | 1,703 | 절차 | `03-patterns/research-methodology` 로 이동하고 1줄 포인터만 남김 |
| strategic-compact | 1,555 | 지식 | `03-patterns/context-reset-vs-compaction` 과 통합하거나 신규 `strategic-compaction-phase-boundaries` (작업 트리에 이미 생성됨, C15) |
| context-budget | 1,781 | 지식 | `03-patterns/tool-definition-cost-and-on-demand-loading` 인접 신규 `context-budget-live-vs-audit`. C03(`/doctor`, `/context` Skills 행)로 보강 |
| gateguard | 1,875 | 지식(근거 미기록 "실험 검증됐다") | `02-components/hook-handler-types` 인접 신규 `pretooluse-fact-forcing-gate` (status partial, 근거 미발견 명시) |
| living-docs-governance | 2,183 | 지식 | 신규 `living-docs-governance`. working-discipline과의 경계 표기 필요 |
| 교수 모드 웹 리서치 + Tool 선택 룰 | 2,073 | 절차 | `research-methodology` 로 이동(silent-source-substitution의 probe-first와 병합) |
| 교수 모드 답변 형식(비유·예시 포함) | 2,319 | 출력 계약 | 결론/근거/트레이드오프/다음 액션 4줄만 남기고 비유·예시는 reference로 이동 |
| 출력 형식 규칙 | 782 | 출력 계약 | 유지 |
| 유사 스킬과의 경계 | 1,170 | 라우팅 | 유지. 아래 매트릭스로 확장 |
| 발동 안 하는 경우 | 188 | 라우팅 | 유지 |
| 사용자 거부 분기 | 742 | 라우팅 | 유지(축약 가능) |
| 본 스킬의 위치 | 298 | 라우팅 | 수정. weekly-review가 없음(C18) |
| 진입 경로(2026-08-26) | 1,695 | 역사 | CHANGELOG 또는 06-case-studies로 이동(793자 수치가 낡음, C12) |
| 업데이트 정책·status 라이프사이클·99-sources·신규 자료 작성 | 2,327 | 유지보수 규약 | `references/_MAINTENANCE.md`(신규) 또는 _TEMPLATE으로 이동. 런타임 라우팅에 불필요 |
| 파일 구조 | 1,008 | 라우팅 보조 | "2축" 오기 수정(C21) |

라우팅이 아닌 지식·역사·유지보수 본문은 약 15.6KB로 본문의 약 60%다. 이 중 지식 4절 7,394B는 compaction 재첨부 한도(앞 5,000토큰, C06) 안에서 라우팅 지시보다 앞쪽 자리를 차지한다.

### INDEX
- orphan 0건, 깨진 markdown 링크 0건(대상 외 01~03 포함 86개 전수 grep). 단 작업 트리에 새로 생긴 03-patterns 4개는 아직 INDEX에 없다(C15).
- 낡은 서술: 서문 "3축"(실제 4축), L16 "mcp 전제 3개"(C20), 4축 "hook events 29개"(C01), L15 "⚠버전 태깅 재대조 필요" 미해결, 3축 점수가 2026-05 시점.
- "2026년 트렌드" 키워드가 낡은 2026-trends로 안내한다(C19).

### description(915자) 평가
- 길이는 API 1,024자, CC 1,536자 상한 안이다. 다만 C03에 따라 목록 예산을 넘으면 덜 쓰는 스킬의 description부터 빠지므로, 호출 빈도가 낮은 HE는 description 자체가 탈락할 위험이 있다(확인 필요: `/doctor` 실측).
- 트리거 21개 중 날짜가 지난 것 2개(C17), 다른 스킬과 겹치는 것 4개(C16). Antigravity 특화 문구 4개가 앞쪽을 차지해 핵심 용도(메타 결정)가 뒤로 밀린다. 공식 권장("key use case first")과 어긋난다.
- 위임 문장에 update-config(내장)·multi-skill-adaptor는 있지만 agent-delegation·prompt-caching-strategy·config-gc·skill-comply·agentic-architecture는 없다.

## 연관 스킬 경계 매트릭스 (c)

description과 범위 위주로 읽었다(~/.claude/skills 설치본 기준. nextgen 저장소 사본은 handoff·verification·systematic-debugging·skills-estimate·find-skills 크기가 설치본과 다르다).

| 스킬 | 담당 | HE와 겹치는 영역 | HE가 위임할 것 | HE가 지식으로 직접 제공할 것 |
|---|---|---|---|---|
| skill-creator | 스킬 생성·고도화, description 다듬기, 트리거 정확도 | "description 트리거 안 됨" 트리거 문구 | 스킬 작성·수정, description eval(should/should-not) | 스킬이 맞는 형태인지(hook·CLAUDE.md·rules·메모리 대비), progressive disclosure 원리 |
| skills-estimate | 14항목 루브릭 정적 채점(읽기 전용) | 스킬 품질 판단 | 점수 산출 | 점수 해석, 보강 위치의 구조적 판단 |
| find-skills | 외부 설치형 스킬 탐색·설치 | 없음(영문 범용 description) | 외부 스킬 탐색 | 도입 여부 메타 판단(공급망 보안 포함) |
| verification-before-completion | 완료 주장 시 evidence 강제 | finish-hook 개념(structure-vs-prose의 middleware) | 실제 evidence 규칙 집행 | 그 규칙을 skill/hook/CLAUDE.md 중 어디에 둘지, 승격 기준 |
| handoff | in-flight 인계 문서 작성 | context reset·compaction 대응 | 인계 문서 작성 | reset vs compaction 판단, 서브에이전트 경계=compaction 경계 |
| systematic-debugging | 2회차 디버깅 root cause 강제 | 거의 없음 | 디버깅 | "셋업 안 바꿨는데 나빠짐" 진단 시 제품 레이어 우선 배제(product-layer-silent-regression) |
| agent-delegation | 서브에이전트·팀 위임 절차, 상속 실측 | "subagent 위임 기준" 트리거, 상속 지식 중복(subagent-context-inheritance) | 위임 프롬프트 작성·실행 | 위임 여부의 비용 구조(서브에이전트 세금, fork 의미) 근거. 상속 사실은 단일 정본을 정해 중복 제거 |
| agentic-architecture | 남이 쓰는 LLM 에이전트 시스템 설계 | 같은 어휘(서브에이전트·MCP·컨텍스트) | 제품 에이전트 설계 | 사용자 본인 Claude Code 하네스 결정(경계 기준 "누가 돌리는가"가 이미 양쪽에 명시) |
| loop-design-check | 목표 지향 루프 설계·실패 모드 리뷰 | loop-engineering·loop-and-a-dream | 루프 설계·리뷰 | /loop·/goal·schedule 같은 런타임 기능의 위치 판단 |
| skill-comply | 규칙 준수율 실측 | "읽었다≠따랐다", hook 승격 판단 근거 | 준수율 측정 | 측정 결과로 hook 승격·규칙 삭제를 판단하는 기준 |
| skill-stocktake | 설치 스킬 전수 품질 감사(Keep/Improve/Retire/Merge) | instruction-file-decay, 스킬 과다 | 전수 감사 실행 | 목록 예산·description 드롭 메커니즘(C03) 지식 |
| config-gc | .claude 8채널 청소 | "메모리 너무 많아 정리" 트리거 | 실제 정리·소프트삭제 | 무엇을 남길지 판단 기준(memory-overuse, stress-test) |
| agent-eval | 코딩 에이전트 head-to-head 실측 | harness-cost-measurement, benchmark-credulity | 실측 비교 실행 | 측정 해석 원칙(pass-rate보다 토큰·실패모드, 벤치마크 과신 금지) |
| santa-method | 독립 이중 리뷰 AND 게이트 | generator-evaluator·fake-multi-agent | 이중 리뷰 실행 | 리뷰어 컨텍스트 비공유 원칙, 서브에이전트 안 no-op 위험 |
| cost-aware-llm-pipeline | LLM API 비용 파이프라인 설계 | 비용 구조 지식 | API 파이프라인 설계 | Claude Code 세션 내부 비용(도구 정의, 서브에이전트 세금) |
| prompt-caching-strategy | API 캐시 히트율 | "prompt 캐시 어떻게 보존" 트리거, compaction·last_n_observations 캐시 충돌 | API 캐싱 설계 | 하네스 조작이 캐시를 깨는 지점(fork 캐시 공유, condenser) |
| continuous-learning-v2 | instinct 축적·승격 | "굳히기" 학습 루프, 승격 | instinct 관리 | instinct → skill/rule/hook 승격 형태 결정(본문이 HE 상의를 명시) |
| orchestration | Orca worker 디스패치 | 멀티에이전트 | Orca 실행 | 단일 스레드 쓰기 원칙 등 판단 근거(multi-agent-what-works) |
| working-discipline | 보고·살아있는 문서·비git 편집 규율 | living-docs-governance 절과 겹침 | 문서 편집 규율 | 하네스 차원의 문서 역할 설계는 HE, 편집 행위 규율은 working-discipline |
| multi-skill-adaptor | CC↔Codex 이식 실행 | cross-harness-portability | 이식 실행 | 어느 하네스에 어떤 컴포넌트로 둘지 |
| weekly-review | 미발견 | — | — | SKILL.md의 학습 루프 그림이 이 스킬을 전제하므로 수정 필요 |
| work-history | 스킬 미발견(Stop hook 스크립트로 존재) | — | — | — |
| caveman | `~/.claude/skills` 미등록. sub-skills·~/.agents/skills에 존재 | — | — | case-study는 역사보존 |
| update-config | 내장 스킬(파일 없음) | settings.json 수정 | 실제 설정 수정 | 설정 위치·hook 시그널 설계 |

## 하네스 설계 시사점(기존 원칙과 충돌하는 것 별도 표시)

일반 시사점
1. 결정 트리를 하나로 합쳐야 한다. skill-vs-hook·memory-vs-claude-md·steering-mechanisms-official 세 문서가 같은 결정을 다루고, 그중 두 개에는 사실 오류가 있다(C08). 공식 8종 트리를 정본으로 두고 나머지는 stale+superseded_by로 넘긴다.
2. SKILL.md는 라우팅만 남긴다. 지식·역사·유지보수 약 60%를 references로 옮기면 compaction 재첨부 한도(C06) 안에 라우팅 지시가 온전히 들어간다.
3. hook 승격 기준을 "내부 기본값 + 공식 질적 기준 + 측정 경로"의 3층으로 바꾼다. 2026-05 사례 표는 역사로 분리한다.
4. description은 핵심 용도를 앞에 두고, 날짜가 지난 트리거와 겹치는 트리거를 뺀다. 개정 후 `claude plugin eval` 또는 skill-creator description tuning으로 오발동을 실측한다. 개인 스킬에 적용 가능한지는 확인 필요다.
5. 모든 reference에 런타임·모델 종속 필드(volatility)를 추가한다. 작업 트리의 신규 파일 4개가 이미 `volatility`·`last_verified` 필드를 쓰기 시작했으므로 _TEMPLATE에 반영한다.

기존 원칙과 충돌
- ⚠ 충돌 A: SKILL.md "append 규칙: 기존 파일 직접 수정 ❌"과 이번 감사의 부분개정 다수가 부딪친다. 08-26에 사용자 승인 아래 원본 경고 삽입을 허용한 선례가 있다. 사실 오류(C08)는 원본에 경고를 넣지 않으면 먼저 읽힌 틀린 내용이 그대로 남는다.
- ⚠ 충돌 B: stop-hook-promotion-criteria의 "Anthropic 공식 docs에는 hook 승격 기준이 없음"은 현행 skills 문서의 "매번 지켜져야 하는 규칙은 hook으로"(C05)와 충돌한다.
- ⚠ 충돌 C: 2026-trends 대응표의 생성/평가 에이전트 분리와 MCP 우선 권고는 harness-cost-measurement·tool-definition-cost·multi-agent-what-works와 충돌한다(C19).
- ⚠ 충돌 D: SKILL.md "본 스킬의 위치"(weekly-review → HE)는 존재하지 않는 스킬을 전제로 한다(C18).
- ⚠ 충돌 E: description-bloat의 "1,024자 hard limit"은 Claude Code 런타임에서는 1,536자 설정 가능 상한과 1% 예산으로 작동한다(C03·C04). 표면 구분 없이 하나의 한도로 쓰면 틀린다.

## 미확인·차단 목록

- 차단 없음. WebFetch 3개 도메인(code.claude.com hooks/skills/memory, platform.claude.com skills overview) 모두 도달했다.
- 부분 읽기: hooks 페이지 308,565자 중 0~200,000자만 읽었다. Stop 절의 `stop_hook_active` 정의는 미확인.
- 미대조(Accuracy "?"): cross-harness 2건, Antigravity 99-sources 2건(10/19 이후 상태), 06 case-study 4건(내부 점수 재채점 안 함), awesome-harness 현행 카테고리.
- fake-multi-agent-verification의 #59968 no-op이 현행 버전에서도 재현되는지 미확인.
- gateguard 절의 "실험 검증됐다"와 4개 지식 절의 원 출처는 미발견(C14). 증거 미발견이 곧 출처 부재를 뜻하지는 않는다.
- 공식 문서 페이지에 발표일·도입 버전이 없는 항목이 많다(C01·C03·C10의 도입 버전).
- HE description이 목록 예산 초과로 실제 드롭되는지는 `/doctor` 실측이 필요하다(이 서브에이전트에서는 TUI 명령 실행 불가).
- 감사 중 동시 수정을 관측했다(C15). 통합 단계에서 INDEX 등재와 SKILL.md 최종 상태를 다시 검사해야 한다.
