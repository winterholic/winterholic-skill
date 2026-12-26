---
name: description-bloat
topic: Description 비대 — frontmatter에 본문까지 넣어 목록 예산을 잠식하고 다른 스킬의 description을 밀어냄
category: 04-anti-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: Anthropic 공식(Agent Skills overview, Claude Code skills 문서) + 내부 분석
tags: [anti-pattern, skills, frontmatter, context-bloat, skill-listing-budget]
status: revised-2026-12-27
revision_note: 1,024자 한도 하나로 쓰던 서술을 표면별로 나눴다. Claude Code 목록은 항목당 1,536자 상한과 컨텍스트 1% 예산으로 작동하고, 예산을 넘으면 덜 쓰는 스킬의 description부터 빠진다는 공식 메커니즘을 반영했다. 오경로 링크를 고쳤다. 2026-12-27 감사 반영: Claude Code listing 상한·예산 수치를 기준일 1회 표기와 [[claude-code]] 링크로 바꿨다.
verification_note: Claude Code 목록 메커니즘은 V-R2 #10에서 공식 문서 원문 대조로 확인(2026-12-27). Codex 수치는 V-R3 #10 확인. 1% 예산의 단위(문자·토큰) 환산은 확인 필요.
---

# Description 비대 안티 패턴

## 핵심 한 줄
**SKILL.md description에 절차·예시·예외까지 넣으면** 매 세션 목록 비용이 커지고, Claude Code에서는 목록 예산을 넘는 순간 **덜 쓰는 다른 스킬의 description이 조용히 빠진다.** 비대한 스킬 하나가 다른 스킬의 자동 발동을 끈다.

> 이론 근거: [[context-rot-length-vs-performance]]. 계열 지도: [[harness-bloat-family]] 3·5절.

## 본문

### 증상
- `description: |` 안에 여러 문단의 설명·예시·규칙이 들어 있다
- 트리거 키워드뿐 아니라 절차·결과 형식·예외 처리까지 들어 있다
- `/doctor`나 `/skill-doctor`가 목록 비용 경고를 낸다(Claude Code)
- 잘 쓰지 않는 스킬이 예전에는 자동으로 뜨다가 어느 순간 안 뜬다

### 표면별 한도 (섞어 쓰면 틀린다)

| 표면 | 한도 | 넘으면 | 근거 |
|---|---|---|---|
| Claude API·claude.ai Agent Skills 스펙 | description 최대 1,024자, name 64자. 메타데이터는 스킬당 약 100토큰 | 스펙 위반 | [R1b:C04 · platform.claude.com Agent Skills overview · 2026-12-27] |
| Claude Code 스킬 목록 | 항목당 description+`when_to_use` 합산 상한에서 잘림(2026-12-27, v2.1.352 기준 1,536자, 현행은 [[claude-code]]. `skillListingMaxDescChars`로 변경 가능) | 뒷부분 절단 | [R1b:C03·R2:D1 · code.claude.com/docs/en/skills · 2026-12-27] |
| Claude Code 목록 전체 예산 | 컨텍스트 윈도우 비율 예산(현행 값은 [[claude-code]]. `skillListingBudgetFraction`, `SLASH_COMMAND_TOOL_CHAR_BUDGET`) | **가장 적게 호출한 스킬부터 description 탈락** | 같은 문서, V-R2 #10 원문 확인 |
| Codex CLI | 0.176.0 이상은 초기 목록에 name과 위치만 싣고 description을 뺀다(`omit_skill_descriptions = false`로 복구). 목록 예산은 컨텍스트의 2%(창 크기 미상이면 8,000자), 최대 10,000토큰 | 이름만으로 트리거 판단 | [R3:C5 · learn.chatgpt.com/docs/build-skills.md · 2026-12-27] |

Claude Code에서 공식 원문은 "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least"이다. 비대의 비용이 더는 토큰만이 아니다. **저사용 스킬이 이름만 남아 자동 발동 근거를 잃는다.** 1M 창 모델에서는 1% 예산이 넉넉해 보이지만, 스킬 수가 늘고 description이 길어지면 같은 일이 생긴다.

### 왜 발생하는가
- "description이 풍부할수록 트리거가 정밀해진다"는 오해
- 본문을 따로 두는 progressive disclosure 미숙
- references/ 없이 모든 것을 SKILL.md 한 파일에 넣는 습관
- 이전 세대 모델의 undertrigger를 막으려고 쓴 장문 문구가 남아 있다([[harness-bloat-family]] 3절)

### description의 실제 역할
- 트리거 결정에 필요한 최소 정보만 둔다
- 무엇을 하는지 한 줄, 언제 쓰는지(트리거 조건), 언제 쓰지 않는지(SKIP)
- 절차·예시·예외는 본문이나 references로 보낸다

### 진단
- Claude Code: `/doctor`가 목록 비용을 추정한다. 자주 안 쓰는 스킬은 `skillOverrides`로 "name-only" 지정할 수 있다 [R1b:C03]
- 항목당 상한을 넘으면 뒷부분이 잘린다. 핵심 트리거 조건을 앞에 둔다
- "예시"나 "예외 처리" 세부가 description에 있으면 본문으로 옮긴다
- 줄 수 기준(예: 50줄 초과면 의심)은 내부 경험칙이다. 공식 기준은 위 표의 문자 수와 예산이다

### 교정
1. **본문 분리**: description은 트리거에만 집중한다
2. **references/ 활용**: 상세는 지연 로드 영역으로 보낸다
3. **저사용 스킬 정리**: 쓰지 않는 스킬은 name-only로 내리거나 제거해 예산을 비운다
4. **트리거 측정**: 줄인 뒤 trigger eval로 발동률을 다시 잰다 [[skill-description-tuning]]

## 적용하지 말아야 할 조건
- 스킬이 몇 개뿐이고 목록 예산이 남는 환경에서는 description을 억지로 줄일 필요가 없다. 트리거 정밀도가 우선이다.
- Codex처럼 description을 기본 노출하지 않는 런타임에서는 description 길이보다 스킬 이름의 목적 표현이 중요하다 [R3:C5].

## 관련 자료
- [[progressive-disclosure]] — 정상 패턴
- [[skill-description-tuning]] — description 정밀화와 trigger eval
- [[skills]] — Skill 컴포넌트
- [[harness-bloat-family]] — 비대 계열 지도
- [[capability-matrix]] — 런타임별 스킬 로딩 차이

## 출처
- Anthropic, Agent Skills overview — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (1,024자·약 100토큰, 확인 2026-05-26·2026-12-27)
- Claude Code, Extend Claude with skills §Skill descriptions are cut short — https://code.claude.com/docs/en/skills (1,536자·1% 예산·저사용 탈락, 확인 2026-12-27)
- OpenAI Codex, Build skills — https://learn.chatgpt.com/docs/build-skills.md (0.176.0 description 미노출, 확인 2026-12-27)
- 연구 claim: R1b-audit.md C03·C04, R2-anthropic.md D1, R3-openai-cross.md C5 (evidence/harness-engineering-20261227/research/), 검증 V-R2 #10, V-R3 #10
- [[progressive-disclosure-anthropic-docs-2026-05-26]] — 2026-05 공식 제약 백업
- 내부 분석 보고서(2026-05-26, 섹션 7.1)
