---
name: harness-design-principles
topic: 하네스 설계의 핵심 원리 14개 — 정의, 근거, 적용 한계, 원리끼리 긴장하는 지점
category: 01-fundamentals
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: Anthropic 공식 문서·블로그(Fable 5.2 프롬프팅 가이드, 2026-12-16 Rethinking Claude Code best practices) · OpenAI 프롬프트 가이드 · arXiv preprint 다수 · 업계 사례(연구 R2·R3·R4·R5, 검증 V-R2·V-R4·V-R5)
tags: [principles, progressive-disclosure, model-adaptability, measurement, minimal-intervention, environment, enforcement]
status: active
verification_note: 원리 자체는 설계 판단이다. 각 원리의 근거 수치는 대부분 벤더 내부 테스트이거나 preprint이며, 독립 재현된 것은 드물다. 수치를 인용할 때는 옆의 근거 유형을 함께 옮긴다.
revision_note: 2026-12-27 감사 반영: listing 1% 수치를 claude-code 링크로 바꿨다(A2#5).
---

# 하네스 설계 원리

## 핵심 한 줄
하네스는 "모델이 혼자 못 하는 것"에 대한 가정의 묶음이다. 그래서 원리 14개는 결국 하나로 모인다. 가정을 명시하고, 가장 좁고 결정론적인 수단으로 구현하고, 모델과 런타임이 바뀌면 다시 재서 뺀다.

## 원리를 읽는 법

원리마다 정의, 근거, 적용 한계를 적었다. 근거 표기의 claim ID(예: R2:B6)는 이번 고도화 연구 산출물(`evidence/harness-engineering-20261227/research/`)의 행 번호다. 독립 검증(V-R*)에서 정정된 claim은 정정된 내용으로만 썼다. 원리를 실제 결정으로 옮기는 질문 목록은 [[harness-decision-framework]]에 있다.

## A. 컨텍스트 경제

### 1. Progressive Disclosure
- 정의: 처음에는 무엇이 있는지만 보이고, 필요할 때 본문을, 더 필요할 때 세부 자료를 연다.
- 근거: Agent Skills 스펙은 메타데이터를 스킬당 약 100토큰으로 잡고 본문과 번들을 단계적으로 로드한다 [공식 문서 · platform.claude.com Agent Skills overview · 2026-12-27 확인, R1b:C04]. Augment 내부 eval에서 지시 파일이 참조하지 않은 `_docs/`는 10% 미만만 읽혔다 [업계 사례, 벤더 내부 · R5-16]. 링크가 없으면 공개 단계 자체가 끊긴다는 뜻이다.
- 한계: Vercel 자체 eval(2026-01, 모델 미기재)에서는 상시 문서 인덱스가 스킬보다 높았다 [업계 사례 · R5-14]. 반드시 알아야 할 지식은 상시 지도에서 링크하고, 절차만 스킬로 미룬다.

### 2. Lazy Loading
- 정의: 도구 정의, 스킬 본문, 경로별 규칙처럼 쓰일지 모르는 것은 쓰일 때 불러온다.
- 근거: Tool Search의 `defer_loading`(Anthropic API, OpenAI Responses API 모두 제공) [공식 문서 · R2:D19, R3:D4]. Factory Droid 1.0은 처음 보내는 도구를 11개에서 2개로 줄이고 나머지를 on-demand로 불렀다 [업계 사례, 벤더 자체 보고 · R5-06]. Codex CLI 0.176.0부터 초기 스킬 목록에 description을 넣지 않는다 [공식 문서 · R3:C5].
- 한계: 매번 지켜져야 하는 규칙은 지연 로딩하면 안 된다. compaction은 디스크에서 다시 읽을 수 없는 규칙부터 잃는다 [preprint · 2610.31778, R4:C-24]. Claude Code는 compaction 뒤 루트 CLAUDE.md는 디스크에서 다시 읽지만 path-scoped rules와 하위 CLAUDE.md는 on-demand로만 다시 읽는다 [공식 문서 · R2:D13].

### 3. Small Initial Context
- 정의: 세션마다 상주하는 토큰(시스템 프롬프트, CLAUDE.md, 스킬 목록, 도구 정의)을 작게 유지한다.
- 근거: Claude Code 공식 권고는 CLAUDE.md 파일당 200줄 미만이다 [공식 문서 · code.claude.com memory, R1b:C08]. OpenAI Codex 팀은 큰 단일 AGENTS.md가 실패해 약 100줄짜리 목차로 바꿨다 [업계 사례 · R3:H3]. 같은 모델에서 하네스 사이 비용 차가 3배에서 4배까지 벌어졌고, 원인 하나가 매 step 보내는 preamble 크기(Claude Code 16.6k, OpenCode 7.0k, mini-SWE-agent 0.8k 토큰)였다 [preprint · 2610.04433, R4:C-02].
- 한계: "작게"가 모든 축에서 맞지는 않다. Factory는 도구 정의를 줄이면서 시스템 프롬프트는 늘렸다 [R5-06, 수치는 [[harness-lightening-and-removal]]]. 축별로 판단한다.

### 4. Accurate Routing
- 정의: 올바른 스킬·도구·reference가 올바른 순간에 선택되게 한다. 라우팅 실패는 지식이 없는 것과 같다.
- 근거: Claude Code 스킬 목록 예산은 컨텍스트 창에 비례하는 고정 비율이고(현행 값은 [[claude-code]]), 넘치면 가장 덜 쓴 스킬부터 description이 빠진다 [공식 문서 · R2:D1, V-R2 확인]. 트리거율은 `claude plugin eval`이나 skill-creator의 should-trigger/near-miss 세트로 잴 수 있다 [공식 문서·OSS · R6-01, R6-08].
- 한계: description 튜닝은 런타임마다 이식되지 않는다. Codex CLI 기본값은 name과 위치만 보여 주므로 이름 자체가 트리거 신호가 된다 [R3:C5]. plugin eval 실행은 개인·프로젝트 설정을 로드하지 않아 실제 경쟁 스킬 환경을 재현하지 못한다 [R6-05].

## B. 근거와 이력

### 5. Evidence-based
- 정의: 하네스 결정은 근거 유형, 발표일, 적용 모델, 적용 런타임을 붙인 주장 위에서 한다.
- 근거: 같은 주제에서 2025년 문장과 2026년 문장이 반대 방향을 가리킨 사례가 있다 [[harness-component-stress-test]]. 이번 연구에서도 저자 표기의 "ICLR 2027 채택"이 OpenReview 공개 기록상 제출 상태였다 [V-R4]. 2차 글이 1차 출처의 서로 다른 두 수치를 합친 사례도 있었다 [V-R5:R5-05].
- 한계: 사용자 셋업에 맞는 외부 근거는 대개 없다. 그때는 내부 경험 규칙으로 쓰고 `volatility: internal`로 표시한다. 근거 분류 절차는 [[research-methodology]].

### 6. Measurable Effectiveness
- 정의: 하네스 변경의 효과는 재실행을 포함한 측정으로 판단하고, 정확도와 비용을 함께 본다.
- 근거: 성숙한 코딩 하네스 3종을 같은 모델에서 바꿔 보니 결과가 뒤집힌 비율이 재실행 노이즈와 같았다(hard45 중앙값 13% 대 13%, 모델 교체는 26%). 45태스크로는 13pt 차이도 절반만 검출됐다 [preprint, ICLR 2027 제출 상태 · 2610.04433, R4:C-01, V-R4]. Schmid의 하네스 4종 비교는 점수 차 6pp 이내였고 1회 실행이라 노이즈일 수 있었다. 차이는 토큰과 비용에서 났다 [업계 사례 · R5-02].
- 한계: 같은 논문에서도 "상한 2pt에서 5pt"는 12쌍 중 8쌍에만 해당한다 [V-R4]. 개인 하네스는 큰 eval을 돌릴 수 없으므로 작은 표본, 사용 로그, 재실행 2회에서 3회로 근사한다. 벤치마크 점수를 실사용 성능으로 옮기지 않는다 [[benchmark-score-credulity]].

### 7. Historical Preservation
- 정의: 낡은 주장은 지우지 않고 `superseded`·`historical`로 남기며 현재 정본을 가리킨다.
- 근거: 날짜 없는 인용은 오독을 낳는다 [[vendor-narrative-provenance]]. git이 이력을 보존하므로 정본은 제자리에서 고치고 `revision_note`를 남긴다(라이브러리 유지보수 규칙).
- 한계: 역사 자료가 현재 답으로 라우팅되면 해롭다. superseded 문서는 반드시 `superseded_by`를 가진다.

### 8. Anti-pattern Awareness
- 정의: 이미 알려진 실패 형태를 먼저 대조한다.
- 근거: 하네스 비대, 완료 검증 실패, 평가 무결성, 낡은 가정 같은 실패는 반복된다. 계열별 정리는 [[harness-bloat-family]], [[completion-verification-family]], [[stale-assumption-family]]에 있다.
- 한계: 안티패턴 목록을 그대로 프롬프트에 붙이면 그 자체가 비대해진다. 목록은 reference에 두고 진단할 때만 연다.

## C. 개입 방식

### 9. Separation of Knowledge and Enforcement
- 정의: 판단을 돕는 지식은 skill·reference에, 반드시 일어나야 하는 일은 hook·권한·CI에 둔다.
- 근거: Anthropic 공식 조향 가이드는 "Use hooks for anything that should happen deterministically"라고 쓴다 [공식 블로그 · 2026-06-18, [[steering-mechanisms-official]]]. 2026-12-16 블로그는 "A never or always in your CLAUDE.md is still up to the model"이라며 정말 깨지면 안 되는 것은 deny rule, hook, CI check로 옮기라고 한다 [공식 블로그 · R2:B6, V-R2 정정 반영]. 하네스 자기개선 실험에서 held-out으로 전이된 편집은 재시도·테스트 재실행을 강제하는 control-flow guard였고, 열린 검증 프롬프트는 전이되지 않았다 [preprint · 2612.41450, R4:C-11]. 규칙이 요약에 남아 있어도 compaction 뒤 위반률은 전체 컨텍스트의 2.6배였다 [preprint · 2611.03223, R4:C-25].
- 한계: hook은 FP 비용과 노이즈가 있다. 진행을 멈추게 하는 검증 조건은 자율 작업을 막을 수 있다 [공식 문서, Fable 5.2 가이드 · R2:B4]. 배치 판단은 [[enforcement-placement-and-promotion]].

### 10. Minimal Necessary Intervention
- 정의: 실패 모드를 이름 붙여 관찰한 뒤에만 구성요소를 넣고, 그 실패를 막는 가장 좁은 수단을 고른다.
- 근거: Fable 5 가이드는 "Skills developed for prior models are often too prescriptive"라고 쓴다 [공식 문서 · R2:B2]. OpenAI 내부 코딩 에이전트 eval에서 더 짧은 시스템 프롬프트가 점수 10%에서 15% 상승, 토큰 41%에서 66% 감소를 보였다(벤더 스스로 방향성 수치라고 단서) [공식 문서, 벤더 내부 · R3:O4]. 멀티에이전트 260구성 연구에서 SWE-bench Verified는 모든 MAS 구성에서 성능이 떨어졌다 [preprint · 2512.08296, V-R5].
- 한계: 이 원리는 안전장치를 빼라는 뜻이 아니다. 줄이는 대상은 인지 보조용 산문이고, 결정론적 게이트는 줄이지 않는다(원리 11과 함께 읽는다).

### 11. Environment over Instruction
- 정의: 같은 제약을 산문으로 부탁하기보다 환경(샌드박스, deny rule, 테스트, 린터 메시지, CI, 격리된 실행 환경)으로 만든다.
- 근거: 2026-12-16 블로그는 지시를 걷어내는 동시에 되돌릴 수 없는 것은 deny rule·sandbox로, 검사는 별도 세션 리뷰로 옮기라고 한다 [공식 블로그 · R2:F3]. OpenAI는 커스텀 린터 오류 메시지에 수정 지시를 넣는다 [업계 사례 · R3:H4]. Stripe는 프로덕션과 인터넷에서 격리된 devbox를 근거로 사람 확인 없이 실행하고 CI는 최대 2회로 묶는다 [업계 사례 · R5-09]. 경량화 사례들은 공통으로 인지 보조를 지웠고 결정론적 게이트는 남겼다 [R5 종합].
- 한계: 환경 구축 비용이 크다. 환경 품질이 전제다. Vercel d0의 도구 축소는 잘 정돈된 semantic layer를 전제로 했다 [R5-13]. 환경 장치도 런타임 사이에서 의도치 않게 실행될 수 있다. Grok Build는 Claude Code hook 설정을 기본으로 읽는다 [공식 문서 · R3:X11, 신뢰 단계 적용 범위는 V-R3 부분 정정].

## D. 적응과 조합

### 12. Model Adaptability
- 정의: 모델 특성에 묶인 규칙은 모델 프로파일로 분리하고, 모델이 바뀌면 다시 잰다.
- 근거: Anthropic은 "Every component in a harness encodes an assumption about what the model can't do on its own"이라고 쓴다 [공식 엔지니어링 · 2026-03-24]. Fable 5.2 가이드는 이전 모델용 지시 7종(상시 위임 지시, 모델에 보이는 토큰 예산, 이전 턴을 고치는 하네스 코드, "treat that answer as done" 줄, 덜 생각하라는 지시, 문체 규칙, 누적된 규칙·메모)이 비용을 올리거나 부작용을 내거나 효과가 없었다고 쓴다 [공식 문서 · R2:B1, V-R2에서 7종으로 정정]. 같은 검증 규칙도 모델 따라 방향이 갈린다. Haiku 5.5는 low·medium에서 검증 없이 완료를 보고해 검증 문단을 추가하라고 하고 [R2:A6], Fable 5.2는 불필요한 정지 조건을 줄이라고 한다 [R2:B4]. effort 수준도 모델마다 사고량이 달라 다시 재야 한다 [R2:C1]. OpenAI도 모델 전환 때 지시를 한 묶음씩 빼고 같은 eval을 다시 돌리라고 한다 [공식 문서 · R3:O3].
- 한계: 근거 대부분이 벤더 내부 테스트다. "같은 문구가 모델별로 정반대 효과"라는 주장은 검증에서 반박됐다. 효과 방향은 같고 정도가 달랐다 [V-R2:B9]. 모델 특성과 런타임 기능을 한 문서에 섞지 않는다. 모델별 사실은 [[claude-fable-5-2]], [[claude-haiku-5-5]], [[claude-opus-sonnet-5-6]]에 있다.

### 13. User-specific Adaptation
- 정의: 사용자의 실제 비용 구조(개입 시간, 토큰 예산, 실패 비용)에 맞춰 판단하고, 내부 규칙은 내부 규칙이라고 표시한다.
- 근거: 업계 관행은 전제 조건과 함께 온다. OpenAI의 에이전트 간 리뷰는 원문 스스로 "저처리량 환경에서는 무책임하다"고 단서를 단다 [R3:H8]. Stripe의 확인 없는 실행은 격리가 전제다 [R5-09].
- 한계: 내부 경험 규칙을 일반 원리로 승격하지 않는다. 내부 규칙은 사용 데이터가 바뀌면 다시 본다.

### 14. Cross-domain Composition
- 정의: 하나의 결정이 컨텍스트, 도구, 강제, 평가 영역에 걸치면 hub 하나와 결정 트리 한두 개를 조합해 답한다.
- 근거: 하네스 구성요소의 효과는 비가산적이다. 단일 교체 이득의 합이 전체 조합 이득과 맞지 않았다 [preprint · 2604.25850, 2609.32459, R4:C-10]. 따로 잰 효과를 더해서 예측하지 말고 조합 상태로 다시 잰다.
- 한계: 많이 열수록 컨텍스트가 커진다. 아키텍처 질문도 hub 1개, 결정 트리 1개에서 2개, 프로파일 1개를 기본 상한으로 둔다.

## 원리끼리 긴장하는 지점

| 긴장 | 해소 규칙 |
|---|---|
| Minimal Intervention 대 Separation·Environment | 줄이는 대상은 산문 지시와 인지 보조다. 결정론적 게이트(deny rule, sandbox, CI, 별도 리뷰)는 오히려 늘린다 [R2:F3, R5 종합]. "하네스 축소" 서사를 게이트 제거로 읽지 않는다. |
| Small Initial Context 대 Accurate Routing | description을 줄이면 트리거가 약해질 수 있다. 줄인 뒤 트리거 eval로 확인한다. 드물게 쓰지만 꼭 걸려야 하는 스킬은 description보다 상시 지도 포인터로 보장한다. |
| Lazy Loading 대 규칙 유지 | on-demand 규칙은 compaction 뒤 사라질 수 있다. 항상 지켜야 할 규칙은 재로드 경로(루트 지시 파일)나 hook에 둔다. |
| Separation(강제) 대 자율성 | 완료 선언을 막는 게이트는 유지하고, 진행을 멈추는 정지 조건은 필요한 것만 남긴다 [R2:B4]. |
| Measurable Effectiveness 대 User-specific Adaptation | 개인 하네스는 통계적으로 충분한 eval이 어렵다. 측정 못 한 결정은 내부 경험 규칙으로 표시하고 재검토 조건을 붙인다. |
| Model Adaptability 대 Historical Preservation | 모델별 사실은 빨리 낡는다. `volatility: model`로 표시하고 모델 출시 때 재검증한다. 지우지 말고 historical로 넘긴다. |

## 적용하지 말아야 할 조건
- 원리를 점수표처럼 합산해 결정하지 않는다. 결정은 [[harness-decision-framework]]의 조건부 규칙으로 한다.
- 원리 하나를 근거로 안전장치(파괴적 명령 차단, 권한, 격리)를 빼지 않는다.

## 관련 자료
- [[harness-decision-framework]] — 원리를 질문 17개의 조건부 규칙으로 옮긴 결정 체계
- [[enforcement-placement-and-promotion]] — Separation·Environment 원리의 배치 방법론
- [[harness-lightening-and-removal]] — Minimal Intervention·Model Adaptability의 제거 절차
- [[harness-structure-vs-prose]] — 구조가 산문보다 전이된다는 학술 근거
- [[progressive-disclosure]] — 원리 1의 패턴 정본
- [[harness-concept]] — 하네스 정의

## 출처
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, 원문 대조 V-R2)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (2026-12-27 확인, 원문)
- https://www.anthropic.com/engineering/harness-design-long-running-apps (판정 원칙 verbatim, 기존 코퍼스)
- https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md (원문 대조 V-R3)
- arXiv 2610.04433, 2612.41450, 2611.03223, 2610.31778, 2604.25850, 2609.32459, 2512.08296 (모두 preprint, 본문 또는 초록 대조 V-R4·V-R5)
- 업계 사례: factory.com/news/frontier-harness, stripe.dev Minions 1부, openai.com/index/harness-engineering, ai.engineer Schmid 토크 페이지 (원문 대조 V-R5)
