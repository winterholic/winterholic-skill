# 사실 검증 감사 (fact-claims) — harness-engineering 2026-12-27 개정본

- 감사일: 2026-12-27. 작성자와 독립. 스킬 파일은 수정하지 않았다.
- 범위: 08-model-profiles, 09-runtime-profiles, 10-domains, 05-decision-trees 신규 3종(harness-decision-framework, enforcement-placement-and-promotion, harness-lightening-and-removal), 03-patterns 4종(skill-description-tuning, context-reset-vs-compaction, generator-evaluator-separation, research-methodology), 01-fundamentals/harness-design-principles.
- 방법: 대상 파일이 인용한 claim ID(R2:*, R3:*, R4 C-*, R5-*, R6-*, R1a/R1b)가 연구 표에 실재하는지 전수 대조(누락 0건). V-R2~V-R5의 refuted·partially 항목 전파 여부를 grep으로 확인. load-bearing 주장은 1차 출처를 curl로 직접 받아 대조: code.claude.com hooks·sub-agents·skills·memory·plugin-evals·hooks-guide(.md), Claude Code CHANGELOG raw, platform.claude.com models overview와 Fable 5.2·Fable 5·Opus 5.6·Opus 5.5·Sonnet 5.6·Haiku 5.5 프롬프팅 가이드(.md), learn.chatgpt.com hooks.md, anthropic.com harness-design-long-running-apps(HTML), ai.google.dev Gemini models·prompting-strategies(HTML).

## 1. 대조한 load-bearing 주장 (요약, 40건)

| # | 주장 (파일) | 판정 | 대조 근거 |
|---|---|---|---|
| 1 | hook 이벤트 35종, 목록 (09/claude-code, matrix, 전 파일 일관) | 일치 | hooks.md lifecycle 표 35행 직접 셈 |
| 2 | 중첩 기본 3층, `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` (전 파일 일관) | 일치 | sub-agents.md, R2:D6 |
| 3 | 동시 서브에이전트 64 / 4GB 이하 32, v2.1.349에서 20→64 (전 파일 일관) | 일치 | sub-agents.md L1125-1128, CHANGELOG |
| 4 | listing 1% 예산, 덜 쓰는 스킬부터 description 탈락, 1,536자 | 일치 | skills.md L422-423, L1090-1094 |
| 5 | frontmatter 20종, 스펙 경로 6필드 hard error | 일치 | skills.md 표 20행, L449-453 |
| 6 | `/skill-doctor` 도입 버전 docs v2.1.252 vs CHANGELOG 2.1.261, 확인 필요 (4개 파일 일관) | 일치 | skills.md L994, CHANGELOG L7837(2.1.261 절) |
| 7 | `/doctor prompt-audit` v2.1.283 | 일치 | V-R2#11 |
| 8 | `claude plugin eval` 기본 3회, threshold 1.0, exit 0/1/2, custom-code grader 없음 | 일치 | plugin-evals.md L52, L218, L415-455 |
| 9 | 임시 HOME 격리, 개인·프로젝트 설정 미로드 | 일치 | R6-05, plugin-evals.md L289 |
| 10 | MEMORY.md 200줄/25KB, v2.1.348 지위 변경, v2.1.354 경고 | 일치 | memory.md L572, CHANGELOG 2.1.348·2.1.354 |
| 11 | CLAUDE.md 200줄 권장, 40,000자 경고, 1M 최신 모델 150,000자 | 일치 | memory.md L98, L647, L666-667 |
| 12 | AGENTS.md v2.1.277, `.agents/` 미로드, v2.1.281 Bedrock 조건 | 일치 | memory.md L390, L404, L445 |
| 13 | auto-compact 약 400K, rolling out (v2.1.334) | 일치 | CHANGELOG 2.1.334 |
| 14 | fork 모드 기본 on, `CLAUDE_CODE_FORK_SUBAGENT=0`, `/subtask` | 일치 | sub-agents.md L964-975, L1271-1276 |
| 15 | non-fork도 CLAUDE.md 전 계층, Explore·Plan·web-fetch 예외, `omitClaudeMd` v2.1.271 | 일치 | sub-agents.md L1148-1153, L313, CHANGELOG |
| 16 | Stop hook 8회 연속 block 상한 | 일치 | hooks-guide.md L1045-1058 |
| 17 | Stop·SubagentStop additionalContext | 일치 | hooks.md L1322 |
| 18 | Todo 도구 모델 조건, Opus/Sonnet 5.6 effort·auto-compact 미승계(v2.1.354) | 일치 | CHANGELOG 2.1.354 |
| 19 | Codex hook 14개 이벤트 (codex, matrix 일관) | 일치 | learn.chatgpt.com hooks.md 이벤트 절 14개 |
| 20 | Fable 5.2 기본 effort high, 나머지 medium, 1M/128K | 일치 | models overview L35 |
| 21 | Fable 5.2 이전 모델용 하네스 7종 (6종 오기 정정 반영) | 일치 | V-R2#5, 가이드 L170-172 |
| 22 | "treat that answer as done" 정반대 효과 → 같은 방향·정도 차 (정정 반영) | 일치 | V-R2#9. 대상 파일 어디에도 "정반대" 단정 없음 |
| 23 | "is still up to the model" (대괄호 오보충 정정 반영) | 일치 | V-R2#8 |
| 24 | Fable 5.2 Finishing work 약 절반·출력 +30%, 소유 문장 10%→75%·토큰 70-80%, 승인 규칙 절반 보류 | 일치 | 가이드 L68, L76, L88-92 |
| 25 | Fable 5.2 high에서 대부분 이득, xhigh 소폭·토큰 대폭 | 일치 | 가이드 L36-39 |
| 26 | Sonnet 5.6 기본 medium(Sonnet 5.5 high), Claude Code 기본 레벨 약 10% 비쌈 | 일치 | Sonnet 5.6 가이드 L44-48 |
| 27 | Opus 5.6 리마인더 시간 -15%(시스템 프롬프트 8%), 1h 캐시 비용 -20~25%, compaction max_tokens 4,096 | 일치(프로파일) / 불일치(cost-performance, F2) | Opus 5.6 가이드 L94, L100, L104 |
| 28 | Haiku 5.5 high 이하 thinking off 가능, xhigh·max 400, budget_tokens 400 | 일치 | Haiku 5.5 가이드 L29, L39 |
| 29 | Sonnet 4.5 context anxiety, Opus 4.5 reset 제거, Opus 4.6 sprint 제거·평가 끝 1회 | 일치 | harness-design-long-running-apps HTML(2026-03-24) |
| 30 | "Every component in a harness encodes an assumption…" | 일치 | 같은 글 HTML |
| 31 | 2610.04433을 preprint·제출 상태로 표기 (채택 단정 없음) | 일치 | V-R4#2. 대상 파일 전부 "ICLR 2027 제출 상태" |
| 32 | 상한 2-5pt는 12쌍 중 8쌍 | 일치 | V-R4#1, cost-performance·principles 반영 |
| 33 | AHE C-12 v1(2026-04-28)부터 수록 | 일치 | V-R4#9, 5개 파일 반영 |
| 34 | C-18 Sonnet 5 부분 예외 | 일치 | V-R4#12, autonomous·reliability 반영 |
| 35 | C-24 81% 판정자 의존 | 일치 | V-R4#14, context-engineering·context-reset 반영 |
| 36 | R5-16 "don't 30개"를 임계값으로 쓰지 않음, R5-24 synthetic 한정, R5-22 sandwich 약함, R5-06 98%는 요청 단위 | 일치 | V-R5, 각 hub 반영 |
| 37 | Gemini 4 Argon deprecated, 2026-12-15 Carbon 자동 라우팅, temperature·top_p·top_k 무시 | 일치 | ai.google.dev models, prompting-strategies (연구 파일 밖, 출처 표기 있음) |
| 38 | 결정 체계 Q 번호 상호 참조 | 불일치(F1) | harness-decision-framework 본문 |
| 39 | C-09 범위 한정(ProgramBench·2모델) | 일부 누락(F4) | V-R4#7 |
| 40 | R6-18 "ICLR 2026" 채택 표기 | 미검증 단정(F5) | R6 독립 검증 없음, abstract 수준 |

## 2. Findings (심각도 순)

| ID | 심각도 | 파일 | 위치 | 문제 | 근거 | 수정안 |
|---|---|---|---|---|---|---|
| F1 | major | references/05-decision-trees/harness-decision-framework.md | Q1 "규칙 대신 테스트·hook으로 간다(Q10)", Q7 "evaluator보다 테스트다(Q10)", Q6 "계획을 파일로 외부화한다(Q13)" | 질문 내부 상호 참조가 한 칸씩 어긋나 결정 경로가 깨졌다. Q10은 "context reset", Q13은 "네이티브 장기 실행"이다. 테스트 대체는 Q9, 외부 상태는 Q12다 | 같은 파일의 ### Q9(결정론적 테스트), ### Q10(context reset), ### Q12(상태 외부화), ### Q13(네이티브 장기 실행) 제목 | Q1·Q7의 "(Q10)"을 "(Q9)"로, Q6의 "(Q13)"을 "(Q12)"로 고친다 |
| F2 | minor | references/10-domains/cost-performance.md | 원칙 8 "긴 명령마다 리마인더를 넣고 1시간 캐시를 쓰면 Opus 5.6 에서 비용이 약 20–25% 줄었다" | 서로 다른 두 측정을 한 문장으로 합쳤다. 원문에서 리마인더는 평균 시간 약 15% 단축에 비용은 "slightly raised"이고, 20-25% 비용 절감은 1시간 캐시 단독 결과다. 스킬이 경고하는 "두 수치 합치기" 오류와 같은 형태다 | Opus 5.6 가이드 L94 "cut average time by about 15 percent … slightly raised cost", L100 "the 1-hour cache cut the cost … about 20–25 percent". claude-opus-sonnet-5-6 축 5는 올바르게 분리해 둠 | "긴 명령 작업에서 1시간 캐시로 비용이 약 20–25% 줄었다(리마인더는 시간을 약 15% 줄였지만 비용은 조금 늘었다)"로 분리한다 |
| F3 | minor | references/10-domains/trust-security.md | 원칙 4 "Claude Code auto mode 는 사람이 심어 둔 위험 명령의 약 14%를 잡은 데 비해 89%를 차단했다" | 14%의 주어가 빠져 auto mode가 14%를 잡은 것처럼 읽힌다. 원 실험은 사람 검토자가 약 14%를 잡고 auto mode가 89%를 차단한 비교다 | R2:D17 "위험 명령 심기 실험에서 사람 약 14% 포착 vs auto mode 89% 차단(1,053명)" | "인위로 심은 위험 명령을 사람 검토자는 약 14% 잡았고 auto mode 는 89% 차단했다(1,053명, 인위 심기 실험이라 실제 빈도 아님)"로 고친다 |
| F4 | minor | references/10-domains/agent-orchestration.md | 원칙 2 "범용 서브에이전트는 성능을 떨어뜨렸고 태스크 특화 서브에이전트가 가장 안정적이었다 [R4:C-09, preprint]" | V-R4가 과잉 일반화로 지적한 범위 한정이 빠졌다. 같은 claim을 인용한 subagents.md·context-engineering.md는 한정어를 달았는데 이 hub만 없다. 실험 모델도 Qwen·DeepSeek 계열이다 | V-R4#7 "ProgramBench, 2개 모델(Qwen3.7-Max·DeepSeek-V4-Pro) 한정. 이 범위가 claim 문장에 빠져 있다" | 인용 괄호를 "[R4:C-09, preprint, ProgramBench·Qwen/DeepSeek 2개 모델 한정, 반복 실행 미보고]"로 바꾼다 |
| F5 | minor | references/10-domains/self-evolving-harness.md | 원칙 6 "[R6-18, ICLR 2026]", 출처 "Agentic Context Engineering, arXiv 2510.04618 (ICLR 2026, R6-18)" | 학회 채택을 확정 사실로 썼다. R6-18은 abstract 수준이고 R6에는 독립 검증 파일이 없다. 스킬 자신의 research-methodology §8 규칙("채택은 학회 기록으로. 확인 전에는 Preprint")과 2610.04433 처리 방식과도 어긋난다 | R6-eval-methods.md R6-18 행 확인범위 "abstract". harness-evaluation.md verification_note "R6 은 독립 검증 파일이 없다" | "(ICLR 2026 표기, 학회 기록 미대조)"로 낮추거나 OpenReview·학회 proceedings로 확인한 뒤 확정 표기한다 |
| F6 | minor | references/05-decision-trees/harness-decision-framework.md | Q17 "같은 정확도에서 비용이 두 배 차이 난 사례가 있다 [업계 사례 · R5-02]" | "같은 정확도"는 과장이다. 원 사례는 점수 차 6pp 이내이고 과업당 1회 실행이라 페이지 스스로 노이즈 가능성을 적었다 | R5-02 "점수 차는 6pp 이내 … 과업당 1회 실행", V-R5 R5-02 | "점수 차 6pp 이내(1회 실행)에서 과업당 비용이 약 2배 차이 난 사례가 있다"로 고친다 |
| F7 | minor | references/10-domains/cost-performance.md | 원칙 2 "쌍별로 14pt 차이(출력 상한 절단을 이어 쓰지 않는 경우)도 있었다 [R4:C-03]" | 14pt의 조건이 빠졌다. hard45 2회 실행 결과이고 pool447에서는 2pt 미만이었다 | V-R4#4 "14pt 는 hard45 2회 결과다. pool447 에서는 2pt 미만이었다" | "hard45 2회 실행에서 14pt 차이(pool447 에서는 2pt 미만)"로 조건을 붙인다 |
| F8 | minor | references/09-runtime-profiles/capability-matrix.md | "관측(OTel 등)" 행 Claude Code 셀 "미확인(이번 범위 밖)" | 같은 연구 라운드가 Claude Code OTel 이벤트·trace beta를 공식 문서로 확인했고 다른 대상 파일(observability, skill-description-tuning, enforcement-placement)이 그것을 인용한다. 매트릭스만 미확인으로 남아 서로 어긋난다 | R6-20·R6-21·R6-22(Official Doc, H). observability.md 원칙 2 | 셀을 "지원. `claude_code.skill_activated`·`subagent_completed` 등 이벤트, trace beta(`CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`) (R6-20~22)"로 채운다 |
| F9 | minor | references/09-runtime-profiles/antigravity.md · references/09-runtime-profiles/codex.md | antigravity.md "기존 코퍼스 정정 대상 (다른 파일 소유…)" 표, codex.md 관련 자료 "[[cross-harness-portability-and-steering]] — 이식 판정(일부 서술은 위 정정 대상)" | 같은 개정에서 이미 정정된 파일을 아직 정정 대상이라고 가리킨다. 독자가 정정된 현행 문서를 낡은 것으로 오인한다 | cross-harness-confusion-anti-patterns ③⑤, antigravity-skills-and-workflows-migration, cross-harness-portability-and-steering 모두 revision_note에 2026-12-27 정정 기록 있음 | antigravity.md 표 제목을 "2026-12-27에 정정 완료된 항목"으로 바꾸거나 표를 지운다. codex.md 괄호의 "일부 서술은 위 정정 대상"을 삭제한다 |
| F10 | minor | references/03-patterns/research-methodology.md | §4 확인 범위 등급 "docs-page \| 문서 페이지를 받았지만 일부만 읽었거나 잘렸다" | 연구 파일 R2·V-R2의 정의("공식 문서 .md 원문 전체를 받아 해당 절을 직접 읽음")와 반대다. 대상 파일 다수가 "docs-page 원문 대조"를 전체 원문 확인 뜻으로 인용하므로, 이 정의를 따르면 같은 표기가 문서마다 다른 확인 강도를 뜻하게 된다 | R2-anthropic.md L23 확인범위 정의, skill-description-tuning 출처 "docs-page 원문 대조: V-R2" | docs-page를 "공식 문서 페이지 원문(.md)을 받아 해당 절을 직접 읽음"으로 맞추고, 잘린 경우는 "docs-page(부분)"처럼 별도 표기한다 |

## 3. 결론

- critical 0, major 1, minor 9.
- V-R2~V-R5의 refuted·partially 항목(B1 7종, B6 대괄호 오보충, B9 정반대 효과, D2 /skill-doctor 버전, C-01 채택 표기·2-5pt 범위, C-12 v5 신규, C-18 예외, C-24 판정자 의존, R5-06·R5-16·R5-22·R5-24)은 대상 파일 전부에 정정된 형태로만 들어갔다. 2610.04433을 '채택'으로 쓴 곳은 없다.
- 파일 간 값 일관성: hook 35종, Codex hook 14개, 동시 서브에이전트 64/32, 중첩 3층, description 1,536자(스펙 경로 1,024자), /skill-doctor 버전 충돌 표기 모두 대상 파일 사이에서 같은 값이었고 1차 출처와도 일치했다.
- 대상 파일이 인용한 claim ID는 모두 연구 표에 실재했다(누락 0건).
