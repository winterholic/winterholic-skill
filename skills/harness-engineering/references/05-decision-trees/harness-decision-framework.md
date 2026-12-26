---
name: harness-decision-framework
topic: 하네스 설계 마스터 결정 체계 — 입력 변수 12개와 질문 17개를 조건부 규칙으로 연결하고 세부 reference로 보낸다
category: 05-decision-trees
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: 연구 R2·R3·R4·R5·R6 claim 표와 독립 검증 V-R2·V-R3·V-R4·V-R5 · 기존 05-decision-trees 결정 트리
tags: [decision-framework, master, routing, input-variables, enforcement, multi-agent, context, evaluation]
status: active
verification_note: 이 문서는 라우팅과 조건부 규칙만 담는다. 수치와 기능 사실은 링크한 reference에 있고, 그쪽의 근거 표기를 따른다. 규칙 자체는 설계 판단이며 통제 실험으로 검증된 것이 아니다.
revision_note: 2026-12-27 감사 반영: Q1·Q7 교차 참조 (Q10)→(Q9), Q6 (Q13)→(Q12)로 정정. Q7 자기선호 인과 단정을 가능성으로 낮추고 서사 과제·초록 한정을 밝혔다. Q11 6배에 판정자 의존 단서, Q17 '같은 정확도'를 '점수 차 6pp 이내(1회 실행)'로 정정.
---

# 하네스 마스터 결정 체계

## 핵심 한 줄
하네스 질문은 먼저 입력 변수(실패 비용, 가역성, 검증 가능성, 모델, 런타임 등)를 확인하고, 해당 질문의 조건부 규칙으로 방향을 정한 뒤, 링크된 reference 하나에서 세부를 읽는다. 점수를 합산하지 않는다.

## 1. 입력 변수

질문에 답하기 전에 아래 중 해당하는 것만 확인한다. 모르면 "모름"으로 두고, 모름이 결론을 바꾸는 변수면 사용자에게 묻거나 작게 실측한다.

| 변수 | 무엇을 묻나 | 추정 방법 |
|---|---|---|
| V1 작업 복잡도 | 단계 수, 분해 가능성, 탐색 폭 | 과업 설명, 과거 유사 세션 |
| V2 실패 비용 | 틀리면 무엇을 잃나(데이터, 시간, 신뢰, 돈) | 최악 시나리오 한 문장 |
| V3 가역성 | 한 번 틀리면 되돌릴 수 있나 | git·checkpoint·멱등성 여부 |
| V4 예상 길이 | 한 세션 안인가, 여러 세션·여러 시간인가 | 턴 수, 벽시계 |
| V5 모델 특성 | 지시 준수 강도, 과잉 명세 반응, 검증 생략 성향, effort별 차이 | 08 모델 프로파일 |
| V6 런타임 기능 | hook, goal, compaction, 서브에이전트, sandbox, 스킬 로딩 방식 | 09 런타임 프로파일, [[capability-matrix]] |
| V7 컨텍스트 부담 | 상주 토큰, 도구 정의, 중간 결과 크기 | `/context`, `/doctor`, 로그 |
| V8 사용자 개입 비용 | 사람이 확인·승인하는 데 드는 시간과 끊김 | 승인 빈도 × 1회 비용 |
| V9 검증 가능성 | 결과를 코드로 판정할 수 있나(test, lint, schema, diff) | 판정 함수가 존재하는가 |
| V10 동시성·의존성 | 하위 작업이 독립인가, 쓰기 충돌이 있나 | 의존 그래프 |
| V11 실행 비용 | 토큰, 시간, 재시도 비용 | 해결 태스크당 토큰·$ |
| V12 허용 권한 | 어떤 파일·명령·네트워크까지 허용되나 | 권한 설정, 격리 수준 |

## 2. 질문 17개

### Q1. 규칙을 추가할까, 제거할까
주 변수: V2, V3, V5, V9. 추가는 실패 모드를 한 문장으로 말할 수 있고 실제로 관찰됐을 때만 한다. 그 실패를 코드로 판정할 수 있으면(V9) 규칙 대신 테스트·hook으로 간다(Q9). 제거는 "이 규칙이 막던 실패가 지금 모델에서도 재현되나"로 판단하고, 한 묶음씩 빼고 같은 과제로 다시 잰다. 안전·비가역 규칙은 토큰 비용만으로 빼지 않는다.
→ 추가: [[enforcement-placement-and-promotion]] · 제거: [[harness-lightening-and-removal]]

### Q2. 어디에 둘까 (Prompt / Skill / Memory / CLAUDE.md·AGENTS.md / Hook)
주 변수: V3, V9, 발동 빈도, V6. 먼저 "한 번 틀리면 되돌릴 수 있나"를 묻는다. 못 되돌리면 deny rule·hook·sandbox·CI다 [공식 블로그 · 2026-12-16, R2:B6]. 매 세션 적용되는 짧은 규약이면 CLAUDE.md·AGENTS.md, 특정 경로에서만이면 path-scoped rules, 절차면 Skill, 사용자에 관한 사실이면 Memory, 이번 작업에만이면 프롬프트다. Claude Code v2.1.348부터 MEMORY.md는 반드시 따를 지시로 제시되지 않으므로 강제 규칙을 메모리에 두지 않는다 [공식 CHANGELOG · R2:D12].
→ [[enforcement-placement-and-promotion]] · [[skill-vs-hook-vs-claude-md]] · [[memory-vs-claude-md-vs-skill]] · [[steering-mechanisms-official]] · 런타임별 배치: [[cross-harness-portability-and-steering]]

### Q3. Skill로 만들까, Tool로 만들까
주 변수: V9, V7, V6. 모델이 읽고 판단할 절차·체크리스트·템플릿이면 Skill이다. 외부 시스템 접근, 인증, 구조화된 입출력 검증이 필요하면 Tool이다. 둘 다 필요하면 Tool이 접근을 맡고 Skill이 언제·어떻게 쓸지를 맡는다. 같은 기능을 양쪽에 중복 정의하지 않는다.
→ [[mcp-vs-skill]] · [[tool-engineering]] · [[function-calling-tool-design]]

### Q4. CLI, MCP, API 중 무엇으로 연결할까
주 변수: V7, V5, 호출 빈도, 인증 필요. 기본 셸 도구와 기존 CLI(gh 등)로 되면 CLI가 가장 싸다. 인증·세션 관리·반복 다중 턴 호출이 필요하면 MCP다. 이때 도구 정의가 상주 토큰을 먹으므로 Tool Search·지연 로딩을 같이 쓴다 [공식 문서 · R2:D19]. 직접 하네스를 만드는 경우만 API로 붙인다. 도구 축소 이득은 모델 의존적이다. bash를 잘 쓰는 모델은 bash 중심이 싸고, 약한 모델은 typed tool이 도움이 됐다 [preprint · 2609.20804, R4:C-08; 업계 데모 · R5-03].
→ [[mcp-vs-skill]] · [[tool-definition-cost-and-on-demand-loading]]

### Q5. 단일 에이전트인가, 멀티에이전트인가
주 변수: V10, V7, V1, V11. 기본은 단일 에이전트다. 나누는 조건은 세 가지다. 측정된 컨텍스트 비대, 버려도 되는 병렬 탐색, 도구 선택 실패·지시 충돌 [공식 블로그, 고객 사례 기반 · R2:F1]. 나눌 때는 문제 유형이 아니라 컨텍스트 단위로 나누고, 쓰기는 단일 스레드로 둔다 [R3:C9]. 멀티에이전트 260구성 연구에서 SWE-bench Verified는 모든 MAS 구성에서 떨어졌다 [preprint · 2512.08296, V-R5]. Claude Code Agent Teams는 여전히 experimental이다 [R2:D8].
→ [[agent-orchestration]] · [[multi-agent-what-works]] · [[orchestration-failure-family]]

### Q6. planner를 분리할까
주 변수: V5, V1, V4. planning은 약한 모델에서 생존 장치였고(끄면 무편집 종료 27.8%에서 68.6%로 증가), 강한 모델에서는 사후 검증 반복을 줄이는 비용 절감 장치였다 [preprint, 단일 실행 · 2609.20804, R4:C-07]. Claude Code는 최신 모델에서 Todo 도구를 기본으로 끈다 [공식 문서 · R2:D16]. 강한 모델의 짧은 작업이면 별도 planner를 두지 않는다. 여러 세션에 걸치는 작업이면 계획을 파일로 외부화한다(Q12).
→ [[agent-orchestration]] · [[loop-engineering]]

### Q7. evaluator가 필요한가
주 변수: V9, V2, V3. 결과를 코드로 판정할 수 있으면 evaluator보다 테스트다(Q9). 판정이 주관적이고 실패 비용이 크면 별도 세션 evaluator를 둔다. 작성 에이전트가 자기 작업을 리뷰·승인하지 않게 한다 [공식 블로그 · R2:F3]. 분리의 실질 이유가 자기선호보다 컨텍스트 비공유와 저자 라벨 노출 차단일 가능성이 있다. 블라인드 조건에서 자기선호가 사라졌다는 결과가 있지만 서사 제약 선택 과제이고 초록만 확인했으며 코드 리뷰에서는 검증되지 않았다 [preprint 초록 · 2608.18091, R4:C-19]. 리뷰 루프에는 라운드 상한을 둔다 [R2:F4].
→ [[generator-evaluator-separation]] · [[harness-evaluation]]

### Q8. 자체 검증으로 충분한가
주 변수: V5, V9, V2. 검증이 실행 가능한 명령(test, build)이고 하네스가 그 실행 증거를 확인하면 자체 실행으로 충분하다. 텍스트만 있는 완료 응답은 증거가 아니다 [공식 문서, Opus 5.5 가이드 · R2:E3]. Haiku 5.5는 low·medium effort에서 검증 없이 완료를 보고하는 경향이 있어 검증 지시가 필요하다 [R2:A6]. 진화 에이전트의 자기 예측은 수정은 꽤 맞혔지만 회귀는 거의 못 봤다 [preprint · 2604.25850, R4:C-12]. 회귀 판정은 외부에 둔다.
→ [[completion-verification-family]] · [[generator-evaluator-separation]]

### Q9. 결정론적 테스트로 대체할 수 있나
주 변수: V9, 발동 빈도, V11. 지시가 말하는 속성을 코드로 검사할 수 있으면 지시를 지우고 lint·test·CI·hook으로 옮긴다. "도구가 검사할 수 있는 것"은 공식 블로그가 지시에서 빼도 되는 항목으로 꼽는다 [R2:B5]. 린터 오류 메시지에 수정 방법을 넣으면 런타임과 무관하게 전달된다 [업계 사례 · R3:H4]. 판단이 필요한 품질(설계 적절성 등)은 대체할 수 없다.
→ [[enforcement-placement-and-promotion]] · [[environment-engineering]]

### Q10. context reset을 할까
주 변수: V4, V5, V6. reset은 단계가 독립이고 상태가 파일로 외부화됐을 때만 싸다. context anxiety 때문에 넣은 reset은 이후 모델에서 빠진 사례가 있다 [공식 블로그 · R5-18]. 모델에 보이는 토큰 카운트다운이 오히려 anxiety를 만든다는 공식 관찰도 있다 [R2:B10]. 새 모델에서는 reset 없이 먼저 재본다.
→ [[context-reset-vs-compaction]] · [[context-engineering]]

### Q11. compaction이나 context editing을 쓸까
주 변수: V4, V7, V6. 1M 컨텍스트 모델에서는 compaction 임계값이 성능을 거의 바꾸지 않았지만, 금지·절차 지시가 기능 명세보다 약 6배 자주 빠졌다(LLM 판정자 기준, 판정자에 따라 달라짐) [preprint · 2610.31778, R4:C-22, C-24]. 그래서 질문은 "성능"이 아니라 "규칙을 어디에 두면 살아남나"다. 반드시 지킬 규칙은 compaction 뒤 재로드되는 경로나 hook에 둔다. 도구 결과가 크면 context editing으로 지운다. API 하네스에서는 이전 턴을 직접 고치면 에러가 날 수 있다 [공식 문서 · R2:E1].
→ [[context-reset-vs-compaction]] · [[context-compaction-implementations]] · [[state-engineering]]

### Q12. 상태를 외부(파일·DB)에 둘까
주 변수: V4, V3, V10. 작업이 한 세션을 넘거나 여러 에이전트가 같은 진행 상황을 봐야 하면 외부에 둔다. 장기 작업에서는 기능 목록을 전부 failing으로 둔 JSON을 만들고 상태 필드만 바꾸게 한 공식 사례가 있다 [공식 엔지니어링 · R5-17]. checkpoint는 버전 관리를 대신하지 못한다 [공식 문서 · R6-30]. 짧은 단일 세션 작업이면 외부 상태는 비용만 늘린다.
→ [[state-engineering]] · [[reliability-recovery]]

### Q13. 네이티브 장기 실행 기능을 쓸까
주 변수: V6, V4, V11. 런타임이 goal·persistent 기능을 주면 직접 만든 Stop hook 재주입 루프보다 먼저 검토한다. Claude Code `/goal`은 세션 범위 prompt 기반 Stop hook이고 평가자는 대화에 드러난 것만 판정한다 [공식 문서 · R2:D10]. Antigravity `/goal`은 반복 상한이 없다 [R3:X6]. 네이티브를 써도 예산·반복 상한은 하네스 쪽이 맡는다.
→ [[autonomous-execution]] · [[claude-code]] · [[codex]] · [[antigravity]]

### Q14. 감독 시스템(supervisor)이 필요한가
주 변수: V8, V3, V12. 사람 승인이 병목이고 행동의 위험도가 섞여 있으면 분류기형 감독(Claude Code auto mode, Codex auto-review)을 검토한다. 벤더 스스로 "리뷰어는 틀릴 수 있다, 샌드박스는 유지하라"고 쓴다 [공식 문서 · R3:C11]. 한 세션이 신뢰 불가 입력, 민감 데이터, 외부 상태 변경을 모두 가지면 자율 운영을 하지 않는다 [업계 사례 · R6-33].
→ [[trust-security]] · [[autonomous-execution]]

### Q15. 모델을 바꿀 때 무엇을 뺄까
주 변수: V5, V11. 모델 교체는 하네스 재감사 시점이다 [공식 블로그 · R2:F3; 공식 문서 · R3:O2, O3]. effort를 다시 재고, 이전 모델용 지시를 한 묶음씩 빼며 같은 eval을 돌린다. 한꺼번에 다시 쓰면 원인을 분리할 수 없다.
→ [[harness-lightening-and-removal]] · [[model-adaptive-harness]] · 모델별: [[claude-fable-5-2]] · [[claude-opus-sonnet-5-6]] · [[claude-haiku-5-5]] · [[openai-gpt-models]]

### Q16. 효과를 어떻게 검증할까
주 변수: V9, V11. with/without 비교, 재실행 포함, 정확도와 비용을 함께 기록한다. 하네스 교체 효과가 재실행 노이즈 수준이었고 45태스크로는 13pt 차이도 절반만 잡혔다 [preprint, ICLR 2027 제출 상태 · 2610.04433, R4:C-01, V-R4]. 스킬 트리거는 `claude plugin eval`(기본 3회, with/without)이나 should-trigger/near-miss 세트로 잰다 [R6-01, R6-08]. 운영 로그(OTel `skill_activated`, hook 실행 이벤트)를 실사용 신호로 쓴다 [R6-20, R6-21].
→ [[harness-evaluation]] · [[prompt-evaluation-methodology]] · [[harness-cost-measurement]] · [[evaluation-integrity-family]]

### Q17. 비용과 위험을 어떻게 저울질할까
주 변수: V2, V3, V11, V12. 비가역이고 실패 비용이 크면 비용과 무관하게 결정론적 장치를 둔다. 가역이고 실패 비용이 작으면 가장 싼 수단(지시 한 줄 또는 아무것도 안 함)에서 시작해 실패가 관찰되면 올린다. 실행 비용은 해결 태스크당 토큰·$로 잰다. 점수 차 6pp 이내(과업당 1회 실행)에서 과업당 비용이 약 2배 차이 난 사례가 있다 [업계 사례 · R5-02].
→ [[cost-performance]] · [[trust-security]] · [[enforcement-placement-and-promotion]]

## 3. 질문이 여러 개에 걸칠 때

- 질문 하나에 변수 하나가 결론을 정하는 경우가 대부분이다. 가역성(V3)과 검증 가능성(V9)이 가장 자주 결론을 정한다.
- 두 질문의 결론이 충돌하면(예: Q5는 단일, Q14는 감독 필요) 위험 축(V2·V3·V12)을 우선한다.
- 원리 수준의 긴장은 [[harness-design-principles]]의 긴장 표를 본다.

## 적용하지 말아야 할 조건
- 변수 값을 점수로 바꿔 더하지 않는다. 변수는 어느 규칙이 적용되는지 고르는 데만 쓴다.
- 이 문서의 링크 대상이 아직 정리 중이면 해당 결정 트리(05 폴더)를 직접 연다.
- 사용자가 이미 결정한 사항(예: 팀 사용 금지, 특정 hook 유지)을 이 체계로 뒤집지 않는다. 근거가 바뀌었으면 근거만 제시한다.

## 관련 자료
- [[harness-design-principles]] — 규칙의 배경 원리
- [[enforcement-placement-and-promotion]] — Q1·Q2·Q9의 세부 방법론
- [[harness-lightening-and-removal]] — Q1(제거)·Q15의 세부 절차
- [[harness-component-stress-test]] — 제거 판정의 근거 트리
- [[cross-harness-portability-and-steering]] — 런타임별 배치와 이식

## 출처
- 연구 산출물 R2(Anthropic 공식), R3(OpenAI·교차 런타임), R4(학술 preprint), R5(업계 사례), R6(평가 방법)과 독립 검증 V-R2·V-R3·V-R4·V-R5 (모두 2026-12-27). claim ID는 각 행의 출처 URL과 확인 범위를 가진다.
- https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16)
- https://code.claude.com/docs/en/goal, https://code.claude.com/docs/en/memory (2026-12-27 확인, R2 경유)
