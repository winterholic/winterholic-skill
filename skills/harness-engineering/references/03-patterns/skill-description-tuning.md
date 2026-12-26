---
name: skill-description-tuning
topic: 스킬 트리거 설계와 측정 — pushy는 보편 원칙이 아니라 측정으로 정하는 변수
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: Claude Code Skills 문서(listing 예산) · Anthropic skill-creator 플러그인 · Prompting best practices · Codex Build skills 문서 · 내부 routing eval 2026-12-27
tags: [skill, description, triggering, over-trigger, under-trigger, eval, precision-recall, portability, korean]
status: revised-2026-12-27
revision_note: "pushy + 키워드 나열"을 보편 원칙에서 내리고 공식 출처 충돌(skill-creator pushy 권고 vs Opus 4.5+ 과잉 트리거 경고)을 병기했다. Claude Code listing 1%·1,536자 예산, Codex 0.176.0 description 미노출, plugin eval 기반 precision/recall 측정법, 이 스킬 자신의 내부 실측(recall 0.59)을 추가했다. pushy 출처를 "사용자 운영 관행"으로 적었던 오귀속을 정정했다. 2026-12-27 감사 반영: listing 1%·1,536자를 기준 버전과 함께 1회만 남기고 claude-code로 링크했다(A2#5).
verification_note: 공식 문서 claim은 연구 단계 독립 검증(V-R2·V-R3) 통과분만 썼다. skill-creator의 pushy 문구가 어느 모델 기준인지는 원문이 밝히지 않는다. 내부 실측은 단일 실험이고 격리 환경이다.
---

# Skill Description Tuning

## 핵심 한 줄
description을 얼마나 강하게 쓸지는 원칙이 아니라 **측정할 변수**다. 공식 출처끼리 under-trigger(그래서 pushy하게)와 over-trigger(그래서 완화하라)로 갈리므로, should/should-not 세트로 precision·recall을 재고 실패한 쪽만 고친다. description은 상주 비용이 있고 런타임마다 노출 방식이 달라서, 이식성이 필요한 스킬은 description에 기대지 않는 설계가 필요하다.

> 근저 이론: [[context-rot-length-vs-performance]]. description은 형식 민감도와 길이 비용 둘 다의 영향권이다.

## 1. 공식 출처가 서로 다르게 말한다

| 쪽 | 내용 | 적용 범위 |
|---|---|---|
| 과소 트리거 → pushy | skill-creator: "currently Claude has a tendency to 'undertrigger' skills … make the skill descriptions a little bit 'pushy'" [Official Doc(Anthropic 저작 플러그인) · R1a:C4 · 2026-12-27] | "currently"라고만 쓰고 모델을 밝히지 않는다 |
| 과잉 트리거 → 완화 | "If your prompts were designed to reduce undertriggering on tools or skills, these models might now overtrigger. The fix is to soften any aggressive language." "If in doubt, use [tool]"도 과잉 트리거를 부른다 [Official Doc · R1a:C6, R2:B7] | Opus 4.5/4.6 세대에서 측정. 5.x 모델에 그대로 적용된다는 근거는 없다 |
| 같은 방향의 후속 | Opus 5.5 이후 "If you keep pushing newer models as hard as before, it can even work against you" [Official Eng/Blog · R2:B5]. Fable 5용 가이드는 이전 모델용 스킬이 "too prescriptive"일 수 있다고 쓴다 [Official Doc · R2:B2] | 최신 모델 일반 권고. 효과 수치 없음 |
| 산업 사례 | Amp는 2026-05 개편에서 "models now invoke skills reliably"를 이유로 사용자 호출형 스킬을 제거했다 [Industry Case · R5:R5-15] | 벤더 자사 판단, eval 수치 미공개 |

판단: 둘 중 하나를 고르는 문제가 아니다. 모델 세대와 스킬 위치(목록 안 의미 영역인가, 바깥인가)에 따라 실패 방향이 달라진다. 아래 내부 실측도 한쪽만 보여준다.

## 2. description의 상주 비용과 런타임 차이

- **Claude Code listing 예산.** 목록 예산은 모델 컨텍스트 창에 비례한다(2026-12-27, v2.1.352 기준 1%·항목당 1,536자, 현행은 [[claude-code]]). 넘치면 "drops descriptions starting with the skills you invoke least". 항목당 `description`+`when_to_use` 합계도 상한에서 잘린다(`skillListingMaxDescChars`로 조정). 저우선 스킬은 `skillOverrides`에 `"name-only"`를 줄 수 있다 [Official Doc · code.claude.com/docs/en/skills · R2:D1, V-R2 #10 confirmed · 2026-12-27].
  - 함의: 드물게 쓰지만 꼭 걸려야 하는 스킬이 가장 먼저 description을 잃는다. 이런 스킬은 description 강화보다 예산 조정, `name-only` 해제, CLAUDE.md 포인터 같은 구조로 보장한다. 이 사용자 환경에서 실제로 넘치는지는 미측정이다(확인 필요).
  - 항목당 상한 안이라도 핵심 용례를 앞에 둔다. 1,024자는 API·Agent Skills 스펙 경로의 한도다. 여러 런타임에 배포할 스킬이면 1,024자를 지킨다 [R1a:C3].
- **Codex CLI 0.176.0부터** 초기 스킬 목록에 description을 넣지 않고 name과 위치만 넣는다. 목적은 "prevent unrelated descriptions from triggering a skill". 작업 내용이 description에만 있으면 이름을 작업형으로 바꾸라고 권한다(`release` → `write-release-notes`). `omit_skill_descriptions = false`로 되돌린다 [Official Doc · learn.chatgpt.com build-skills · R3:C5, V-R3 confirmed]. 같은 OpenAI 안에서도 Responses API는 description을 보여준다(R3:C6).
  - 함의: description 튜닝은 Claude Code 고유 최적화다. 교차 런타임 스킬은 **이름 자체를 트리거 신호**로 설계한다. 런타임별 표는 [[capability-matrix]].
- **필드 분리.** Claude Code는 `when_to_use`(트리거 문구 분리), `paths`(파일 경로 트리거), `disable-model-invocation`, `user-invocable`를 인식한다. Agent Skills 스펙은 미인식 필드를 오류로 처리하므로 이식 대상 스킬은 스펙 필드만 쓴다 [R1a:C3]. 런타임 세부는 [[claude-code]].

## 3. 설계 변수

| 변수 | 판단 기준 |
|---|---|
| 키워드 나열 vs 의미 서술 | 키워드는 목록 안 표현의 precision을 올리지만 목록 밖 의미 영역을 놓친다. 내부 실측에서 놓친 질의는 대부분 키워드를 안 쓴 자연 발화였다. "이 스킬이 맡는 결정의 종류"를 한 문장으로 먼저 쓰고 키워드는 보조로 둔다 |
| 언어 | 한국어 키워드 위주 description은 영어 질의를 놓쳤다(아래 실측). 사용 언어가 섞이면 의도 문장을 두 언어로 쓴다. 키워드 번역 나열보다 의도 문장이 싸다 |
| explicit vs implicit | 슬래시 명시 호출은 description과 무관하게 걸린다(실측 explicit 2/2). 부작용이 큰 스킬은 `disable-model-invocation`으로 명시 호출 전용으로 두는 편이 over-trigger 관리보다 싸다 |
| SKIP 키워드 | 인접 스킬과 겹치는 표현에서 오발동이 관측될 때만 넣는다. 관측 없이 넣으면 상주 비용만 는다 |
| 스킬 간 경쟁 | 경쟁은 description 문구보다 경계 정의 문제다. near-miss 질의가 어느 스킬로 새는지 혼동 행렬로 본다 |

**통합·분리 조건.** 두 스킬이 같은 near-miss 질의를 서로 가져가고 경계 문장을 고쳐도 혼동이 줄지 않으면 통합을 검토한다. 한 스킬이 서로 무관한 의도 여러 개를 description 하나로 덮다가 recall이 의도별로 크게 갈리면 분리를 검토한다. 둘 다 같은 eval 세트로 전후를 비교해서 정한다.

## 4. 측정법

1. **세트 구성.** should-trigger와 should-not-trigger를 함께 만든다. skill-creator는 쿼리 20개, should-trigger 8~10개를 권하고 near-miss negative가 가장 가치 있으며 너무 쉬운 negative는 쓰지 말라고 한다 [OSS Implementation(vendor) · R6:R6-08]. 키워드 포함 질의와 키워드를 피한 자연 발화, 짧은 질의, 다른 언어 질의를 섞는다.
2. **분할.** skill-creator 루프는 60% train / 40% held-out, 쿼리당 3회, 최대 5회 반복이고 test 점수로 고른다 [R6:R6-09]. test로 고르면 test가 validation이 되어 독립 holdout이 사라진다. dev(수정용)와 holdout(채택 판정 1회)을 나누고, description 작성자는 holdout 원문을 보지 않는다 [Hypothesis · R6 충돌 C3].
3. **도구.** `claude plugin eval`(v2.1.269+)은 케이스당 기본 3회, with/without arm, `tool_used: Skill` grader로 트리거율을 재고 임계 미달이면 exit 1을 낸다. 호출 금지 검사는 `arm: both`와 `min:0, max:0`으로 쓴다 [Official Doc · code.claude.com/docs/en/plugin-evals · R2:D3, R6:R6-01·02, V-R2 #12 confirmed].
   - 격리 주의: 각 run은 임시 HOME에서 돌아 개인·프로젝트 설정이 로드되지 않는다 [R6:R6-05]. 경쟁 스킬이 없는 진공에서 잰 recall은 실사용을 과대평가할 수 있으므로 인접 스킬 스텁을 플러그인에 동봉한다.
   - 비용은 실제 과금이고 별도 세션을 띄운다. 실행 전에 사용자 승인을 받는다.
4. **지표.** precision, recall, 쿼리별 trigger rate, 혼동 행렬. 운영 보조 신호로 OTel `claude_code.skill_activated`의 `invocation_trigger`(user-slash / claude-proactive)를 쓸 수 있다. 사용자 스킬 이름은 `OTEL_LOG_TOOL_DETAILS=1` 없이는 가려진다 [Official Doc · R6:R6-20].
5. **모델 전환 시 재평가.** 모델을 바꾸면 같은 세트로 다시 잰다. 공식 3곳이 모델 교체를 하네스 재감사 시점으로 든다 [R2:B1·B5·F3]. 트리거 경향은 모델 세대마다 달라졌다(1절).
6. **압축 실험.** description을 줄이려면 같은 dev 세트에서 줄인 판과 원판의 recall·precision을 비교하고, holdout으로 1회 확인한다. listing 예산 압박이 있는 환경에서만 의미가 크다.

## 5. 사례 — 이 스킬 자신의 실측 (2026-12-27)

- **조건.** 기존 description(915자, 한국어 키워드 나열형). 모델 sonnet, Claude Code 2.1.352, `claude plugin eval`, dev 28문항(should 16, should-not 12) × 2회. 경쟁 스텁은 인접 스킬 10개(skill-creator, skills-estimate, agentic-architecture, agent-delegation, config-gc, skill-comply, handoff, prompt-caching-strategy, verification-before-completion, loop-design-check). 비용 약 4.94 USD [Internal Experiment · evidence/harness-engineering-20261227/evals/routing-old-sonnet-dev.json].
- **결과.** precision 1.00, recall 0.59(TP 19 / FN 13 / FP 0 / TN 24, run 단위).
- **놓친 유형.** 조기 종료 방지 질문, 스킬 효과 측정 질문, 영어 질의 3건(1건은 2회 중 1회만 발동), 짧은 질의("이 훅 구조 괜찮을까?"). description 오발동을 묻는 질문 1건도 놓쳤다.
- **해석.** 최신 모델에서도 키워드 목록 밖의 의미 영역은 under-trigger했다. 목록 안에서는 과잉 발동이 없었다. 1절의 두 공식 입장 중 하나를 고르는 근거가 아니라, 실패가 "목록 밖"에 몰린다는 관찰이다.
- **한계.** 단일 실험이고 run이 2회뿐이다. 격리 환경에 인접 스킬 10개만 두었으므로 실제 70여 개 스킬과의 경쟁은 재현하지 않았다. holdout은 아직 보지 않았다.
- **개정 후 결과.** (추후 기록: 개정 description의 dev·holdout precision/recall, 같은 모델·버전·경쟁 스텁 조건)

## 적용하지 말아야 할 조건

- 측정 없이 "Claude는 under-trigger한다"를 전제로 description을 키우지 않는다. 상주 비용과 over-trigger 위험이 함께 는다.
- Codex 등 description을 초기 목록에 넣지 않는 런타임용 스킬에 이 튜닝을 그대로 쓰지 않는다.
- 트리거 eval 결과를 스킬 품질(결과 개선) 근거로 쓰지 않는다. 트리거와 효과는 별개이고, 효과는 with/without Δ로 따로 본다.

## 관련 자료
- [[skills]] — 스킬 메커니즘·필드·수명주기 canonical
- [[progressive-disclosure]] — listing 예산과 단계 로드
- [[description-bloat]] — description 비대 안티패턴
- [[two-instance-skill-authoring]] — fresh 인스턴스 관찰과 trigger eval
- [[caveman-evolution]] — 키워드 나열형 description의 사용자 사례(2026-05 기준)
- [[harness-evaluation]] — 하네스 평가 방법 hub
- [[capability-matrix]] — 런타임별 스킬 노출 방식

## 출처
- https://code.claude.com/docs/en/skills §Skill descriptions are cut short (2026-12-27, docs-page 원문 대조: V-R2)
- https://code.claude.com/docs/en/plugin-evals (2026-12-27, docs-page)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (2026-12-27, full)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16 게시, 2026-12-27 full)
- claude-plugins-official skill-creator SKILL.md L67, "Description Optimization" 절 (로컬 사본, 디렉터리 최종 커밋 2026-12-18, full)
- https://learn.chatgpt.com/docs/build-skills.md (Codex, 2026-12-27, docs-page)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1a C3·C4·C6, R2 B2·B5·B7·D1·D3, R3 C5·C6, R5 R5-15, R6 R6-01·02·05·08·09·20
