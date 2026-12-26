---
name: harness-lightening-and-removal
topic: 하네스 구성요소를 유지·완화·대체·제거할지 판정하는 경량화 절차와 대상별 적용 (canonical)
category: 05-decision-trees
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: OpenAI GPT-5.6·GPT-6.3 프롬프트 가이드 · Anthropic Fable 5.2 가이드·2026-12-16 블로그 · code.claude.com memory·skills·plugin-evals · arXiv 2610.04433·2604.25850·2609.04280(preprint) · Schmid 토크·Factory Droid 1.0(업계 사례)
tags: [lightening, removal, ablation, model-migration, prompt-audit, regression, stress-test]
status: active
verification_note: 절차는 공식 지침(한 묶음씩 빼고 같은 eval 재실행)과 연구 결과를 조합한 설계다. 개인 하네스에서는 표본이 작아 통계적 유의성을 확보하기 어렵다. /skill-doctor 도입 버전은 공식 문서(v2.1.252)와 CHANGELOG(v2.1.261)가 달라 확인 필요다.
revision_note: 2026-12-27 감사 반영: §3 '결정론적 게이트는 누구도 지우지 않았다'는 보편 명제를 '조사한 사례 다수'로 낮추고 Amp(rollback 제거·권한 프롬프트 기본 해제)·Stripe(격리 전제) 반례를 적었다.
---

# 하네스 경량화와 제거

## 핵심 한 줄
구성요소마다 "무엇을 막으려고 넣었나, 그 실패가 지금도 재현되나, 네이티브로 대체됐나, 유지비가 효용보다 큰가"를 묻고, 한 묶음씩 빼서 같은 과제로 재측정한 뒤 유지·완화·대체·제거 중 하나로 정한다. 토큰 비용만으로 안전장치를 빼지 않는다.

## 1. 절차

1. 구성요소 식별: CLAUDE.md·AGENTS.md 규칙, 스킬, hook, 메모리, MCP 도구, 서브에이전트, 워크플로를 목록으로 만든다. `/doctor prompt-audit`(Claude Code v2.1.283+)은 이전 모델용 지시, 존재하지 않는 파일·명령 참조, 파일 간 모순을 찾아 보고하고 사용자가 요청하기 전에는 아무것도 고치지 않는다 [공식 문서 · R2:D2, V-R2]. `/skill-doctor`는 스킬별 컨텍스트 비용과 사용 빈도를 보여 준다(도입 버전 확인 필요) [R2:D2, V-R2].
2. 도입 목적: 각 구성요소가 막던 실패 모드를 한 문장으로 적는다. 못 적으면 근거 없이 넣은 것이다.
3. 현재 모델에 문제가 있나: 모델 프로파일과 공식 가이드를 본다. Fable 5.2 가이드는 이전 모델용 지시 7종이 비용을 올리거나 부작용을 내거나 효과가 없었다고 쓴다 [공식 문서 · R2:B1, V-R2에서 7종 정정]. 2026-12-16 블로그는 빼도 되는 예로 폴더 구조 설명, 대문자 강조 규칙, 단계 나열, 몇 달 전 실수에 대한 수정, 도구가 검사할 수 있는 것을 든다 [공식 블로그 · R2:B5].
4. 네이티브 대체: 런타임이 같은 일을 하는지 본다(goal, auto mode, 스킬 재첨부, tool search, OTel). [[capability-matrix]]와 09 런타임 프로파일을 본다.
5. 유지비용 대 효용: 비용은 pass rate가 아니라 해결 태스크당 토큰, 벽시계, 사용자 개입 횟수, 캐시 적중률로 잰다 [[harness-cost-measurement]].
6. 후보 선정: 3·4·5에서 걸린 것만 후보로 올린다. 안전장치는 후보에서 뺀다(3절).
7. 통제 ablation: 한 묶음씩 빼고 같은 과제, 같은 모델, 같은 effort로 다시 돌린다. OpenAI 원문은 "Remove one group of instructions, examples, or tools at a time, then rerun the same evals"이고, 한꺼번에 다시 쓰면 변화가 모델·reasoning 설정·프롬프트·도구·런타임 중 어디서 왔는지 알 수 없다고 경고한다 [공식 문서 · GPT-5.6 가이드, R3:O3, V-R3]. GPT-6.3 가이드도 형식·코딩 스타일·프론트엔드 디자인 같은 넓은 지시를 하나씩 빼 보라고 한다 [R3:O2].
8. 회귀 검증: 이전에 풀던 과제를 따로 다시 돌린다. 하네스를 바꾸면 이전 과제 성능을 잃는 현상이 보고됐고 [preprint · 2609.04280, R4:C-15], 진화 에이전트는 자기 변경의 회귀를 거의 예측하지 못했다(회귀 정밀도 11.8%, 재현율 11.1%) [preprint · 2604.25850, 2026-04-28 v1부터 수록, R4:C-12, V-R4]. 회귀는 변경한 주체 밖에서 판정한다.
9. 판정: 아래 네 가지 중 하나로 정하고 이유를 남긴다.

| 판정 | 의미 | 언제 |
|---|---|---|
| 유지 | 그대로 둔다 | 실패가 재현되거나, 비용이 싸거나, 안전장치 |
| 완화 | 범위를 좁히거나 절대어를 결정 규칙으로 바꾼다 | 효과는 있으나 과적용이나 부작용이 보일 때 |
| 대체 | 네이티브 기능이나 결정론적 장치로 옮긴다 | 같은 일을 더 싸게, 더 확실하게 하는 수단이 있을 때 |
| 제거 | 지운다 | 실패가 재현되지 않고 대체도 필요 없을 때 |

## 2. 측정할 때 주의할 것

- 재실행 없이 판단하지 않는다. 성숙한 하네스 3종 교체 효과가 재실행 노이즈와 같았다. 같은 연구에서 Claude Code 안의 Claude Opus 5에 대해 file-edit 도구 제거, shell 제거, 1년 전 릴리스 사용이 모두 hard45에서 1태스크 이내 차이였다. 다만 45태스크라 검출력이 낮다 [preprint, ICLR 2027 제출 상태 · 2610.04433, R4:C-01, C-04, V-R4].
- 정확도가 같으면 비용으로 판단한다. "90% 삭제" 사례로 알려진 Schmid의 비교는 점수 차 6pp 이내(1회 실행이라 노이즈일 수 있음)였고, 차이는 토큰 39%, 과업당 비용 약 2배였다. 정확도 향상 근거가 아니라 비용 근거다 [업계 사례 · R5-01, R5-02, V-R5].
- "전부 줄인다"가 정답이 아니다. Factory Droid 1.0은 도구 정의를 줄이면서(그림 기준 15,798에서 8,528토큰, 본문은 −45%로 표기) 시스템 프롬프트는 늘렸다(그림 기준 +33%, 본문 +31%). 원문은 두 버전의 tokenizer가 다르다고 단서를 달고 문자 수 기준 비교(−35%)를 함께 제시한다 [업계 사례, 벤더 자체 보고 · R5-06, V-R5 정정]. 축별(도구 표면, 행동 지시, 환경 정보)로 판단한다.
- 도구 축소 이득은 모델 의존적이다. 강한 모델은 Bash 한 번에 여러 명령을 묶어 토큰이 크게 줄었고, 약한 모델은 거의 그대로였다 [업계 데모, 반복 없음 · R5-03].
- 스킬 with/without 비교는 `claude plugin eval`(기본 3회, with/without arm)로 할 수 있다 [공식 문서 · R2:D3, R6-01]. 개인·프로젝트 설정을 로드하지 않으므로 경쟁 스킬 환경은 재현되지 않는다 [R6-05].

## 3. 안전장치 규칙

다음은 토큰 비용이나 "모델이 좋아졌다"만으로 빼지 않는다. 파괴적 명령 차단, 권한·sandbox, 보안·컴플라이언스, 조직이 강제하는 워크플로, 비가역 행동 전 확인 단계. Fable 5.2 가이드도 정지 조건은 줄이되 위험·비가역 행동의 확인 단계는 유지하라고 한다 [공식 문서 · R2:B4]. 조사한 경량화 사례 다수가 지운 것은 인지 보조(도구 목록, 사용법 규칙, reset, 수동 호출)였고, lint·test·CI 상한·loop guard 같은 결정론적 게이트는 유지했다 [업계 사례 종합 · R5]. 예외도 있다. Amp는 file rollback을 없애고 권한 프롬프트를 기본 해제했고, Stripe도 권한 확인 없이 실행하되 프로덕션·인터넷 격리를 전제로 했다 [R5-15, R5-09]. 격리 없이 승인 단계만 따라 지우면 사례를 잘못 읽은 것이다. 2026-12-16 블로그도 지시를 걷어내며 deny rule, sandbox, 별도 세션 리뷰는 늘리라고 한다 [R2:F3].

## 4. 대상별 적용

| 대상 | 먼저 볼 것 | 대체 후보 | 제거 위험 |
|---|---|---|---|
| CLAUDE.md·AGENTS.md 규칙 | `/doctor prompt-audit` 결과, 절대어, 이유가 소멸한 caution | 테스트·린터(검사 가능한 것), path-scoped rules | 재로드되는 유일한 규칙 경로를 비우면 compaction 뒤 규칙 손실 |
| skill description | 트리거 eval, 사용 빈도, 목록 예산 1% | 이름을 작업형으로, `skillOverrides`의 name-only | 드문 스킬이 아예 안 걸림 |
| skill body | 이전 모델용 처방성 지시 [R2:B2], 단계 나열 | 결정 규칙 한두 줄, references 분리 | 약한 모델에서는 처방이 필요할 수 있음 [R4:C-13] |
| reference | 링크 여부, 중복, 낡은 사실 | historical·superseded 처리 | 근거 이력 상실 |
| hook | FP·FN 표본, 출력 무시 여부 | 네이티브 goal·auto mode, CI | 안전 hook은 유지. [[enforcement-placement-and-promotion]] |
| memory | v2.1.348 이후 MEMORY.md는 필수 지시로 제시 안 됨 [R2:D12] | 강제 규칙은 CLAUDE.md·hook으로 | 잘못된 노트가 매 세션 전파됨 [R2:F2] |
| MCP tool | 도구 정의 토큰, 호출 빈도 | CLI, tool search, 코드 실행형 | 인증·세션 관리 상실 |
| subagent | 측정된 컨텍스트 비대 여부, 결과 재사용 | 메인 루프 + progressive disclosure [R2:F1] | 병렬 탐색 이득 상실 |
| evaluator | 판정을 코드로 대체 가능한지 | 테스트, 별도 세션 리뷰 | 자기 검증만 남으면 회귀를 못 봄 |
| planner | 모델 tier, 작업 길이 [R4:C-07] | 런타임 Todo·파일 계획 | 약한 모델에서 무편집 종료 증가 |
| workflow | 단계 순서가 코드로 고정될 필요 | 네이티브 dynamic workflow | 재시도·병렬 상한 상실 |
| context reset | context anxiety가 현재 모델에서 재현되나 [R5-18] | 자동 compaction | 장기 작업의 상태 유실 |
| handoff | compaction 품질, 사용자 실측 | 자동 compaction | Amp는 handoff를 폐기했으나 eval 수치 없음. 단독 근거로 결정하지 않음 [R5-15] |
| retry | 계층별 중복 재시도 | 한 지점에서만 재시도 [R6-27] | 일시 장애에 취약 |
| supervisor | 사람 승인 병목, 분류기 성능 | auto mode·auto-review | 리뷰어 오판. 샌드박스는 유지 [R3:C11] |

## 5. 다른 문서와의 관계

- 판정 원칙("이 부품이 방어하던 가정이 아직 참인가")과 Codex 이식 후보 사례는 [[harness-component-stress-test]]에 근거로 남긴다. 이 문서가 절차의 정본이다.
- 모델 교체 때의 체크리스트는 [[harness-lifecycle]]과 [[model-adaptive-harness]]가 이 절차를 호출한다.

## 적용하지 말아야 할 조건
- 사용자가 유지하기로 결정한 구성요소는 근거만 제시하고 판정을 대신하지 않는다.
- ablation을 돌릴 수 없는 상황에서 공식 가이드 문구만으로 일괄 삭제하지 않는다. 그때는 "완화"까지만 하고 관찰한다.
- 벤치마크 수치를 근거로 사용자 셋업의 구성요소를 제거하지 않는다.

## 관련 자료
- [[harness-component-stress-test]] — 판정 원칙의 근거 트리
- [[harness-decision-framework]] — Q1·Q15에서 이 문서로 온다
- [[harness-design-principles]] — Minimal Necessary Intervention, Model Adaptability
- [[harness-cost-measurement]] — 5단계에서 무엇을 재는가
- [[vendor-narrative-provenance]] — "다 지워라" 서사의 조건절
- [[instruction-file-decay]] · [[harness-bloat-family]] — 낡은 지시와 비대의 실패 형태

## 출처
- https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md, https://developers.openai.com/api/docs/guides/latest-model.md (원문 대조 V-R3, 2026-12-27)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (원문 대조 V-R2)
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16, 원문 대조 V-R2)
- https://code.claude.com/docs/en/memory (§Audit your instruction files), https://code.claude.com/docs/en/plugin-evals (R2·R6)
- arXiv 2610.04433, 2604.25850, 2609.04280, 2609.20804, 2610.33024 (preprint, V-R4)
- https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got, https://factory.com/news/frontier-harness (원문 대조 V-R5)
