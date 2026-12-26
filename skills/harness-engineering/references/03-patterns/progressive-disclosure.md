---
name: progressive-disclosure
topic: Progressive Disclosure — 색인은 상시, 본문은 필요할 때. 스킬·규칙·도구·메모리에 공통인 컨텍스트 적재 원리
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: principle
source: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills · https://code.claude.com/docs/en/skills · https://code.claude.com/docs/en/memory · Tool search tool 문서 · Codex Build skills 문서
tags: [progressive-disclosure, lazy-load, skills, rules, tool-search, memory, listing-budget, compaction]
status: revised-2026-12-27
revision_note: "Skill 전용 공식 패턴"에서 스킬·path-scoped rules·Tool Search·auto memory에 공통인 원리로 넓혔다. Claude Code listing 예산(1%·1,536자)과 compaction 재첨부 한도(스킬당 앞 5,000토큰·합계 25,000)를 수명주기 관점으로 반영했다. "reference 1개만"을 "질문 복잡도에 비례"로 완화했다. 스킬 3단계 토큰 표는 skills로 넘겼다. 2026-12-27 감사 반영: listing 수치를 claude-code 링크로 바꿨다(A2#5).
---

# Progressive Disclosure

## 핵심 한 줄
매 턴 보이는 것은 **무엇이 있는지 알려 주는 색인**만 두고, 본문은 필요할 때 불러온다. 이 원리는 스킬만의 것이 아니라 규칙·도구·메모리에도 같은 형태로 쓰인다. 다만 색인 자체에도 예산이 있고, 불러온 본문은 compaction 뒤 일부만 돌아오므로 **무엇을 앞에 두느냐**까지가 설계다.

> 근저 이론: [[context-rot-length-vs-performance]]. 고신호 토큰만 넣는 것이 긴 컨텍스트 성능 저하를 피하는 직접 수단이다.

## 1. 원리

Anthropic은 스킬을 "table of contents, then specific chapters, and finally a detailed appendix"에 비유하며 이를 progressive disclosure로 명명했다 [Official Eng Research · equipping-agents · [[progressive-disclosure-anthropic-docs-2026-05-26]]].

같은 원리가 공식 기능 여러 곳에 있다.

| 표면 | 상시 노출(색인) | 필요할 때(본문) | 근거 |
|---|---|---|---|
| Claude Code 스킬 | 이름 + 예산 안의 description | 호출 시 SKILL.md, 이후 번들 파일 | [[skills]] |
| path-scoped rules | 없음 | 경로가 맞을 때 로드 | [[rules]] |
| 하위 CLAUDE.md | 없음 | 해당 디렉터리 작업 시 on-demand | [Official Doc · R2:D13] |
| Tool Search | 검색 도구 | `defer_loading: true` 도구는 찾을 때 정의 로드 | [Official Doc · R2:D19], [[tool-definition-cost-and-on-demand-loading]] |
| auto memory | `MEMORY.md` 앞 200줄 또는 25KB | 주제 파일은 on-demand | [Official Doc · R2:D12], [[memory]] |
| Codex CLI 스킬(0.176.0+) | 이름과 위치만 | description도 본문 쪽으로 이동 | [Official Doc · R3:C5] |

## 2. 색인에도 예산이 있다

- Claude Code 스킬 listing은 모델 컨텍스트 창에 비례하는 예산을 쓰고, 넘치면 가장 적게 호출한 스킬부터 description이 빠진다. 항목당 `description`+`when_to_use`에도 절단 상한이 있다. 현행 값은 [[claude-code]] [Official Doc · R2:D1, V-R2 #10].
- 함의: 색인이 커지면 덜 쓰는 항목이 조용히 사라진다. 색인 항목은 "언제 이것을 열어야 하나"만 담는다. 트리거 문구 설계는 [[skill-description-tuning]].
- 1,024자는 API·Agent Skills 스펙 경로의 한도다. 여러 런타임에 배포하면 1,024자를 기준으로 둔다.

## 3. 불러온 본문의 수명주기

- 스킬 본문은 호출 때 한 번 주입되고 다시 읽히지 않는다. auto-compaction 뒤에는 스킬마다 가장 최근 호출의 **앞 5,000토큰**만, 합계 **25,000토큰**까지 최근 호출 순으로 재첨부된다. compaction 뒤 스킬 목록은 다시 전송된다(v2.1.304) [Official Doc · R2:D4].
- 함의: 라우팅 규칙과 핵심 지시를 SKILL.md 앞쪽에 둔다. 뒤쪽 세부는 reference 파일로 빼서 필요할 때 다시 읽게 한다. 여러 스킬을 한 세션에 쓰면 오래된 스킬은 통째로 빠질 수 있다.
- 루트 CLAUDE.md와 unscoped rules는 compaction 뒤 디스크에서 다시 읽힌다 [R2:D13]. 반드시 남아야 하는 짧은 규칙은 그쪽에, 세부 절차는 스킬·reference에 둔다. 상세는 [[context-reset-vs-compaction]] §3.

## 4. 얼마나 불러올까: 질문 복잡도에 비례

이전 판은 "reference 1개만"을 기본으로 했다. 단일 사실 질문에는 맞지만 설계 질문에서는 결정 근거가 빠진다. 이 스킬의 진입 규칙은 다음과 같다.

| 질문 | 로드 범위 |
|---|---|
| 단일 사실("재첨부 한도가 얼마야") | 문서 1개 |
| 선택 질문("hook이냐 스킬이냐") | 결정 트리 1개 + 관련 컴포넌트 1개 |
| 설계 질문("장기 작업 하네스 어떻게 짜") | hub 1개 + 결정 트리 1~2개 + 모델 또는 런타임 프로파일 1개 |

상한을 두는 이유는 비용과 경쟁 정보다. 많이 읽을수록 서로 다른 시점의 주장이 섞여 낡은 사실이 끼어들 위험도 커진다. 부족하면 한 번 더 읽는 편이 처음부터 통째로 읽는 것보다 싸다.

## 5. 이 스킬의 구조

- `SKILL.md`: 진입점과 라우팅(Level 2)
- `INDEX.md`: 사용자 질문 키워드에서 reference로 가는 지도
- `references/01`에서 `07`: 기초·컴포넌트·패턴·안티패턴·결정 트리·사례·이론
- `references/08-model-profiles`, `09-runtime-profiles`: 모델 특성과 런타임 기능을 분리한 프로파일
- `references/10-domains`: 영역별 hub(요약과 지도만)
- `references/99-sources`: 1차 자료 스냅샷

## 6. 흔한 실수

- 본문 비대: 한 파일에 모든 걸 넣어 호출할 때마다 안 쓰는 80%까지 싣는다.
- 색인 부재: reference는 많은데 언제 무엇을 열지 안내가 없다.
- 핵심을 뒤에 둠: compaction 뒤 앞 5,000토큰만 돌아오는데 중요한 규칙이 뒤쪽에 있다.
- 색인 과적: description을 키워 listing 예산을 밀어내고 덜 쓰는 스킬을 사라지게 한다.

## 적용하지 말아야 할 조건

- 매 턴 반드시 지켜져야 하는 규칙을 on-demand 쪽에 두지 않는다. 불러오지 않으면 없는 것과 같다. 그런 규칙은 CLAUDE.md나 hook이다.
- 항목이 몇 개 안 되는 작은 스킬을 억지로 여러 파일로 쪼개지 않는다. 파일을 여는 왕복 비용이 더 크다.

## 관련 자료
- [[skills]] — 스킬 3단계·필드·수명주기 canonical
- [[skill-description-tuning]] — 색인 문구(트리거) 설계와 측정
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의에 같은 원리 적용
- [[rules]] · [[memory]] · [[claude-md]]
- [[description-bloat]] — 색인 비대 안티패턴
- [[context-engineering]] — 컨텍스트 영역 hub

## 출처
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (2026-05-26 verbatim 확보)
- https://code.claude.com/docs/en/skills §Skill descriptions are cut short, §Skill content lifecycle (2026-12-27, docs-page 원문 대조: V-R2)
- https://code.claude.com/docs/en/memory (2026-12-27, docs-page)
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (2026-12-27, docs-page)
- https://learn.chatgpt.com/docs/build-skills.md (2026-12-27, docs-page)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R2 D1·D4·D12·D13·D19, R3 C5
