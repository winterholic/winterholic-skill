---
name: context-engineering
topic: 창 크기와 유효 길이, 도구 결과·compaction·캐시를 다루는 컨텍스트 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R2:B10·D13·D14·D15·E1·E2·C4, R3:D2·D3, R4:C-05·C-06·C-09·C-22·C-24·C-25·C-27·C-28·C-29, R5-06·R5-15·R5-20, harness-cost-measurement(쿡북 A/B)
tags: [context-window, context-rot, compaction, tool-results, prompt-cache, rule-loss]
status: active
verification_note: 사실은 R2·R3·R4·R5 연구 파일과 V-R2·V-R4·V-R5 검증(2026-12-27)에서 가져왔다. C-24 의 보존률 81%는 판정자 의존(다른 계열 판정자는 탈락 24.5%)이라는 V-R4 단서를 반영했다. 런타임 수치는 claude-code 프로파일이 정본이다.
revision_note: 2026-12-27 감사 반영: 원칙 5에서 auto-compact 400K 수치를 지우고 [[claude-code]] 링크로 바꿔 '수치를 고정하지 않는다'와의 자기모순을 풀었다. 원칙 3의 6배에 판정자 의존 단서를 붙였다.
---

# 컨텍스트 엔지니어링

## 핵심 한 줄
창이 크다고 유효 길이가 긴 것은 아니다. 컨텍스트를 채우는 주범은 도구 결과이고, compaction 의 진짜 손실은 성능보다 규칙이다.

## 언제 이 hub 를 여나
- "1M 컨텍스트인데 왜 긴 세션 후반에 지시를 잊어?"
- "compaction 이 자주 도는데 handoff 문서로 바꿔야 해?"
- "컨텍스트가 너무 빨리 차. 뭘 줄여야 해?"
- "세션 중에 '이건 하지 마'라고 했는데 나중에 또 해."
- "프롬프트 캐시 적중률을 올리려면 하네스를 어떻게 짜야 해?"

## 핵심 원칙
1. **창 크기와 유효 길이는 다르다.** 긴 입력에서 성능이 떨어지는 현상은 여러 연구에서 재현됐다([[context-rot-length-vs-performance]]). 다만 원인은 길이 자체보다 증거와 비슷하거나 충돌하는 정보의 경쟁일 수 있다. 중립 filler 는 32K 까지 비용이 거의 없었고, 증거와 같은 형식의 문장과 경쟁값이 손실을 키웠다 [R4:C-27, preprint, 3B 이하 모델·합성 1태스크]. 장기 검색에서는 창이 차기 훨씬 전에 포기하거나 불확실한 오답을 냈다 [R4:C-29, abstract].
2. **컨텍스트를 채우는 것은 대부분 도구 결과다.** 공식 쿡북 A/B 에서 파일 읽기 결과가 입력의 96.3%였고 추론 텍스트는 1.7%였다([[harness-cost-measurement]]). 프롬프트 문구를 다듬어도 이 비중은 거의 바뀌지 않는다. 규칙 기반으로 큰 도구 출력을 먼저 잘라내고 LLM 요약은 나중에 하는 방식이 8개 패널 중 7개에서 비용이 가장 낮았다 [R4:C-05, preprint, 태스크당 1회 실행].
3. **compaction 의 손실은 규칙에 몰린다.** 1M 모델에서 compaction 임계값(160K–380K)은 성능을 측정 가능하게 바꾸지 않았다 [R4:C-22]. 반면 실제 세션에서 작업 방식·금지 지시는 기능 명세보다 약 6배 자주 떨어졌다(LLM 판정자 기준, 다른 계열 판정자로는 수치가 달라짐) [R4:C-24, V-R4]. 규칙이 요약에 남아 있어도 compacted run 의 위반률(21.1%)이 전체 컨텍스트(8.1%)의 2.6배였다 [R4:C-25]. 모두 preprint 다.
4. **규칙은 compaction 을 견디는 경로에 둔다.** Claude Code 는 compaction 뒤 루트 CLAUDE.md, unscoped rules, auto memory 를 디스크에서 다시 읽는다 [R2:D13]. 대화 중에만 있던 지시는 이 경로에 없다. 진짜 금지 행동은 컨텍스트 문장이 아니라 hook·권한으로 막는다. 세부 런타임 동작은 [[claude-code]]가 정본이다.
5. **1M 이면 compaction 이 거의 없다는 전제는 깨졌다.** Claude Code 의 auto-compact 기본 창이 1M 모델에서 창 전체보다 훨씬 앞당겨졌다 [R2:D14]. 런타임 기본값은 수시로 바뀌므로 hub 에 수치를 두지 않는다. 현행 값은 [[claude-code]].
6. **캐시는 append-only 접두부가 전제다.** preserved thinking 모델에서 시스템 프롬프트·도구·이전 메시지를 요청 사이에 바꾸면 thinking 블록이 무효가 되고 API 가 400 을 낸다 [R2:E1]. 대화 중 effort 를 top-level 로 바꾸면 메시지 캐시가 무효가 된다 [R2:C4]. Factory 는 운영에서 입력의 98%를 캐시에서 읽는다고 보고했다. 이는 요청 단위 평균이고 토큰 가중 시 91.5%다 [R5-06, V-R5 정정]. OpenAI 도 도구를 append-only 로 관리하라고 쓴다 [R3:D3].
7. **모델에게 보이는 잔량 카운트다운은 해가 될 수 있다.** Fable 5 에서는 잔량 표시가 새 세션 제안이나 작업 축소를 유발했고, Fable 5.2 에서는 큰 예산 표시를 빼도 성능이 같고 비용이 줄었다 [R2:B10]. 모델 의존 거동이다.
8. **reset·compaction·handoff 선택은 증거가 엇갈린다.** Amp 는 Handoff 를 도입했다가 7개월 만에 자동 compaction 으로 되돌렸지만 eval 수치를 내지 않았다 [R5-15]. Cognition 은 모델이 스스로 쓴 노트만 믿으면 성능이 떨어져 자체 compaction 을 유지했다(구세대 모델) [R5-20]. 사용자 환경 실측으로 정한다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 컨텍스트가 빨리 참 | 먼저 입력 구성을 잰다. 도구 결과가 크면 출력 절단·elision·탐색 위임을 검토 | [[harness-cost-measurement]], [[context-compaction-implementations]] |
| 도구 정의가 턴 0 을 크게 차지 | Tool Search·on-demand 로딩 | [[tool-definition-cost-and-on-demand-loading]], [[tool-engineering]] |
| 무엇을 넣을지 고르는 문제 | 구조 그래프·임베딩·에이전트 탐색 중 선택 | [[context-preselection-repomap]] |
| 세션 중 받은 금지·절차 지시 | 대화에 두지 말고 CLAUDE.md·rules·hook 으로 고정 | [[enforcement-placement-and-promotion]] |
| 장기 작업에서 compaction 이 반복 | 단계 경계에서 계획을 파일로 쓰고 압축. 상태는 대화 밖 파일에 | [[strategic-compaction-phase-boundaries]], [[state-engineering]] |
| reset·compaction·handoff 중 선택 | 모델 세대와 실측 손실로 판단 | [[context-reset-vs-compaction]] |
| 오래된 버전 문서·상충 규칙이 함께 로드됨 | 줄이기보다 경쟁 정보 제거를 먼저 | [[instruction-file-decay]] |
| 자체 API 하네스에서 이력 축소 | 이전 턴 편집 대신 context editing 이나 compaction 만 사용 [R2:E1·E2] | [[claude-code]] |
| "지금 컨텍스트 얼마 남았어?" | 네이티브 미터로 답하고 설치 감사는 별도 | [[context-budget-live-vs-audit]] |

## 적용하지 말아야 할 조건
- "1M 모델은 compaction 을 신경 쓸 필요 없다"로 확대하지 않는다. 성능 무변화는 규칙 보존을 뜻하지 않는다 [R4:C-22·C-24].
- "길이가 무조건 나쁘다"는 강한 문장을 쓰지 않는다. C-27 은 3B 이하 결과라 프런티어 모델에 대한 반박도 아니다. 두 방향 모두 단정하지 않는다.
- Amp 사례 하나로 handoff 를 폐기하지 않는다 [R5-15].
- 요구사항 보존이 중요한 장기 생성 작업에 공격적 압축을 기본으로 걸지 않는다. 한 연구에서 context compression 은 점수를 깎았다 [R4:C-09, ProgramBench·2개 모델 한정].
- 되감기용 저장소(recall)를 만들 때 "쓰일 것"이라고 가정하지 않는다. 64개 설정 중 36개에서 한 번도 호출되지 않았다 [R4:C-06].
- 모든 규칙을 hook 으로 올리지 않는다. 조직 정책 채널(문서 삽입·정책 도구)은 전체 컨텍스트에서 위반이 0이었다 [R4:C-25]. 과잉 hook 은 [[hook-noise]]를 낳는다.

## 측정 지표
- 입력 토큰 중 도구 결과 비중
- 캐시 적중률(요청 단위와 토큰 가중을 구분)
- 세션당 compaction 횟수
- compaction 뒤 규칙 위반률(세션 초반에 준 금지 지시를 canary 로 심어 확인)
- 해결 과업당 토큰

## 관련 자료
- [[context-reset-vs-compaction]] — 종합 컨텍스트 전략 결정 체계(정본)
- [[context-rot-length-vs-performance]] — 길이와 성능의 관계, 경쟁 정보 단서
- [[context-preselection-repomap]] — 넣을 것을 고르는 축
- [[context-compaction-implementations]] — 압축 구현 유형(이벤트 소싱, elide, 서버측 불투명 compaction)
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의 비용과 Tool Search
- [[strategic-compaction-phase-boundaries]] — 단계 경계 수동 압축
- [[context-engineering-principles]] — attention budget 원리(공식)
- [[harness-cost-measurement]] — 도구 결과 96.3% 실측과 compaction 손실 프로파일
- [[claude-code]] — compaction·캐시·CLAUDE.md 재로드 런타임 사실
- [[cost-performance]] — 캐시와 비용을 품질과 함께 보는 법

## 출처
- Claude Code CHANGELOG·Memory·Context window 문서 (R2:D13·D14, 확인일 2026-12-27): https://code.claude.com/docs/en/memory, https://code.claude.com/docs/en/context-window
- Claude API prompt caching, effort, compaction, context editing (R2:C4·D15·E1·E2): https://platform.claude.com/docs/en/build-with-claude/
- Prompting Claude Fable 5 / 5.2 (R2:B10)
- OpenAI Prompt caching, Compaction (R3:D2·D3): https://developers.openai.com/api/docs/guides/prompt-caching.md
- arXiv preprint 2609.20804, 2609.32459, 2610.31778, 2611.03223, 2611.04169, 2606.29718 (R4)
- Factory "Droid 1.0" https://factory.com/news/frontier-harness, Amp https://ampcode.com/news/neo, Cognition https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges (R5-06·R5-15·R5-20)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R2-anthropic.md, R4-academic.md, R5-industry.md, V-R4.md, V-R5.md
