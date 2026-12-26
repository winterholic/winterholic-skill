# 구조·일관성 감사 (structure-consistency)

- 대상: skills/harness-engineering (2026-12-27 개정본), 감사일 2026-12-27
- 선행 실행: `python3 scripts/check_structure.py .` → `fails: 0, warns: 0, references_active 117, index_coverage_pct 100.0, skill_md_bytes 8529, description_chars 787`
- 낡은 서술 grep 결과 요약: Codex nearest-wins, 중첩 5단계, hook 29개, CLAUDE.md 200줄 절단, Antigravity workflows 10-19 종료, Sonnet 4.5 context anxiety 일반화, append-only 갱신 정책은 활성 문서에서 모두 정정됐다. 남은 잔존은 historical/superseded 파일(상단 현행 링크 있음)과 99-sources 스냅샷 안이며 허용 범위다. pushy 보편 권고도 정정됐다. 아래는 그 밖에서 찾은 실제 문제다.

| # | 심각도 | 파일 | 위치 | 문제 | 근거 | 수정안 |
|---|---|---|---|---|---|---|
| 1 | critical | references/05-decision-trees/cross-harness-portability-and-steering.md | §2 ⑤ 84-85행, §3 표 "에이전트 스킬" 행(113행) | "Claude Code 공식 및 로컬 check-skill.py는 name == dirname을 강제/필수"라고 쓴다. 사실 오류이며 라이브러리 내부와 상충한다 | 02-components/skills.md 47행 "`name`은 선택(기본은 디렉터리명)", antigravity-skills-and-workflows-migration.md 59행 "Claude Code도 name은 선택이다. 2026-10-16 판의 'Claude Code는 name 필수'는 틀렸다" | "Claude Code·Antigravity 모두 name 선택(기본 디렉터리명). name==dirname은 사용자 로컬 check-skill.py 규칙(local_observed)"으로 고치고 `spec_verified` 태그를 뗀다 |
| 2 | major | references/05-decision-trees/cross-harness-portability-and-steering.md | §2 ⑤ "12,000자 초과 본문 및 무거운 문서는 references/로 분리"(87행), §3 표 113행 "Antigravity의 12k자 초과 분리 규약" | 12,000자 한도를 Agent Skills 규약으로 귀속했다. 라이브러리의 1차 자료에서 12,000자는 레거시 workflows 단일 파일 한도다 | 99-sources/antigravity-docs-skills-workflows-context-2026-10-16.md 28행 "Legacy Workflows(... 단일 파일, 12,000자 제한 ...)". migration 문서 65행의 스킬 권장선은 "본문 500줄 미만". cross-harness-confusion 169행도 "12,000자 레거시 워크플로"로 씀. 외부 원문은 이번에 재확인 못함 | 스킬 쪽 서술을 "Agent Skills 표준 권장: 본문 500줄 미만"으로 바꾸고, 12,000자는 레거시 workflows 한도로만 적는다. 113행의 dual-adapter 전환 조건에서 "12k자" 문구 삭제 |
| 3 | major | references/05-decision-trees/cross-harness-portability-and-steering.md; references/04-anti-patterns/cross-harness-confusion-anti-patterns.md | 전자 §5-1 "산문 튜닝 대비 구조의 우위 (arXiv 2604.25850)", 후자 167행 "AHE 연구가 밝혔듯, 하네스의 이득은 ... 구조에서 온다" | 단일 preprint(k=2, CI 없음)의 한 칸을 "구조는 다른 모델·하네스로 이식돼도 동일한 제어력을 유지한다"는 확정 명제로 일반화했다. canonical 문서의 단서와 상충 | 07-llm-theory/harness-structure-vs-prose.md 핵심 한 줄 "근거는 독립 preprint 3건 ... 각각 단일 연구", 반례 조건 "'모든 규칙을 hook으로'는 이 문서가 지지하는 결론이 아니다". R4-academic.md 195행 "harness-structure-vs-prose 의 유일한 근거(AHE system prompt −2.3pt, k=2)", 294행 신뢰도 M | 두 곳 모두 수치·단정 문장을 지우고 "preprint 근거, 방향 신호. 세부와 반례는 [[harness-structure-vs-prose]]" 한 줄 링크로 대체한다 |
| 4 | major | references/05-decision-trees/cross-harness-portability-and-steering.md | §4 도달 경로 다이어그램과 "Antigravity 올바른 등록 방법", 항목 3 "정본을 어디에 둘지 다시 판단할 지점이다" | 다이어그램과 등록 방법이 CLI 1.5.16 이전 상태 그대로다. 항목 3은 재판단이 필요하다고만 하고 답을 주지 않아 "스킬 정본을 어디에 둘까" 결정 경로가 끊겼다 | 같은 문서 4번 항목이 "아래 세 줄은 그 이전 상태의 기록"이라 스스로 표기. R3-openai-cross.md 139행 "현재 코퍼스 §4의 도달 경로도(~/.claude/skills 정본 + 정션)를 재평가해야 한다" | 다이어그램에 `~/.agents/skills` 공통 경로를 넣고, 조건별 결론(Claude Code 포함이면 `~/.claude/skills` 정본 + `~/.agents/skills` 링크, 이중 노출 런타임 주의, App 지원 버전 미확인)을 적는다. 1.5.16 이전 등록 방법은 접힌 역사 메모로 내린다 |
| 5 | major | references/02-components/hooks.md, references/04-anti-patterns/hook-noise.md, references/01-fundamentals/12-standard-components.md, references/05-decision-trees/skill-vs-hook-vs-claude-md.md, references/05-decision-trees/cross-harness-portability-and-steering.md, references/02-components/hook-handler-types.md, references/02-components/subagents.md, references/02-components/subagent-context-inheritance.md 및 각 _INDEX | hooks.md 18행 "35종", hook-noise 65·82행, 12-standard-components 63·69행, skill-vs-hook 86행, cross-harness 114행, hook-handler-types 69행, subagents 71행 "64·3층", subagent-context-inheritance 74행 | 휘발성 런타임 수치(hook 35종, 중첩 3층, 동시 64, listing 1%·1,536자)가 활성 문서 8곳 이상에 복제돼 있다. 다음 런타임 변경 때 함께 낡는다 | harness-bloat-family.md 150행이 바로 이 실패를 기록한다: "hook 이벤트 수 '29개'가 4곳에 복사되어 함께 낡았다". _MAINTENANCE §3-1 "같은 지식을 두 곳에 쓰지 않는다" | 수치는 09-runtime-profiles/claude-code.md(와 capability-matrix 셀)에만 두고, 나머지는 "현행 이벤트 목록·한도는 [[claude-code]]"로 숫자 없이 링크한다. 필요하면 check_structure.py에 runtime 수치 중복 경고를 추가한다 |
| 6 | major | references/02-components/claude-md.md, references/02-components/rules.md, references/09-runtime-profiles/claude-code.md | claude-md.md 40행 "on-demand 파일 40,000자(200K 창), 150,000자(1M 창) 실제 절단", rules.md 28행 같은 서술, claude-code.md 24행 | 런타임 canonical(claude-code.md)은 40,000자를 시작 로드 `/status` 경고로만, 절단은 1M 창 150,000자로만 적는다. 두 component 문서는 200K 창 on-demand 40,000자 절단을 추가로 주장한다. 중복 서술이 서로 다르다 | R2-anthropic.md D13: "시작 로드 파일은 200K 창 기준 40,000자부터 `/status` 경고. on-demand 로드 파일은 1M 창 최신 모델에서 150,000자 초과분 잘림". 200K 창 on-demand 절단은 연구 claim에 없음. 원문은 이번에 재확인 못함 | memory 문서 §"Claude ignores the end"를 다시 확인해 claude-code.md 한 곳에 확정 값을 쓰고, claude-md.md·rules.md는 그 값을 링크한다 |
| 7 | major | references/09-runtime-profiles/antigravity.md 외 Antigravity 문서군 | 09/antigravity.md 핵심 한 줄 "2026-10-16 기록 이후 바뀐 것은 셋이다", verification_note "5계층 로딩 우선순위의 현행 여부는 미확인" | Antigravity 현행 사실의 canonical이 불분명하다. rules 24KB·20k 토큰 예산, hook 6종, 서브에이전트 10단계, 스킬 경로, 5계층 로딩이 antigravity-harness-architecture, antigravity-rules-and-hooks, antigravity-subagents-mcp-permissions, antigravity-skills-and-workflows-migration, cross-harness §2·§3·§4, cross-harness-confusion, capability-matrix에 반복되는데, 09 프로파일은 "변경점"만 담는다 | 09-runtime-profiles/_README.md 규칙(런타임 사실은 런타임 프로파일에). 24KB/20k 수치는 활성 문서 5곳에 있음(grep) | 09/antigravity.md를 현행 상태 요약표(지시 파일·rules 한도·hook·서브에이전트·스킬 경로, 각 값의 확인일)로 확장해 canonical로 지정하고, 02·05·04 문서는 세부 해설만 남기고 수치는 링크한다 |
| 8 | major | references/02-components/skills-api-hosted.md | 107행 "(기존 결정 트리는 수정하지 않았다 — 이 문서가 그 갱신 후보다.)" | 폐기된 append-only 정책의 잔존이다. 그 결과 "로컬 스킬이냐 호스팅 스킬이냐" 축이 어떤 결정 트리·hub에도 연결되지 않았다 | _MAINTENANCE.md 22행(append-only 폐기), §3-4 "최소 하나의 결정 경로(hub나 결정 트리)에서 링크". mcp-vs-skill.md에 hosted/skills-api 언급 0건. skills-api-hosted를 링크하는 곳은 skills.md·_INDEX·INDEX뿐 | mcp-vs-skill(또는 tool-engineering hub)에 로컬 vs 호스팅 분기를 추가하고 trust-security·tool-engineering hub에서 링크한다. 107행의 괄호 문장은 삭제한다 |
| 9 | minor | references/05-decision-trees/cross-harness-portability-and-steering.md | 관련 자료 181행 "Antigravity 스킬 구조 및 2026-10-19 workflows 전환" | 정정된 10-19 날짜가 링크 라벨에 남았다 | 같은 문서 89행·migration 문서 23행 "10-19 강제 종료는 증거 미발견" | "레거시 workflows(deprecated, 동작 지속) 전환"으로 고친다 |
| 10 | minor | references/05-decision-trees/cross-harness-portability-and-steering.md | §3 표 "서브에이전트" 행 115행 "Task tool (`subagent_type`)" | Claude Code 도구 이름이 옛 이름이다 | 09-runtime-profiles/claude-code.md 47행·subagent-context-inheritance 74행은 `Agent` 도구로 씀 | "`Agent` 도구(`subagent_type`)"로 고친다 |
| 11 | minor | references/99-sources/context-anxiety-anthropic-managed-agents-2026-05-26.md | 42-43행 "context-reset-vs-compaction 핵심 주장 ('Reset이 Compaction을 이긴다') 모두 공식 1차 자료로 확증 ✅" | status active인 스냅샷이 현행 canonical이 더 이상 하지 않는 주장을 "확증"으로 표시한다. 상단 현행 링크·verification_note 없음 | context-reset-vs-compaction.md revision_note "Sonnet 4.5 context anxiety를 일반 전제에서 모델 특정 역사로 내렸다" | frontmatter에 verification_note를 달고 본문 첫 줄에 "현행 판단은 [[context-reset-vs-compaction]] §1, 이 인용은 Sonnet 4.5 한정"을 둔다 |
| 12 | minor | references/99-sources/_INDEX.md; references/99-sources/hook-events-claude-code-docs-2026-05-26.md | _INDEX 19행·파일 topic "Claude Code Hook Events — 공식 docs 전체 목록 (~29개)" | SKILL.md가 권하는 INDEX grep에서 "hook 몇 개"로 찾으면 현행 표시 없이 ~29개가 걸린다 | 파일 verification_note는 35개로 정정했지만 INDEX 한 줄과 topic은 그대로 | topic과 _INDEX 줄에 "(2026-05-26 값, 현행은 [[claude-code]])"를 붙인다 |
| 13 | minor | references/10-domains/context-engineering.md | 원칙 5, 31행 "...약 400K 로 바뀌었다(v2.1.334) ... hub 에 수치를 고정하지 않는다" | 수치를 적은 직후 "hub에 수치를 고정하지 않는다"고 써 자기모순이다 | 같은 문장 | 400K를 지우고 "[[claude-code]]의 auto-compact 기본값 참조"로 바꾸거나, 마지막 문장을 지운다 |
| 14 | minor | references/06-case-studies/ttakkari-harness-audit-2026-11.md; skill-vs-hook-vs-claude-md.md, memory-vs-claude-md-vs-skill.md, hook-noise.md, rule-over-enforcement.md, loop-and-a-dream.md, memory-overuse.md | ttakkari source 6행 "코드 `winterholic-ttakkari/back` ... 설계 문서 back/docs/design/...", 나머지 출처 절 "`~/.claude/reports/reports/2026-05-26-analysis-...html`", memory-overuse 64행 "vault `~/work-history/`" | 공개 저장소 규칙 위반 소지. 사용자 계정명이 든 저장소 식별자, 독자가 열 수 없는 개인 홈 경로를 활성 문서의 출처로 쓴다 | _MAINTENANCE.md §6 "홈 절대경로, 이메일, 고객사명, 사람 이름, 내부 URL, 비밀을 쓰지 않는다". check_structure.py LEAK 패턴은 `/Users/<이름>/`만 잡아 `~/`·계정명은 통과 | 저장소 식별자는 "사용자 백엔드 저장소(commit 9ef7fc40)"로, `~/.claude/reports/...`는 "내부 분석 보고서(2026-05-26, 비공개)"로 일반화한다. work-history 경로는 "일별 작업 일지"로 바꾼다 |
| 15 | minor | (크기) 10KB 초과 파일 | 아래 목록 | 축소가 필요한 파일은 둘이다. cross-harness-portability-and-steering(21.6KB)은 §2 Antigravity 트리(antigravity-rules-and-hooks와 중복), §3 매트릭스(capability-matrix와 중복), §5 이론(07과 중복)을 함께 담고 있어 #1~#4·#9·#10 문제가 한 파일에 몰렸다. cross-harness-confusion-anti-patterns(19.3KB)도 같은 Antigravity 수치를 반복한다. 나머지는 로딩 단위로 수용 가능하다 | `wc -c` 결과 | cross-harness-portability-and-steering은 §1 하네스 식별 + 이식 판정 정의 + 런타임별 결론만 남기고 표·수치는 capability-matrix·09/antigravity로 링크해 10KB 안쪽으로 줄인다. cross-harness-confusion은 수치를 링크로 바꾼다 |

## 10KB 초과 파일 (bytes)

| 파일 | 크기 | 판단 |
|---|---|---|
| CHANGELOG.md | 37,007 | 답변 경로에서 읽지 않음. 유지 |
| references/05-decision-trees/cross-harness-portability-and-steering.md | 21,597 | 축소 필요(#15) |
| references/04-anti-patterns/cross-harness-confusion-anti-patterns.md | 19,317 | 축소 권장(수치 링크화) |
| references/02-components/antigravity-rules-and-hooks.md | 18,592 | canonical 정리(#7) 뒤 재판단 |
| references/02-components/antigravity-subagents-mcp-permissions.md | 16,743 | 위와 같음 |
| references/01-fundamentals/harness-design-principles.md | 16,737 | SKILL.md에서 직접 링크. 원리 14개 단위로 수용 |
| references/07-llm-theory/harness-structure-vs-prose.md | 16,423 | 수용(experiment 근거 문서) |
| references/04-anti-patterns/harness-bloat-family.md | 16,196 | 수용(family 묶음) |
| references/04-anti-patterns/benchmark-score-credulity.md | 15,796 | 수용 |
| references/05-decision-trees/harness-decision-framework.md | 15,035 | 수용(마스터 트리) |
| references/07-llm-theory/context-rot-length-vs-performance.md | 14,913 | 수용 |
| references/02-components/subagents.md | 14,905 | 수용. 수치 중복은 #5 |
| references/06-case-studies/user-harness-failure-patterns-2026.md | 13,090 | 수용 |
| references/03-patterns/context-reset-vs-compaction.md | 13,079 | 수용 |
| references/07-llm-theory/harness-academic-literature-2026.md | 12,823 | 수용 |
| references/03-patterns/skill-description-tuning.md | 12,665 | 수용 |
| references/03-patterns/harness-cost-measurement.md | 12,273 | 수용 |
| references/09-runtime-profiles/claude-code.md | 12,098 | 수용(canonical) |
| references/08-model-profiles/claude-opus-sonnet-5-6.md | 12,003 | 수용 |
| references/01-fundamentals/2026-07-08-claude-code-updates.md | 11,971 | historical. 수용 |
| references/02-components/skills-api-hosted.md | 11,903 | 수용 |
| references/03-patterns/context-preselection-repomap.md | 11,760 | 수용 |
| references/01-fundamentals/antigravity-harness-architecture.md | 11,600 | #7 정리 대상 |
| references/05-decision-trees/enforcement-placement-and-promotion.md | 11,513 | 수용 |
| references/10-domains/trust-security.md | 11,506 | 수용 |
| references/05-decision-trees/harness-lightening-and-removal.md | 11,404 | 수용 |
| references/04-anti-patterns/orchestration-failure-family.md | 11,361 | 수용 |
| references/02-components/subagent-context-inheritance.md | 11,334 | 수용 |
| references/04-anti-patterns/vendor-narrative-provenance.md | 11,229 | 수용 |
| references/04-anti-patterns/completion-verification-family.md | 11,206 | 수용 |
| references/10-domains/harness-evaluation.md | 11,052 | 수용 |
| references/10-domains/agent-orchestration.md | 10,753 | 수용 |
| references/01-fundamentals/harness-concept.md | 10,683 | 수용 |
| references/08-model-profiles/claude-fable-5-2.md | 10,629 | 수용 |
| references/02-components/skills.md | 10,655 | 수용 |
| references/03-patterns/context-compaction-implementations.md | 10,342 | 수용 |
| references/03-patterns/generator-evaluator-separation.md | 10,165 | 수용 |
| references/03-patterns/research-methodology.md | 10,161 | 수용 |
| INDEX.md | 10,133 | 수용(grep 진입점) |

## 문제없음으로 확인한 항목

- superseded_by 3건(claude-code-7-components → 12-standard-components, stop-hook-promotion-criteria → enforcement-placement-and-promotion, strategic-compaction-phase-boundaries → context-reset-vs-compaction §5)은 대상 절이 실제로 내용을 흡수했고 상단 배너가 있다.
- historical 7건은 모두 상단에 현행 링크가 있다.
- 모델 프로파일(08)과 런타임 프로파일(09)의 분리는 지켜진다. 08 쪽의 Claude Code 언급은 출시 반영 버전과 [[claude-code]] 링크 수준이고, 09 쪽 모델 언급은 모델 종속 런타임 동작(Todo 도구, effort 승계)뿐이다.
- SKILL.md 표와 INDEX.md 진입 문서는 각 질문에 답하는 문서로 연결된다. 끊긴 경로는 #4(스킬 정본 위치)와 #8(호스팅 스킬)이다.
