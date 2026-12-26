---
name: context-reset-vs-compaction
topic: 컨텍스트 전략 결정 체계 — 이어가기·reset·compaction·편집·외부 상태 중 무엇을 언제 쓰나
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: Anthropic harness-design·managed-agents·effective-harnesses 글 · Prompting best practices · Claude Code context-window·CHANGELOG · arXiv 2610.31778·2611.03223(preprint) · Anthropic 쿡북
tags: [context, compaction, context-reset, handoff, context-editing, prompt-caching, subagent, external-state, long-horizon]
status: revised-2026-12-27
revision_note: Sonnet 4.5 context anxiety를 일반 전제에서 모델 특정 역사로 내렸다. 결정 축을 모델명에서 상황 변수(작업 길이·도구 출력량·단계 전환·캐시·규칙 민감도)로 바꾸고 전략 13종을 한 표로 묶었다. compaction이 절차 규칙을 더 잃는다는 preprint 근거와 1M 모델 auto-compact 약 400K를 추가했다. strategic-compaction-phase-boundaries의 단계 경계 표를 흡수했다. 2026-12-27 감사 반영: auto-compact 400K에 기준 버전을 붙이고 claude-code로 링크했다(A2#5).
verification_note: harness-design 글 인용(R1a:C1)은 요약기 경유다. compaction 규칙 손실 수치는 preprint이고 판정자 의존성이 있다. 400K auto-compact는 CHANGELOG상 "rolling out"이다.
---

# 컨텍스트 전략 결정 체계

## 핵심 한 줄
질문은 "reset이냐 compaction이냐"가 아니라 **무엇을 어디서 잃어도 되는가**다. 요약은 큰 줄기를 남기고 세부와 절차 규칙을 잃는다. 그래서 잃으면 안 되는 것(불변 조건, 식별자, 진행 상태)은 먼저 파일·hook·외부 상태로 빼고, 나머지는 작업 길이·도구 출력량·단계 전환·캐시 조건에 맞춰 전략을 고른다.

## 1. 모델 특정 사실과 일반 원리를 분리한다

- **context anxiety는 Sonnet 4.5에서 관찰된 현상이다.** "Claude Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone wasn't sufficient" [Official Eng Research · harness-design-long-running-apps · R1a:C1]. 같은 글에서 Opus 4.5부터 reset을 뺐고, Opus 4.6에서 sprint 구조도 뺐다 [R1a:C1, R5:R5-18 "With Opus 4.5, the behavior was gone"].
- **잔여 컨텍스트를 추적하는 context awareness는 공식상 Sonnet 4.5와 Haiku 4.5만 가진다** [Official Doc · Prompting best practices · R1a:C7]. 이 기능이 없는 모델에 같은 처방을 옮기지 않는다.
- **하네스가 유발하는 anxiety는 남아 있다.** 모델에 보이는 컨텍스트·토큰 잔량 카운트다운이 Fable 5에서 새 세션 제안이나 작업 축소를 유발했고, Fable 5.2에서는 큰 예산 표시를 빼도 성능이 같고 비용이 줄었다 [Official Doc · Fable 5/5.2 가이드 · R2:B10]. 모델 성질이 아니라 하네스 설계 변수로 다룬다.
- 모델별 세부는 [[claude-fable-5-2]], [[claude-opus-sonnet-5-6]], [[claude-haiku-5-5]].

## 2. 창 크기, 유효 길이, 작업 성능은 다르다

- **창 크기**는 넣을 수 있는 양이다. 1M 창이라도 Claude Code의 auto-compact 기본 창은 대부분의 1M 모델에서 창보다 훨씬 작다(2026-12-27, v2.1.334 롤아웃 기준 약 400K, 현행은 [[claude-code]]) [Official Doc · CHANGELOG · R2:D14, V-R2 추가 관찰]. "1M이면 compaction이 거의 안 일어난다"는 전제는 버린다.
- **유효 길이**는 성능이 유지되는 길이다. 길이 자체보다 증거와 비슷한 경쟁 정보가 손실을 키운다는 결과가 있다 [Preprint · 2611.04169 · R4:C-27, 3B 이하 모델 한정]. 장기 검색에서는 창이 차기 훨씬 전에 포기하거나 불확실한 오답으로 끝난다 [Preprint · 2606.29718 · R4:C-29].
- **작업 성능**은 벤치마크마다 다르다. 1M 모델(Opus 4.6, GPT-5.4)은 compaction 임계값 160K에서 380K 사이 변화에 측정 가능한 차이가 없었고, 400K 모델(GPT-5.3-Codex)은 낮은 임계에서 크게 떨어졌다 [Preprint · 2610.31778 · R4:C-22, 조건당 2회]. 벤치마크 결과를 실사용 성능으로 일반화하지 않는다.
- 근저 이론: [[context-rot-length-vs-performance]].

## 3. compaction이 잃는 것

- **세부 사실.** 공식 쿡북에서 high-level 사실은 3/3 보존, 부록 표의 구체 수치는 0/3 소실 [Official cookbook · [[harness-cost-measurement]] §2].
- **절차·금지 규칙.** 실제 세션 44개(제약 269개)에서 "작업 방식·금지" 지시가 기능 명세보다 약 6배 자주 빠졌다. 디스크에서 다시 읽을 수 있는 것은 남았다 [Preprint · 2610.31778 §4.2 · R4:C-24, V-R4 #14]. 탈락 판정은 LLM judge이고 다른 판정자로는 탈락률이 달랐다.
- **남아도 약해진다.** 규칙이 요약에 남은 compacted run의 위반률 21.1%는 전체 컨텍스트 8.1%의 2.6배였다. FIFO 같은 선택적 압축은 규칙을 84.1% 잃었다 [Preprint · 2611.03223 · R4:C-25, V-R4 #15].
- **결론.** 중요한 불변 조건은 compaction 밖에 둔다. Claude Code는 compaction 뒤 루트 CLAUDE.md, unscoped rules, auto memory를 디스크에서 다시 읽는다 [Official Doc · R2:D13]. 반드시 지켜야 하는 규칙은 hook·deny rule로 옮긴다([[enforcement-placement-and-promotion]]).
- **스킬 재첨부 한도.** compaction 뒤 스킬은 최근 호출 순으로 스킬당 앞 5,000토큰, 합계 25,000토큰까지만 다시 붙는다 [Official Doc · R2:D4]. 스킬의 핵심 규칙은 SKILL.md 앞부분에 둔다.
- **도구 결과.** compaction 뒤 업로드·저장된 도구 결과는 재첨부되지 않고, 최근 수정 파일 경로는 최대 5개만 전달된다 [Official Doc · CHANGELOG v2.1.333·v2.1.345 · R2:D14].

## 4. 전략 13종

| 전략 | 무엇을 하나 | 쓰는 조건 | 대가 |
|---|---|---|---|
| continuous session | 그대로 이어간다 | 창 여유가 있고 단계가 이어진다 | 길어질수록 경쟁 정보 누적 |
| reset(새 창) | 비우고 다시 시작한다 | 단계가 끝났고 상태가 파일에 있다 | 인계 산출물 품질에 의존 |
| compaction | 요약으로 대체한다 | 세부를 잃어도 되는 긴 작업 | 세부·절차 규칙 손실 |
| context elision | 큰 출력을 stub으로 줄인다 | 도구 출력이 크고 규칙 기반으로 골라낼 수 있다 | 캐시 무효화 가능 |
| tool result truncation/clearing | 오래된 도구 결과를 지운다 | 도구 결과가 컨텍스트의 대부분이다 | 다시 필요하면 재조회 |
| context editing(API) | `clear_tool_uses`·`clear_thinking`으로 지운다 | 자체 API 하네스 | 베타 헤더·모델 조건 |
| selective retrieval | 필요한 것만 찾아 넣는다 | 저장소·문서가 크다 | 검색 실패 시 누락 |
| handoff | 다음 세션용 문서를 쓴다 | 사람·다음 세션이 이어받는다 | 작성 비용 |
| external state | 진행 상태를 파일·git에 둔다 | 여러 세션에 걸친 작업 | 덮어쓰기 관리 |
| external memory | 세션 간 학습을 메모리에 둔다 | 반복되는 사실·선호 | 잘못된 노트가 매 세션에 실린다 |
| prompt caching | 앞부분을 재사용한다 | 앞부분이 안정적이다 | 앞부분을 바꾸는 압축과 충돌 |
| subagent isolation | 탐색을 다른 창에서 한다 | 버릴 수 있는 대량 탐색 | 토큰 2.6배 이상 가능 |
| forked context | 현재 맥락 전체를 복제해 분기한다 | 같은 맥락에서 병렬 시도 | 비용 복제, 격리 효과 약함 |

근거와 주의:
- **elision을 요약보다 먼저.** 규칙 기반 elision 뒤 LLM 요약을 하는 방식이 비용이 가장 낮았다(8개 패널 중 7개). 되돌리기용 recall 도구는 거의 호출되지 않았다 [Preprint · 2609.20804 · R4:C-05·C-06, 오픈 모델·단일 실행]. 구현 사례는 [[context-compaction-implementations]].
- **캐시 충돌.** 관찰을 생략하면 매 요청 히스토리가 바뀌어 프롬프트 캐시가 깨진다(SWE-agent 문서). 토큰을 줄였다고 보고하기 전에 cache read 변화를 같이 본다. Claude Code는 200K 이상 대화가 약 54분 유휴하면 1시간 캐시 만료 전에 요약한다(v2.1.299) [R2:D14]. 캐시 TTL은 [[cost-performance]].
- **이전 턴 편집 금지(모델 조건).** preserved thinking 모델(Fable 5.2, Opus 5.6 등)에서 시스템 프롬프트·이전 메시지를 바꾸면 thinking 블록이 무효가 되고 API가 400을 낸다. 이력 축소는 context editing이나 compaction으로만 한다 [Official Doc · R2:E1, R1a:C9]. Claude Code 사용자는 런타임이 처리한다.
- **external state.** 공식은 창을 비울 때 compaction 대신 새 창에서 파일시스템으로 상태를 재발견하는 쪽을 고려하라고 한다 [R1a:C7]. 진행 파일은 JSON이 Markdown보다 덜 덮어써졌다 [Official Eng Research · R5:R5-17]. 외부 상태와 read-only 감사로 장기 작업 점수가 오른 사례가 있다 [Preprint · 2608.01964 · R4:C-17, 감사자가 토큰의 19~38%].
- **모델 노트만으로는 부족할 수 있다.** Cognition은 모델이 쓴 노트만 믿으면 성능이 떨어져 자체 compaction을 유지했다 [Industry Case · R5:R5-20]. Amp는 handoff를 도입했다가 2026-05에 90% 자동 compaction으로 되돌렸다 [Industry Case · R5:R5-15]. 같은 질문에 벤더 답이 갈린다.
- **subagent 경계는 compaction 경계와 같다.** 서브에이전트에 넘긴 맥락은 돌아오지 않고 결과만 돌아온다. 상속 범위는 [[subagent-context-inheritance]], 비용은 [[harness-cost-measurement]] §5.

## 5. 입력 변수별 조건부 규칙

- **작업 길이.** 한 세션에 끝나면 continuous. 여러 세션이면 시작부터 external state(진행 파일·git 커밋)를 둔다. 사람이 이어받으면 handoff를 쓴다.
- **도구 출력량.** 컨텍스트 대부분이 도구 결과라면(쿡북 baseline 96.3%) 프롬프트를 줄이지 말고 clearing·elision·selective retrieval을 먼저 쓴다.
- **단계 전환.** 아래 표처럼 논리 경계에서 수동으로 정리한다. 자동 compaction이 작업 한복판에 터지면 변수명·경로·부분 상태를 잃는다.

| 전환 | 정리? | 이유 |
|---|---|---|
| 정찰 → 계획 | 예 | 정찰 맥락은 크고 계획이 증류 산출물이다 |
| 계획 → 구현 | 예(계획을 파일에 쓴 뒤) | 구현에 집중한다 |
| 구현 → 테스트 | 경우에 따라 | 테스트가 최근 코드를 참조하면 유지 |
| 디버그 → 다음 기능 | 예 | 디버그 흔적이 무관 작업을 오염시킨다 |
| 구현 한복판 | 아니오 | 부분 상태 손실 비용이 크다 |
| 실패한 접근 뒤 | 예 | 막다른 추론을 비운다 |

  이 표는 내부 경험 규칙이다(출처 미기록 내부 이식분). Claude Code에서는 `/compact <초점 지시>`로 요약 방향을 줄 수 있다. 정리 전에 계획을 파일로 쓴다. todo 도구는 모델·버전에 따라 기본 제공되지 않는다 [Official Doc · R2:D16].
- **캐시.** 앞부분이 안정적이고 반복 호출이 많으면 앞부분을 건드리는 압축을 피하고 뒤쪽 도구 결과만 지운다.
- **규칙 민감도.** 금지·절차 규칙이 많고 위반 비용이 크면 compaction을 늦추는 것으로는 부족하다. 규칙을 재로드 경로(루트 CLAUDE.md)나 hook으로 옮긴다.

## 적용하지 말아야 할 조건

- Sonnet 4.5 시절 reset 처방을 현행 모델에 그대로 쓰지 않는다.
- 단일 Q&A나 짧은 작업에 handoff·external state를 만들지 않는다.
- 벤치마크의 "compaction-friendly" 결과로 실사용 장기 세션의 규칙 준수를 보증하지 않는다.

## 관련 자료
- [[context-engineering]] — 컨텍스트 영역 hub
- [[harness-cost-measurement]] — 압축 손실 프로파일, 서브에이전트 세금
- [[context-compaction-implementations]] — OpenHands·SWE-agent 구현
- [[context-preselection-repomap]] — selective retrieval 구현
- [[subagent-context-inheritance]] — 서브에이전트·fork가 물려받는 것
- [[memory]] — external memory
- [[state-engineering]] — 외부 상태 설계 hub
- [[context-anxiety-anthropic-managed-agents-2026-05-26]] — Sonnet 4.5 시절 verbatim 백업

## 출처
- https://www.anthropic.com/engineering/harness-design-long-running-apps (2026-03-24 게시, 2026-12-27 docs-page 요약기 경유)
- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (full, 요약 경유)
- https://claude.com/blog/harnessing-claudes-intelligence (2026-04-02, V-R5 confirmed)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (2026-12-27, full)
- https://code.claude.com/docs/en/context-window, https://code.claude.com/docs/en/skills, Claude Code CHANGELOG v2.1.299·v2.1.333·v2.1.334·v2.1.345 (2026-12-27)
- arXiv 2610.31778, 2611.03223, 2609.20804, 2608.01964, 2611.04169, 2606.29718 (모두 preprint, 2026-12-27)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1a C1·C7·C9, R2 B10·D4·D13·D14·D16·E1, R4 C-05·06·17·22·24·25·27·29, R5 R5-15·17·18·20
