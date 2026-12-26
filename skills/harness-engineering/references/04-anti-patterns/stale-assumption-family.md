---
name: stale-assumption-family
topic: 낡은 가정 계열 안티패턴 3종(낡은 모델 가정, 모델 특화 규칙 일반화, 런타임 특화 가정)
category: 04-anti-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: model
source: 연구 라운드 2026-12-27 claim 표(R2·R3·R4·R5, V-R2·V-R3·V-R4 검증 반영) + cross-harness-confusion-anti-patterns
tags: [anti-pattern, model-change, runtime, portability, stale, generalization]
status: active
verification_note: 모델 가이드 인용은 V-R2 원문 대조를 거쳤다. B9("정반대 효과")는 반박되어 쓰지 않았다. 런타임 사실은 버전 조건을 함께 적었다.
revision_note: 2026-12-27 감사 반영: Claude Code listing 수치를 [[claude-code]] 링크로 바꿨다.
---

# 낡은 가정 계열 (Stale Assumption Family)

## 핵심 한 줄
하네스 규칙은 특정 모델·effort·런타임 버전에서 관측된 사실 위에 서 있다. 그 조건을 규칙 옆에 적어 두지 않으면 모델이나 런타임이 바뀐 날부터 규칙이 조용히 비용과 부작용으로 바뀐다.

## 계열 공통 판단
- 벤더가 직접 "이전 모델용 지시와 개입이 비용을 올리거나 부작용을 내거나 더는 효과가 없었다"고 썼다 [R2:B1]. 모델 교체는 하네스 재감사의 트리거다 [R2:F3].
- 모델 특성, 런타임 기능, 사용자 하네스 기능은 서로 다른 축이다. 셋을 섞으면 이 계열의 실패가 난다. 모델 축은 [모델 프로파일 안내](../08-model-profiles/_README.md), 런타임 축은 [[capability-matrix]]가 정본이다.

## 1. Stale Model Assumption
| 필드 | 내용 |
|---|---|
| 정의 | 이전 세대 모델의 약점을 메우려고 넣은 하네스 요소를 모델이 바뀐 뒤에도 유지하는 것 |
| 발생 조건 | 모델을 바꾸고 프롬프트·스킬·hook은 그대로 둔다. 부품에 대상 모델이 기록돼 있지 않다 |
| 탐지 증상 | 새 모델에서 비용만 늘고 품질은 그대로다. 위임 과다, 작업 축소, 자기 오류 지적 감소 같은 부작용이 나온다 |
| 근본 원인 | 부품을 넣은 이유가 "그 모델이 못 해서"였다는 사실이 사라졌다 |
| 모델·런타임 조건 | Fable 5.2 가이드의 재검토 대상 7종: 상시 위임 지시, 모델에 보이는 토큰 예산, 이전 턴 편집 하네스, "treat as done" 류, "덜 생각하라" 지시, 문체 규칙, 누적된 규칙·노트·메모리 [R2:B1, V-R2 7종 정정]. 토큰 잔량 표시는 Fable 5에서 작업 축소를 유발했다 [R2:B10] |
| 실제 비용 | Sonnet 4.5의 context anxiety 때문에 넣은 리셋은 Opus 4.5에서 뺐다 [R5-18]. Sonnet 5.6 전환 시 Claude Code는 to-do 도구를 끈다 [R2:D16] |
| 방지 | 부품마다 추가 이유와 대상 모델을 적는다. 모델 교체 때 effort sweep을 다시 돌린다 [R2:C1] |
| 해결 | `/doctor prompt-audit`(Claude Code v2.1.283)로 이전 모델용 패턴 후보를 찾고 [R2:D2], 한 묶음씩 빼며 잰다 [[harness-lightening-and-removal]] |
| 부작용 | 측정 없이 빼면 약한 모델이나 특정 과제에서 회귀한다. 벤더 서사만 믿고 빼는 것도 위험하다 [[vendor-narrative-provenance]] |
| 결정 reference | [[harness-component-stress-test]] · [[model-adaptive-harness]] |
| 근거·사례 | R2:B1·B2·B10·C1·D2·D16·F3, R5-18, R5-15(Amp는 Handoff 도입 후 모델 향상을 이유로 compaction으로 되돌림, eval 수치 미공개) |

## 2. Model-specific Rule Generalization
| 필드 | 내용 |
|---|---|
| 정의 | 한 모델·effort에서 관측된 효과를 다른 모델·세대·effort에 그대로 일반화하는 것 |
| 발생 조건 | "이 규칙이 효과 있었다"는 기록에 모델과 effort가 빠져 있다. 커뮤니티 사례를 조건 없이 옮긴다 |
| 탐지 증상 | 같은 스킬이 어떤 모델에서는 돕고 어떤 모델에서는 해친다. 같은 문구가 모델마다 다른 강도로 듣는다 |
| 근본 원인 | 효과를 하네스의 성질로 보고 모델×하네스 쌍의 성질로 보지 않았다 [R4:C-03] |
| 모델·런타임 조건 | 같은 스킬이 강한 모델을 +31.1pt 올리고 약한 모델을 −8.8pt 떨어뜨렸다 [R4:C-13]. planning은 약한 모델에서 생존 장치, 강한 모델에서 비용 절감 장치였다 [R4:C-07]. "answer directly" 지시는 Fable 5.1에서는 들었지만 Fable 5.2·Haiku 5.5에서는 thinking을 멈추지 못했다 [R2:C3]. effort 이름이 같아도 사고량은 모델마다 다르다 [R2:C1] |
| 실제 비용 | 잘못된 모델에 처방을 적용해 품질이 떨어지거나 비용만 는다 |
| 방지 | 규칙과 실험 기록에 모델·effort·확인일을 붙인다. 모델 프로파일에 모델별 처방을 둔다 |
| 해결 | 대상 모델에서 다시 잰다. 공통 불변식만 공통 파일에 남긴다 |
| 부작용 | 모델별 분기가 늘면 그 자체가 비대가 된다 [[harness-bloat-family]]. 공통 불변식까지 쪼개지 않는다 |
| 결정 reference | [[model-adaptive-harness]] · [모델 프로파일 안내](../08-model-profiles/_README.md) |
| 근거·사례 | R4:C-03·C-07·C-08·C-13, R5-03, R2:A6 대 B4(검증 지시 추가 대 정지 조건 축소), R2:C1·C3, R3:O5(GPT-5.6 한정 가이드). "treat as done"이 모델 간 정반대 효과라는 주장은 반박됐다. 방향은 같고 정도만 다르다 [V-R2 B9] |

## 3. Runtime-specific Assumption
세부 혼동 6종은 [[cross-harness-confusion-anti-patterns]]가 정본이다.

| 필드 | 내용 |
|---|---|
| 정의 | 한 런타임의 경로·이벤트명·로딩 규칙·한도를 다른 런타임이나 같은 런타임의 다른 버전에 그대로 가정하는 것 |
| 발생 조건 | 런타임 사실을 버전과 확인일 없이 적는다. 한 런타임 문서로 다른 런타임 설정을 쓴다 |
| 탐지 증상 | 설정이 에러 없이 무시된다. 문서의 "치명적 함정"이 이미 해소돼 있다 |
| 근본 원인 | 런타임 사실의 유효 범위(제품, 표면, 버전)를 기록하지 않았다 |
| 모델·런타임 조건 | Antigravity CLI는 1.5.16(2026-11-24)부터 `~/.agents/skills`를 전역 스킬 위치로 읽는다 [R3:X5, V-R3 확인]. 반면 Claude Code는 `.agents/` 아래를 읽지 않는다고 공식 문서가 명시한다 [R3:X19, V-R3]. Codex AGENTS.md는 루트에서 CWD까지 이어 붙인다(기존 코퍼스의 nearest-wins 서술은 틀림) [R3:C2]. Codex 0.176.0 이상은 스킬 description을 기본 미노출한다 [R3:C5] |
| 실제 비용 | 조향 수단이 조용히 무시되거나, 이미 해소된 함정을 피하려 불필요한 우회를 유지한다 |
| 방지 | 런타임 사실마다 런타임·버전·확인일을 붙인다. 표면별 한도는 나눠 적는다(스킬 description 1,024자는 API 스펙, Claude Code 목록 상한과 예산은 별개 값이며 현행은 [[claude-code]]) [R1b:C03·C04] |
| 해결 | 대상 런타임 공식 문서와 changelog로 다시 확인하고 [[capability-matrix]]를 갱신한다 |
| 부작용 | 버전 조건을 다 적으면 유지 비용이 든다. 변동성 높은 사실은 런타임 프로파일 한 곳에만 둔다 |
| 결정 reference | [[harness-portability]] · [[capability-matrix]] · [[cross-harness-portability-and-steering]] |
| 근거·사례 | R3:C2·C5·X3·X5·X19, R1b:C03·C04, R2:D6(동시 서브에이전트 기본값이 v2.1.349에서 20에서 64로 바뀜) |

## 적용하지 말아야 할 조건
- 모델과 무관한 불변식(비가역 동작 차단, 비밀 보호)은 모델 교체 때마다 재검증할 대상이 아니다.
- 런타임 교체 계획이 없는 단일 런타임 하네스에는 이식성 메타데이터를 과하게 붙이지 않는다. 버전과 확인일만 남긴다.

## 관련 자료
- [[cross-harness-confusion-anti-patterns]] — 멀티 하네스 혼동 세부
- [[vendor-narrative-provenance]] — "하네스를 걷어내라" 서사의 조건절
- [[harness-component-stress-test]] — 낡은 부품 제거 판단
- [[harness-bloat-family]] — 낡은 가정이 쌓인 결과
- [[model-adaptive-harness]] — 모델 적응형 하네스 도메인 지도

## 출처
- 연구 claim 표(evidence/harness-engineering-20261227/research/): R2-anthropic.md(A6·B1·B2·B4·B10·C1·C3·D2·D6·D16·F3), R3-openai-cross.md(O5·C2·C5·X3·X5·X19), R4-academic.md(C-03·C-07·C-08·C-13), R5-industry.md(R5-03·R5-15·R5-18), R1b-audit.md(C03·C04). 검증: V-R2(B1 7종, B9 반박), V-R3(X5·X19 확인)
- Prompting Claude Fable 5.2 §Review prompts and harnesses designed for earlier models — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering
- Rethinking Claude Code best practices — https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16)
- Antigravity Agent skills — https://antigravity.google/docs/skills/ · Changelog — https://antigravity.google/changelog/
- Claude Code Memory — https://code.claude.com/docs/en/memory · Codex Build skills — https://learn.chatgpt.com/docs/build-skills.md
- arXiv 2610.33024, 2609.20804, 2610.04433 (preprint)
