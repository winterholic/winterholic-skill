---
name: harness-bloat-family
topic: 하네스 비대 계열 안티패턴 8종(Harness Bloat부터 Duplicate Knowledge까지)의 정의·탐지·처방·반작용
category: 04-anti-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: 연구 라운드 2026-12-27 claim 표(R2·R3·R4·R5, V-R2·V-R4·V-R5 검증 반영) + 기존 04-anti-patterns + 내부 사례(공개용 일반화)
tags: [anti-pattern, bloat, prompt, skills, tools, context, hooks, stale-reference, duplication]
status: active
verification_note: 학술 수치는 전부 preprint다(2610.04433의 ICLR 2027 표기는 OpenReview상 제출 상태). 업계 수치는 단일 실행·소표본이 많아 방향 신호로만 쓴다.
revision_note: 2026-12-27 감사 반영: §3 'train/test로 나눠 test 점수로 고른다'를 train·select·잠긴 holdout 3분할로 정정. §6 차단형 hook을 비가역으로만 좁힌 처방과 공식 문서 인용의 '만'을 고쳤다. 공통 판단의 게이트 유지 명제를 '조사한 사례 다수'로 낮췄다. hook 이벤트 수는 [[claude-code]] 링크로 바꿨다.
---

# 하네스 비대 계열 (Harness Bloat Family)

## 핵심 한 줄
하네스 부품은 넣을 때보다 뺄 때 근거가 없어서 쌓인다. 비대의 비용은 주로 정확도가 아니라 토큰·지연·간섭으로 나타나므로, 정확도만 보면 비대를 놓친다.

## 계열 공통 판단
- 같은 모델에서 하네스를 바꿔도 결과는 재실행만큼만 뒤집혔고, 크게 달라진 것은 비용이었다 [R4:C-01·C-02, preprint]. 그래서 비대 판정의 1차 지표는 토큰·과업당 비용·지연이다.
- 반대 방향도 있다. 약한 모델에서는 planning·typed tool이 생존 장치였다 [R4:C-07·C-08]. "모두 줄인다"는 보편 법칙이 아니다 [R5-06].
- 조사한 경량화 사례 다수는 인지 보조 장치(도구 목록, 사용법 규칙, 리셋)를 지우고 결정론적 게이트(lint, CI 상한, loop guard)는 남겼다 [R5 요약 3]. 승인 프롬프트는 Amp·Stripe처럼 지운 사례가 있고 Stripe는 격리가 전제였다 [R5-15, R5-09]. 이 구분이 계열 전체의 처방 기준이다.
- 제거 절차의 정본은 [[harness-lightening-and-removal]], 부품별 스트레스 테스트는 [[harness-component-stress-test]]다.

## 1. Harness Bloat (계열 총칭)
| 필드 | 내용 |
|---|---|
| 정의 | 상시 지시·도구·스킬·hook·서브에이전트가 효과 측정 없이 누적되어 비용과 간섭이 이득을 넘는 상태 |
| 발생 조건 | 실패 1건마다 부품을 하나씩 추가하고, 추가 이유와 날짜를 남기지 않는다. 모델 교체 뒤 재감사가 없다 |
| 탐지 증상 | 요청마다 보내는 preamble이 커진다. 같은 과제의 토큰이 세대마다 늘어난다. 어떤 줄이 왜 있는지 아무도 모른다 |
| 근본 원인 | 추가는 즉시 보상받고 제거는 회귀 위험만 보인다. 부품별 효과 측정 수단이 없다 |
| 모델·런타임 조건 | 강한 모델일수록 부품의 한계 이득이 작다 [R4:C-09]. 런타임 preamble 자체가 16.6k·7.0k·0.8k 토큰으로 갈렸다 [R4:C-02] |
| 실제 비용 | 하네스 간 비용 차가 같은 모델에서 10% 미만부터 3~4배까지 벌어졌다 [R4:C-02]. 하네스 확장만으로 이전에 풀던 과제를 잃었다 [R4:C-15] |
| 방지 | 부품마다 추가 이유·날짜·대상 모델을 기록한다. 추가 전에 비용 지표를 함께 잰다 |
| 해결 | 한 번에 한 묶음씩 빼고 같은 eval을 다시 돌린다 [R3:O3, OpenAI 가이드]. 절차는 [[harness-lightening-and-removal]] |
| 부작용 | 과잉 삭제로 결정론적 게이트까지 사라지거나 약한 모델이 무너진다 [R4:C-07] |
| 결정 reference | [[harness-decision-framework]] · [[harness-lightening-and-removal]] · [[cost-performance]] |
| 근거·사례 | R4:C-01·C-02·C-15, R5-02(정확도 6pp 이내, 토큰 39% 차, 1회 실행), R2:F1(시스템 프롬프트 80% 이상 축소는 "for more advanced models" 한정, 고객 사례 서술) |

## 2. Prompt Over-specification
기존 [[rule-over-enforcement]](강도 축)와 [[iron-laws-pattern]]이 세부를 맡는다. 여기에는 신규 근거와 판정 기준만 둔다.

| 필드 | 내용 |
|---|---|
| 정의 | 판단이 필요한 영역을 절대 규칙·대문자 강조·세부 절차로 고정하는 것 |
| 발생 조건 | 이전 모델의 실수를 막으려던 문구가 남아 있다. 사고 사례마다 never/always가 하나씩 붙는다 |
| 탐지 증상 | 규칙 범위 밖 상황에서 경직된 행동을 한다. 사용자가 "규칙 넣으면 둔해진다"고 느낀다 |
| 근본 원인 | 산문 규칙이 강제력을 가진다는 착각. 원문은 "A never or always in your CLAUDE.md is still up to the model"이다 [R2:B6, V-R2 정정] |
| 모델·런타임 조건 | Fable 5.2는 never를 절대로 받는다 [R2:B3]. Fable 5용 가이드는 이전 모델용 스킬이 지나치게 처방적이라 품질을 떨어뜨릴 수 있다고 쓴다 [R2:B2]. GPT-5.6 가이드도 ALWAYS·NEVER를 진짜 불변식에만 쓰라고 한다 [R3:O5] |
| 실제 비용 | 토큰보다 행동 왜곡이 크다. 관측 사례에서 지시문은 컨텍스트의 1% 미만이었다(내부 경험). 토큰 절감만으로는 정당화되지 않는다 |
| 방지 | 규칙마다 범위와 이유를 붙인다. "한 번 틀리면 되돌릴 수 있는가"로 강제 수단을 고른다 [R2:B6] |
| 해결 | 되돌릴 수 없는 것은 deny rule·hook·CI로 옮기고, 나머지는 결정 규칙으로 다시 쓴다 |
| 부작용 | 위험·비가역 동작의 확인 단계까지 지우면 안 된다 [R2:B4]. 약한 실행자는 명시적 요구가 필요하다 [R4:C-14] |
| 결정 reference | [[enforcement-placement-and-promotion]] · [[rule-over-enforcement]] |
| 근거·사례 | R2:B2·B3·B5·B6, R3:O5. R5-16의 "'하지 마라' 30개 이상이면 PR 시간 2배"는 일화 1건이라 임계값으로 쓰지 않는다 [V-R5] |

## 3. Skill Over-triggering
세부 튜닝 절차는 [[skill-description-tuning]]이 정본이다.

| 필드 | 내용 |
|---|---|
| 정의 | 스킬이 의도하지 않은 요청에 발동하거나, 사용자 요청 없이 무거운 워크플로를 스스로 켜는 것 |
| 발생 조건 | undertrigger를 막으려고 쓴 공격적 description("If in doubt, use")을 신세대 모델에 그대로 쓴다 |
| 탐지 증상 | near-miss 요청에 스킬이 뜬다. 스킬 발동 이벤트 중 proactive 비율이 높다 [R6-20] |
| 근본 원인 | description이 경쟁 스킬과의 경계 없이 키워드만 넓게 잡는다 |
| 모델·런타임 조건 | 4.5·4.6 세대 가이드가 이미 "공격적 문구를 완화하라"고 했고 현행 문서에 남아 있다 [R2:B7]. Codex 0.176.0 이상은 description을 기본 미노출한다 [R3:C5] |
| 실제 비용 | 엉뚱한 절차 실행, 컨텍스트 낭비, 사용자 개입 비용 |
| 방지 | trigger eval에 near-miss negative를 넣는다. train·select·잠긴 holdout으로 3분할해 선택은 select 점수로 하고 holdout은 채택 직전 1회만 쓴다 [R6-08·R6-09 해석, 가설]. 이유는 [[harness-evaluation]] 원칙 7 |
| 해결 | 강한 문구를 조건문으로 바꾸고 SKIP 조건을 둔다. "호출하면 안 됨" 케이스를 plugin eval로 고정한다 [R6-02] |
| 부작용 | 과도하게 좁히면 undertrigger가 된다. plugin eval은 개인 설정을 로드하지 않아 경쟁 스킬이 없는 진공에서 잰다 [R6-05] |
| 결정 reference | [[skill-description-tuning]] · [[harness-evaluation]] |
| 근거·사례 | R2:B7, R3:C5, R6-02·R6-05·R6-08·R6-09 |

## 4. Tool Over-provisioning
세부는 [[tool-definition-cost-and-on-demand-loading]]이 정본이다.

| 필드 | 내용 |
|---|---|
| 정의 | 과제에 필요 없는 도구 정의를 매 요청에 실어 보내는 것 |
| 발생 조건 | MCP 서버·도구를 "혹시 몰라" 상시 연결한다 |
| 탐지 증상 | 도구 정의 토큰이 시스템 프롬프트보다 크다. 비슷한 도구 사이에서 선택이 흔들린다 |
| 근본 원인 | 모델 추론을 믿지 않아 경로를 도구로 미리 깔아 둔다 [R5-13 저자 진술] |
| 모델·런타임 조건 | 이득은 모델 의존적이다. bash를 잘 쓰는 모델은 bash-only가 더 싸고 때로 더 정확했고, 약한 모델은 typed tool이 도움이 됐다 [R4:C-08, R5-03] |
| 실제 비용 | Vercel d0는 도구 17개를 1~2개로 줄여 5개 질의 평균 274.8s에서 77.4s가 됐다 [R5-13, 소표본]. Factory는 첫 도구를 11개에서 2개로 줄여 도구 정의 토큰을 약 46% 줄였다 [R5-06] |
| 방지 | on-demand 로딩·Tool Search를 기본으로 둔다 [R2:D19] |
| 해결 | 사용 로그로 미호출 도구를 찾아 지연 로딩으로 내린다 |
| 부작용 | 셸로 표현하기 어려운 기능(이미지 보기, 장시간 명령)은 도구로 되돌려야 한다 [R5-04]. 도구 풀 확장이 pass를 올린 경우도 있다 [R4:C-15] |
| 결정 reference | [[tool-engineering]] · [[tool-definition-cost-and-on-demand-loading]] |
| 근거·사례 | R4:C-08, R5-03·R5-04·R5-06·R5-13, R2:A5(Sonnet 5.6이 도구를 더 끌어와 약 10% 비쌈) |

## 5. Context Overloading
크기 축 세부는 [[description-bloat]]·[[memory-overuse]], 이론은 [[context-rot-length-vs-performance]]가 맡는다.

| 필드 | 내용 |
|---|---|
| 정의 | 과제와 무관하거나 서로 경쟁하는 정보가 컨텍스트에 상시·누적으로 실리는 것 |
| 발생 조건 | 상시 로드 파일·메모리·도구 출력이 정리 없이 쌓인다 |
| 탐지 증상 | 비슷한 이름·값이 여러 개 있다. 같은 질문에 다른 근거를 고른다 |
| 근본 원인 | 길이 자체보다 증거와 비슷한 형식의 경쟁 정보가 손실을 키운다 [R4:C-27, 3B 이하·합성 과제 한정] |
| 모델·런타임 조건 | 1M 모델에서는 compaction 임계값이 성능을 거의 바꾸지 않았다 [R4:C-22]. Claude Code는 on-demand 파일을 1M 창에서 150,000자 초과분부터 자른다 [R2:D13] |
| 실제 비용 | 코드 감사 스킬이 깨끗한 컨텍스트에서 8/10, 긴 컨텍스트에서 3/10이었다 [R4:C-28, p=0.0698 추세 수준] |
| 방지 | 상시층은 작게, 상세는 지연 로드한다 [[progressive-disclosure]] |
| 해결 | 경쟁 정보를 지우거나 한 곳으로 합친다. 장기 상태는 대화 밖 파일로 뺀다 |
| 부작용 | 과잉 정리로 필요한 사실까지 빠진다. 창이 넓어질수록 컨텍스트 관리 이득은 줄어든다 [R4:C-05] |
| 결정 reference | [[context-engineering]] · [[context-reset-vs-compaction]] |
| 근거·사례 | R4:C-05·C-22·C-27·C-28, R2:D13 |

## 6. Hook Over-enforcement
소음 축 세부는 [[hook-noise]], 승격 판단은 [[enforcement-placement-and-promotion]]이 맡는다.

| 필드 | 내용 |
|---|---|
| 정의 | 판단이 필요한 지침을 차단형 hook으로 옮기거나, 오탐이 많은 가드를 그대로 두는 것 |
| 발생 조건 | "규칙이 안 지켜진다 → 전부 hook으로"라는 일괄 승격 |
| 탐지 증상 | 차단 중 오탐 비율이 높다. 우회 명령이 늘어난다 |
| 근본 원인 | 결정론적으로 판정 가능한 것과 판단이 필요한 것을 구분하지 않았다 |
| 모델·런타임 조건 | Claude Code Stop hook은 도구 호출 없이 8회 연속 block하면 무시된다 [R2:D10]. 공식 skills 문서는 "매번 지켜져야 하는데 건너뛴 규칙"을 hook으로 옮기라고 한다 [R1b:C05]. 배타 조건은 아니다 |
| 실제 비용 | 관측 사례에서 엄격한 명령 가드의 오탐이 차단의 약 2/3였다(내부 경험) |
| 방지 | 비가역이면 차단형으로 둔다. 가역이어도 매번 지켜야 하고 코드로 판정되며 오탐이 낮으면 차단형이 가능하다([[enforcement-placement-and-promotion]] §3) [R2:B6·F3] |
| 해결 | 오탐을 로그로 세고 파서·조건을 고친다. 판단형은 비차단 컨텍스트 주입으로 내린다 |
| 부작용 | hook을 걷어내면 control-flow guard의 이득도 사라진다 [R4:C-11·C-18] |
| 결정 reference | [[enforcement-placement-and-promotion]] · [[hook-noise]] |
| 근거·사례 | R2:B6·D10·F3, R1b:C05, R4:C-11·C-18, 내부 경험 |

## 7. Dead Reference
시간 축 세부는 [[instruction-file-decay]]가 맡는다.

| 필드 | 내용 |
|---|---|
| 정의 | 지시문·스킬·색인이 존재하지 않는 파일·명령·도구·경로·버전을 가리키는 것 |
| 발생 조건 | 코드·파일 이름이 바뀌어도 지시문은 그대로 둔다. "(예정)" 링크가 영구화된다 |
| 탐지 증상 | 에이전트가 없는 경로를 찾거나 없는 명령을 시도한다 |
| 근본 원인 | 지시문에 대한 일관성 검사가 없다 |
| 모델·런타임 조건 | Claude Code `/doctor prompt-audit`(v2.1.283)가 낡은 지시와 없는 파일·명령 참조를 찾고, 요청 전에는 고치지 않는다 [R2:D2, R1b:C10] |
| 실제 비용 | 저장소 356개 표본의 23.0%에서 지시 파일의 stale 참조가 나왔다 [R4:C-33, preprint abstract] |
| 방지 | 링크·경로 검사를 스크립트나 CI에 둔다 |
| 해결 | 대상이 바뀌었으면 갱신, 사라졌으면 삭제, 계획이면 계획 문서로 옮긴다 |
| 부작용 | 자동 삭제가 의도된 예약 링크까지 지운다. 검사기 오탐 |
| 결정 reference | [[harness-lifecycle]] · [[instruction-file-decay]] |
| 근거·사례 | R4:C-33, R2:D2, R1b:C13(이 스킬 자체에서 실재하지 않는 wikilink 6종 발견) |

## 8. Duplicate Knowledge
| 필드 | 내용 |
|---|---|
| 정의 | 같은 사실·규칙을 여러 파일에 복사해 두어, 하나만 갱신되고 나머지가 모순으로 남는 것 |
| 발생 조건 | 요약 대신 복사로 문서를 늘린다. 같은 스킬을 여러 경로에 연결한다 |
| 탐지 증상 | 같은 수치가 파일마다 다르다. 같은 스킬이 목록에 두 번 보인다 |
| 근본 원인 | canonical 위치가 정해지지 않았다 |
| 모델·런타임 조건 | Cursor(Grok Build)는 `~/.claude/skills`와 `~/.agents/skills`를 모두 읽고, Codex는 같은 name도 병합하지 않는다 [R3:X10·C4]. 경로를 겹치면 중복 노출된다 |
| 실제 비용 | 이 스킬에서 hook 이벤트 수 "29개"가 4곳에 복사되어 함께 낡았다. 현행 값은 [[claude-code]]에만 둔다 [R1b:C01] |
| 방지 | 사실은 canonical 파일 한 곳에 두고 나머지는 한 줄 요약과 링크로 둔다 |
| 해결 | 중복을 찾아 정본을 정하고 사본을 링크로 바꾼다 |
| 부작용 | 지나친 집중은 한 번 더 열어야 하는 비용을 만든다. 요약 한 줄은 허용한다 |
| 결정 reference | [[living-docs-governance]] · [[harness-portability]] |
| 근거·사례 | R1b:C01·충돌 E, R3:X10·C4, R3 시사점 2(이중 로드 위험) |

## 적용하지 말아야 할 조건
- 약한 모델이나 소형 실행자에게는 경량화를 그대로 적용하지 않는다. planning·typed tool·명시적 요구가 생존 장치일 수 있다 [R4:C-07·C-13].
- 비가역 동작을 막는 deny rule·hook·CI는 비대 정리 대상이 아니다.
- 정확도만 재는 eval로 비대 여부를 판정하지 않는다. 비용 지표 없이 "변화 없음"은 판정 불가다.

## 관련 자료
- [[harness-lightening-and-removal]] — 경량화·제거 방법론 정본
- [[harness-component-stress-test]] — 부품별 제거 판단 근거
- [[stale-assumption-family]] — 비대의 주요 원인인 낡은 모델 가정
- [[completion-verification-family]] — 문서만 고치는 개선의 반대편
- [[vendor-narrative-provenance]] — "하네스를 걷어내라" 권고의 출처 판정

## 출처
- 연구 claim 표(evidence/harness-engineering-20261227/research/): R2-anthropic.md(B2·B3·B5·B6·B7·D2·D10·D13·D19·F1·F3), R3-openai-cross.md(O3·O5·C4·C5·X10), R4-academic.md(C-01·C-02·C-05·C-07·C-08·C-09·C-11·C-13·C-14·C-15·C-18·C-22·C-27·C-28·C-33), R5-industry.md(R5-02~06·R5-13·R5-16), R6-eval-methods.md(R6-02·R6-05·R6-08·R6-09·R6-20), R1b-audit.md(C01·C05·C10·C13). 검증: V-R2(B6 정정), V-R4(ICLR 표기 정정), V-R5(R5-16 일화 한정)
- Anthropic, Prompting Claude Fable 5.2·Fable 5 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering (확인 2026-12-27, 연구 경유)
- Rethinking Claude Code best practices — https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16)
- arXiv 2610.04433, 2609.20804, 2609.04280, 2611.04169, 2607.17937, 2606.09090 (모두 preprint)
- Vercel, We removed 80% of our agent's tools — https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools · Factory, Droid 1.0 — https://factory.com/news/frontier-harness
- 내부 경험: 1인 개발자 하네스 운영 기록(2026-05~12)의 공개용 일반화. 자기 보고 로그이며 독립 재현 없음
