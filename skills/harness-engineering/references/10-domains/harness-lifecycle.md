---
name: harness-lifecycle
topic: 하네스 부품의 도입·승격·강등·제거·deprecation·supersession, 모델 마이그레이션 절차, 회귀·기술부채·최신성·호환성을 관리하는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: R2:B1·D2·F3, R3:O3·H5·H6·X1·X3·C5, R4:C-10·C-15·C-33, R1b:C10·C11, references/_MAINTENANCE.md §1·§5
tags: [lifecycle, deprecation, supersession, migration, regression, technical-debt, volatility, compatibility]
status: active
verification_note: 사실은 R1b·R2·R3·R4 연구 파일과 V-R2·V-R3·V-R4 독립 검증에서 가져왔다. 이 hub 작성자가 원문을 다시 열지는 않았다. 단계별 판정 기준 중 근거가 없는 값은 내부 경험 기본값으로 표기했다.
revision_note: 2026-12-27 감사 반영: 번들 밖 ARCHITECTURE 근거를 번들 안 _MAINTENANCE.md §1·§5 링크로 옮겼다.
---

# 하네스 수명주기

## 핵심 한 줄
하네스는 한 번 쓰고 끝나는 설정이 아니라 관리 대상 소프트웨어다. 부품마다 도입 근거, 담당 가정, 재검증 트리거, 회귀 테스트, 퇴장 조건을 두지 않으면 부품은 쌓이기만 한다.

## 언제 이 hub 를 여나
- "이 hook·스킬·규칙을 언제 넣고 언제 빼야 하나"
- "새 모델이 나왔는데 무엇부터 점검하나"
- "스킬·MCP·서브에이전트를 추가했더니 예전에 되던 게 안 된다"
- "지시 파일이 낡은 것 같은데 어떻게 찾나"
- "런타임 기능이 deprecated 됐다는데 당장 바꿔야 하나"

## 핵심 원칙
1. **부품은 가정을 담고 있다.** 모든 하네스 부품은 "모델이 이것을 못 한다"는 가정을 인코딩한다. 가정이 참이 아니게 되면 부품은 비용만 남는다 [[harness-component-stress-test]], [[vendor-narrative-provenance]]. 그래서 부품을 넣을 때 그 가정을 한 줄로 적어 둔다. 적어 두지 않은 부품은 나중에 뺄지 판정할 수 없다.
2. **도입은 측정 가능한 실패에서 시작한다.** 넣기 전에 어떤 실패를 막는지, 어떤 지표로 효과를 볼지 정한다. 실패 한 건에 바로 규칙을 추가하지 않는다 [[self-evolving-harness]]. 강제 수준(산문 → 스킬 → hook·deny·CI)의 선택과 승격·강등 기준은 [[enforcement-placement-and-promotion]] 이 정본이다. 기존 stop-hook 승격 기준의 정량값(4주 운영, 오탐 20% 미만)은 외부 근거가 없는 내부 경험 기본값이다 [R1b:C11].
3. **추가는 회귀를 부른다.** 도구·스킬·에이전트 풀을 넓히기만 해도 이전에 풀던 과업 성능이 떨어졌다(harness-induced forgetting). 에이전트 풀 확장에서는 새 에이전트를 잘못 부르기보다 기존 에이전트를 더 이상 부르지 않는 것이 주원인이었다 [R4:C-15, preprint]. 컴포넌트 효과는 서로 더해지지 않는다 [R4:C-10]. 부품을 추가할 때는 이전에 되던 과업 세트(BWT 관점)를 다시 돌린다.
4. **제거와 경량화는 한 묶음씩 측정하며 한다.** OpenAI 는 지시·예시·도구를 한 묶음씩 빼고 같은 eval 을 다시 돌리라고 하고 한꺼번에 다시 쓰지 말라고 한다 [R3:O3]. 절차의 정본은 [[harness-lightening-and-removal]] 이다.
5. **모델 마이그레이션은 정해진 절차로 한다.** 새 모델이 나오면 (1) 모델 프로파일 추가 (2) 기존 규칙 재평가 (3) 라우팅·결정 품질 eval 재실행 (4) 회귀가 없으면 프로파일 `last_verified` 갱신 순서로 한다 ([_MAINTENANCE §5](../_MAINTENANCE.md)). Fable 5.2 가이드가 지목한 재검토 7종(상시 위임 지시, 모델에 보이는 토큰 예산, 이전 턴 편집, "treat that answer as done" 문구, 덜 생각하라는 지시, 문체 규칙, 쌓인 규칙·노트·메모리)을 점검 목록으로 쓴다 [R2:B1, [[fable-5-2-harness-review-anthropic-2026-12-27]]]. Claude Code 팀도 새 모델로 옮길 때마다 지시를 다시 점검하라고 한다 [R2:F3]. 원칙과 모델별 처방은 [[model-adaptive-harness]] 가 맡는다.
6. **기술부채는 기계로 찾는다.** CLAUDE.md·AGENTS.md·.cursorrules 의 낡은 코드 참조가 저장소 356개 표본의 23.0%에서 나왔다 [R4:C-33, preprint, 초록 수준]. Claude Code 의 `/doctor prompt-audit`(v2.1.283)는 이전 모델용 지시, 존재하지 않는 파일·명령 참조, 파일 간 모순을 찾고 사용자가 승인하기 전에는 고치지 않는다 [R2:D2, R1b:C10]. OpenAI 팀은 문서 최신성을 린트와 CI 로 검사하고, 낡은 문서를 찾아 수정 PR 을 여는 "doc-gardening" 에이전트를 돌린다 [R3:H5]. 금요일마다 20%를 청소에 쓰던 방식이 확장되지 않아 원칙 문서와 백그라운드 정리로 바꿨다 [R3:H6].
7. **최신성은 날짜가 아니라 변동성으로 관리한다.** 일괄 3개월 대신 `volatility`(model, runtime, experiment, principle, internal)별 재검증 트리거를 쓴다 ([_MAINTENANCE §1](../_MAINTENANCE.md)). 런타임 사실은 버전이 바뀔 때, 모델 특성은 새 모델이나 가이드 개정 때, 실험 수치는 반박이나 재현 실패 때 다시 본다.
8. **호환성 변화는 "동작 중단"과 "권장 중단"을 구분한다.** Antigravity 의 legacy Markdown workflows 는 deprecated 지만 계속 동작한다 [R3:X3]. Gemini CLI 의 소비자 대상 서비스는 2026-06-18 에 실제로 종료돼 Antigravity CLI 로 넘어갔다 [R3:X1]. Codex 는 0.176.0 에서 스킬 목록 기본값을 바꿨다 [R3:C5]. 권장 중단은 다음 정기 점검에서, 동작 중단은 즉시 처리한다.

## 결정 규칙

| 단계 | 들어가는 조건 | 해야 할 일 | 이동 |
|---|---|---|---|
| 도입 | 반복되는 측정 가능한 실패, 담당 가정 1줄 | 효과 지표와 퇴장 조건을 함께 적는다 | [[harness-decision-framework]] |
| 승격(산문 → hook·deny·CI) | 산문으로 두었는데 지켜지지 않았고, 한 번 틀리면 되돌릴 수 없음 | 결정론적 장치로 옮기고 오탐을 센다 | [[enforcement-placement-and-promotion]] |
| 강등(hook → 스킬·산문) | 오탐이 차단보다 많거나 소음이 됨 | 강제 수준을 낮추고 같은 지표로 다시 본다 | [[hook-noise]] |
| deprecation | 담당 가정이 약해짐(모델 개선, 런타임 내장 기능) | `status` 와 `revision_note` 를 남기고 다음 점검에서 측정 | [[harness-lightening-and-removal]] |
| 제거 | 한 묶음씩 끄고 같은 eval 에서 회귀 없음 | 삭제하고 CHANGELOG 에 사유를 남긴다 | [[harness-component-stress-test]] |
| supersession | 주장 전체가 다른 문서·부품으로 대체됨 | `status: superseded` + `superseded_by`, 본문은 지우지 않음 | [[living-docs-governance]] |
| 모델 마이그레이션 | 새 모델 출시나 공식 가이드 개정 | 프로파일 → 재평가 → eval → `last_verified` | [[model-adaptive-harness]] |

## 적용하지 말아야 할 조건
- 결정론적 안전장치(deny rule, sandbox, CI, 별도 리뷰 세션)를 "모델이 좋아졌다"는 이유만으로 deprecated 처리하지 않는다. 담당 가정이 모델 능력이 아니라 되돌릴 수 없는 위험이다.
- 내부 경험 기본값(승격 기간, 오탐 비율)을 외부 근거가 있는 기준처럼 쓰지 않는다 [R1b:C11].
- 권장 중단 공지만 보고 동작 중인 부품을 급히 바꾸지 않는다. 동작 중단 날짜와 대체 경로를 확인한다.
- 부품을 추가한 뒤 신규 과업만 재고 이전 과업 회귀를 건너뛰지 않는다 [R4:C-15].

## 측정 지표
- 부품별 담당 가정 기록률과 마지막 재검증 날짜
- 부품 추가 전후 이전 과업 세트의 통과율(회귀)
- 지시 파일의 낡은 참조 수(감사 도구 결과)
- 상주 컨텍스트 크기(description, 상시 지시)의 추이
- 모델 교체 후 재평가 완료까지 걸린 시간

## 관련 자료
- [[harness-lightening-and-removal]] — 경량화·제거 방법론 정본
- [[enforcement-placement-and-promotion]] — 강제 수준의 승격·강등 기준
- [[model-adaptive-harness]] — 모델 교체 시 재평가 원칙
- [[harness-component-stress-test]] — "가정이 아직 참인가" 판정
- [[instruction-file-decay]] — 지시 파일 부패
- [[living-docs-governance]] — 문서의 단일 소유자와 역할 분리
- [[stale-assumption-family]], [[harness-bloat-family]] — 낡은 가정과 비대화 안티패턴
- [[self-evolving-harness]] — 변경을 자동화할 때의 가드레일

## 출처
- Prompting Claude Fable 5.2 (R2:B1, 스냅샷 [[fable-5-2-harness-review-anthropic-2026-12-27]]) · Claude Code Memory, CHANGELOG 2.1.283 (R2:D2)
- Rethinking Claude Code best practices (2026-12-16) (R2:F3, 스냅샷 [[rethinking-claude-code-best-practices-claude-dev-2026-12-27]])
- OpenAI Prompting guidance for GPT-5.6 (R3:O3) · Harness engineering (2026-02-11) (R3:H5·H6, 스냅샷 [[harness-engineering-codex-openai-2026-12-27]])
- Gemini CLI 전환 공지 (2026-05-19) (R3:X1) · Antigravity workflows-to-skills (R3:X3) · Codex Build skills (R3:C5)
- EvoHarnessBench, arXiv 2609.04280 · Context Rot in AI-Assisted Software Development, arXiv 2606.09090 (preprint, R4:C-15·C-33)
- 연구 파일: evidence/harness-engineering-20261227/research/R1b-audit.md, R2-anthropic.md, R3-openai-cross.md, R4-academic.md
