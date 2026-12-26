---
name: model-adaptive-harness
topic: 모델이 바뀔 때 하네스를 재평가하고 규칙을 제거·완화하는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: R2:B1·B2·B3·B4·B5·B6·B9·C1·C3·A6·F2·F3, R3:O2·O3·O4·O5, R4:C-07·C-08·C-09·C-10·C-13·C-14, R5-03 (evidence/harness-engineering-20261227/research/)
tags: [model-upgrade, re-evaluation, rule-removal, model-profile, ablation]
status: active
verification_note: 사실은 R2·R3·R4·R5 연구 파일과 V-R2·V-R3·V-R4·V-R5 독립 검증(2026-12-27)에서 가져왔다. V-R2 정정(B1 7항목, B6 원문, B9 반박)을 반영했다. 이 hub 작성자가 원문을 다시 열지는 않았다.
revision_note: 2026-12-27 감사 반영: '경량화 사례는 게이트를 남겼다'를 '조사한 사례 다수'로 낮추고 Amp·Stripe 승인 프롬프트 제거 반례를 적었다.
---

# 모델 적응형 하네스

## 핵심 한 줄
모델을 바꾸면 하네스의 산문 지시는 다시 재야 할 가설이 된다. 한 묶음씩 빼고 같은 eval 로 재측정하되, 결정론적 장치는 덜어내기 대상이 아니다.

## 언제 이 hub 를 여나
- "Opus 5.6 으로 바꿨는데 CLAUDE.md 를 그대로 둬도 돼?"
- "예전에 넣은 IMPORTANT, NEVER 규칙을 지워도 될까?"
- "같은 스킬을 Haiku 서브에이전트에 맡기면 효과가 똑같아?"
- "새 모델이 자꾸 멈추고 확인을 구해. 하네스 문제야?"
- "모델별로 지침을 따로 관리해야 해?"

## 핵심 원칙
1. **모델 교체는 하네스 재평가 트리거다.** Anthropic 은 이전 모델용 지시가 비용을 올리거나 부작용을 내거나 효과가 없어졌다고 쓰고, 재검토 대상 7종을 든다(상시 위임 지시, 모델에 보이는 토큰 예산, 이전 턴 편집, "treat that answer as done" 문구, 덜 생각하라는 지시, 문체 규칙, 쌓인 규칙·노트·메모리) [R2:B1, Fable 5.2 가이드]. Claude Code 팀도 새 모델로 옮길 때마다 지시를 다시 점검하라고 권한다 [R2:F3]. OpenAI 도 같은 절차를 말한다 [R3:O2]. 단 B1 은 Fable 5.2 대상 문서다. 다른 모델로 넓히는 것은 가설이다.
2. **한 번에 다시 쓰지 말고 한 묶음씩 뺀다.** OpenAI 는 "Remove one group of instructions, examples, or tools at a time, then rerun the same evals"라고 쓰고, 한꺼번에 바꾸면 원인을 모델·추론 설정·프롬프트·도구·런타임 중 어디서 왔는지 가를 수 없다고 경고한다 [R3:O3, GPT-5.6 가이드]. 같은 문서의 "간결한 프롬프트로 점수 10–15% 상승, 토큰 41–66% 감소"는 벤더 내부 eval 이고 스스로 directional 이라 표기했다 [R3:O4].
3. **컴포넌트 효과는 모델에 의존하고 서로 더해지지 않는다.** planning 은 30B 모델에서 생존 장치였고(끄면 중앙값 궤적 40→5턴), 550B 모델에서는 비용 절감 장치였다 [R4:C-07]. typed tool 은 bash 를 못 쓰는 모델에 도움이 되고, bash 를 잘 쓰는 모델에서는 bash-only 가 더 쌌다 [R4:C-08]. 개별 이득의 합이 전체 조합 이득보다 컸다 [R4:C-10]. 모두 preprint 이고 대부분 단일 실행이다.
4. **같은 스킬의 효과가 실행 모델에 따라 뒤집힌다.** 103쌍에서 강한 모델은 크게 올랐고 약한 모델은 오르지 않거나 떨어졌다 [R4:C-13, preprint 2610.33024]. 약한 모델 실패의 86%는 스킬에 이미 적힌 요구를 어긴 경우였다. skill-sensitive 쌍만 골라 효과가 커 보일 수 있다는 선택편향 한계가 있다.
5. **같은 처방이 모델마다 반대 방향일 수 있다.** Haiku 5.5 는 low·medium effort 에서 검증 없이 완료를 보고하는 경향이 있어 검증 문단 추가가 권장된다 [R2:A6]. Fable 5.2 는 "첫 에러에서 멈춰 검토" 같은 정지 조건이 자율 작업을 막으니 줄이라고 한다 [R2:B4]. 반면 "treat that answer as done" 문구는 Opus 5.5 와 Fable 5.2 에서 같은 방향(자기 오류 지적 감소)이고 Fable 5.2 에서 정도가 훨씬 크다 [R2:B9, V-R2 정정]. "정반대 효과"로 인용하면 틀린다.
6. **절대 규칙은 산문이 아니라 구조로 옮긴다.** Fable 5.2 가이드는 never 가 든 지시를 모델이 절대로 받아들인다고 쓴다 [R2:B3]. Claude Code 블로그 원문은 "A never or always in your CLAUDE.md is still up to the model"이다. 그래서 정말 깨지면 안 되는 것은 deny rule, hook, CI check 여야 한다는 결론이다 [R2:B6, V-R2 정정]. 두 출처의 결론은 같고 이유는 다르다. OpenAI 도 ALWAYS·NEVER 는 안전 같은 진짜 불변식에만 쓰라고 한다 [R3:O5].
7. **사고량은 프롬프트가 아니라 effort 로 조절하고, effort 는 모델마다 다시 잰다.** 같은 effort 이름이 모델 간 같은 사고량이 아니다 [R2:C1]. Fable 5.2 와 Haiku 5.5 는 "answer directly" 지시로 thinking 이 멈추지 않는다 [R2:C3].
8. **메모리 지시의 상세도도 모델 의존이다.** 강한 모델에는 메모리가 무엇을 위한 것인지만 말하고 방법은 맡기는 편이 나았고, 약한 모델(Sonnet 4.6)은 지시를 보강하면 점수가 약 2배였다 [R2:F2, Anthropic 자사 실험].

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 기본 모델을 새 세대로 바꿈 | effort 재측정 → 런타임 감사 도구로 낡은 지시 탐지 → 산문 지시를 한 묶음씩 끄고 같은 eval 재실행 | [[harness-lightening-and-removal]], 런타임 도구는 [[claude-code]] |
| never·always·IMPORTANT 규칙을 발견 | 되돌릴 수 없는 행동이면 deny rule·hook·CI 로 옮김. 판단형이면 범위와 이유를 붙인 평서문. 이유가 사라졌으면 삭제 | [[enforcement-placement-and-promotion]] |
| 같은 스킬을 하위 모델 서브에이전트가 실행 | 상위·하위 모델에서 따로 with/without 측정. 하위 모델용은 작업·범위·산출 경로를 맨 앞, 독립 검증을 맨 끝에 [R4:C-14] | [[harness-evaluation]], [[claude-haiku-5-5]] |
| 하위 모델이 검증 없이 "완료" 보고 | 검증 지시 추가와 함께 완료 게이트를 결정론적으로 | [[autonomous-execution]] |
| 상위 모델이 자율 작업 중 자주 멈춤 | 진행 정지형 조건을 좁히고 위험·비가역 확인 단계만 유지 [R2:B4] | [[claude-fable-5-2]] |
| 규칙 하나를 뺄지 망설임 | 그 규칙이 방어하던 가정이 아직 참인지 확인 | [[harness-component-stress-test]] |

모델 프로파일은 [08-model-profiles](../08-model-profiles/_README.md)에 모델별로 둔다. 프로파일에는 기본 effort, 공식 가이드가 지목한 거동, 하네스 처방, 마지막 재평가 일자를 적는다. 공통 규칙 파일에는 모델 특이 처방을 넣지 않는다.

## 적용하지 말아야 할 조건
- Fable 5.2 가이드의 처방을 측정 없이 다른 모델에 그대로 적용하지 않는다. 출처 범위가 Fable 5.2 다 [R2:B1].
- "모델이 좋아졌으니 하네스를 걷어낸다"를 결정론적 장치(deny rule, sandbox, CI, 별도 리뷰 세션)에 적용하지 않는다. 공식 자료는 산문 지시를 줄이라는 말과 함께 이런 장치는 늘리라고 한다 [R2:F3]. 조사한 업계 경량화 사례 다수도 인지 보조를 지우고 lint·test·CI 상한 같은 게이트는 남겼다 [R5 시사점 A1]. 승인 프롬프트는 Amp·Stripe처럼 지운 사례가 있고 Stripe는 격리가 전제였다 [R5-15, R5-09].
- C-13 을 근거로 프런티어 모델용 스킬을 장황하게 만들지 않는다. 강한 모델에는 원본 스킬이 이미 효과적이었다.
- 벤더 발표 벤치마크(예: SWE-bench Pro 부분집합)를 모델 교체 근거로 쓰지 않는다. 같은 글이 포화를 스스로 경고한다 [R2:A7].
- 단일 실행의 몇 pt 차이로 컴포넌트를 넣고 빼지 않는다. 재실행만으로도 결과가 13% 뒤집혔다 [R4:C-01, preprint].

## 측정 지표
- 모델 tier 별 with/without Δ(스킬·규칙 기여분)
- 같은 케이스 반복 실행의 일관성(pass^3)
- 해결 과업당 토큰과 비용
- 성급한 완료율(검증 없이 완료 보고한 비율)과 불필요한 정지 횟수
- 이전에 풀던 과업의 회귀(하네스를 넓힐 때 BWT 관점) [R4:C-15]

## 관련 자료
- [[harness-design-principles]] — Model Adaptability·Minimal Necessary Intervention 원리
- [[harness-lightening-and-removal]] — 경량화·제거 방법론 정본
- [[harness-component-stress-test]] — 부품별 "가정이 아직 참인가" 판정
- [[enforcement-placement-and-promotion]] — 산문 규칙을 hook·deny·CI 로 옮기는 기준
- [[claude-fable-5-2]], [[claude-opus-sonnet-5-6]], [[claude-haiku-5-5]], [[openai-gpt-models]], [[google-gemini-models]] — 모델별 프로파일
- [[stale-assumption-family]] — 낡은 가정이 남는 안티패턴 계열
- [[fable-5-harness-implications]] — Fable 5 한정 관찰(역사 맥락)
- [[harness-structure-vs-prose]] — 구조가 산문보다 전이된다는 학술 근거
- [[vendor-narrative-provenance]] — "하네스를 걷어내라" 서사를 읽는 법

## 출처
- Prompting Claude Fable 5.2, Opus 5.5, Haiku 5.5 가이드: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/ (R2:B1·B3·B4·B9·A6·C3, 확인일 2026-12-27)
- Rethinking Claude Code best practices (2026-12-16): https://claude.dev/blog/rethinking-claude-code-best-practices/ (R2:B5·B6·F3)
- The components of agent memory (2026-11-06): https://www.anthropic.com/research/components-of-agent-memory (R2:F2)
- OpenAI Using GPT-6.3, Prompting guidance for GPT-5.6: https://developers.openai.com/api/docs/guides/latest-model.md, https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md (R3:O2·O3·O4·O5)
- arXiv preprint 2609.20804, 2609.32459, 2604.25850, 2610.33024, 2610.04433 (R4:C-01·C-07·C-08·C-09·C-10·C-13·C-14)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R2-anthropic.md, R3-openai-cross.md, R4-academic.md, V-R2.md, V-R4.md
