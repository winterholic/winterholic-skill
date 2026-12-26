---
name: 2026-06-claude-code-updates
topic: 2026년 6월 Claude Code 변경사항 다이제스트 (v2.1.158–2.1.193, Week 23–26) + Sonnet 5
category: 01-fundamentals
added: 2026-07-07
source: https://code.claude.com/docs/en/whats-new (확인일 2026-07-07, WebFetch 직접) · https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5 (검색 확인)
tags: [2026-06, nested-subagents, fallback-model, sonnet-5, 1m-context, permissions, mcp-login]
volatility: runtime
status: historical
revision_note: 2026-12-27 historical 전환. 시점 기록으로만 보존하고 현재 상태는 claude-code 런타임 프로파일로 옮겼다. '중첩 5단계'와 '1M이면 reset 필요성 감소' 서술에 현행 정정을 붙였다.
verification_note: whats-new 페이지 본문 직접 fetch로 Week 23–26 전부 확증. Sonnet 5 항목은 검색 결과 다수 일치(platform docs 3개 페이지)이나 원문 직접 fetch는 미수행 — 세부 수치(+30% tokenizer)는 확인 필요. 검색 요약의 "중첩 3단계"는 공식 whats-new의 "5단계"와 충돌 → 공식 우선.
---

# 2026년 6월 Claude Code 업데이트 다이제스트

> 현재 상태는 [[claude-code]] 또는 [[claude-fable-5-2]] 를 보라. 이 문서는 2026-07-07 시점 기록이다(historical).
>
> **정정(2026-12-27)**: ① 서브에이전트 중첩의 현행 기본은 메인 대화 아래 **3층**이다(sub-agents 문서 직접 확인). 아래 "5단계"는 현행이 아니다. ② Sonnet 5는 현행 모델이 아니다. 현행 lineup은 [[claude-opus-sonnet-5-6]]. ③ "1M이면 reset 필요성 감소" 함의는 auto-compact 기본 창이 대부분의 1M 모델에서 약 400K로 바뀐 뒤(v2.1.334) 그대로 쓸 수 없다. ④ Sonnet 5 tokenizer +30%는 끝내 확인하지 못했다.

## 핵심 한 줄
6월 한 달(Week 23–26)에 하네스 결정에 영향 주는 변화 4묶음: **서브에이전트 중첩 스폰(당시 기록 5단계, 현행 기본 3층)** · **권한 룰의 파라미터 매칭 `Tool(param:value)`** · **MCP 헤드리스 인증(`claude mcp login`)** · **Sonnet 5 기본 모델 + 1M 컨텍스트**.

## 본문

### Week 24 (6/8–12, v2.1.166–176) — 서브에이전트·모델 폴백
- **서브에이전트가 자기 서브에이전트를 스폰 가능** — background 체인은 **5단계 깊이 캡** (공식 표현: "background chains are capped at five levels deep"). 검색 요약에 도는 "3단계"는 오류.
  > ⚠️ **[2026-08-26] 이 수치는 현행이 아니다.** 이후 v2.1.217에서 중첩이 **기본 비활성**이 됐다가 v2.1.219에서 **depth 3 기본**으로 돌아왔다(`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`). **6월의 "5단계"와 7월의 "1 → 3"이 숫자 계보상 이어지지 않아, 6월 값이 background chain 한정의 별개 축이었는지는 미해결이다(확인 필요).** 현행 → [[2026-07-08-claude-code-updates]] · [[../02-components/subagent-context-inheritance]]
- `fallbackModel` — 주 모델 과부하 시 순서대로 시도할 폴백 모델 최대 3개 설정.
- `/cd` — 세션 중 작업 디렉토리 이동, prompt cache 유지.
- `--safe-mode` — 모든 커스터마이징(hook·skill·plugin) 끄고 기동. **하네스 자체가 문제인지 진단할 때의 공식 격리 도구** — 본 스킬의 "지금 셋업 어디가 약해" 진단 절차에 활용 가능.

### Week 25 (6/15–19, v2.1.178–183) — 권한·설정
- **deny/ask 룰이 tool 파라미터 매칭 지원**: `Tool(param:value)` 형식, 예 `Agent(model:opus)`. 기존 도구 단위 룰보다 세밀한 gating 가능 — hook으로 강제하던 것 일부를 permission rule로 내릴 수 있음.
- `/config key=value` — 프롬프트에서·`-p` 모드에서·Remote Control에서 임의 설정 변경.
- auto 모드가 사용자가 요청 안 한 파괴적 git 명령 차단.
- Artifacts: 세션 출력을 claude.ai 라이브 페이지로 (Team·Enterprise beta).

### Week 26 (6/22–26, v2.1.185–193) — MCP·복구
- `claude mcp login` / `logout` — 인터랙티브 `/mcp` 메뉴 없이 셸에서 MCP 서버 인증. **헤드리스·CI 환경에서 MCP 인증 가능해짐** — "인터랙티브 인증 MCP는 headless에서 부재" 전제가 부분 완화.
- `/rewind`가 `/clear` 이전 대화로 복귀 가능 — `/clear`가 비가역이라는 전제 폐기.
- background 서브에이전트의 권한 프롬프트가 auto-deny 대신 메인 세션에 표면화.
- shell 모드(`! cmd`)가 명령 출력에 바로 반응 (두 번째 프롬프트 불필요).

### Week 23 (6/1–5, v2.1.158–165)
- auto 모드가 Bedrock·Google Agent Platform·Microsoft Foundry에서 가용 (Opus 4.7/4.8).
- `acceptEdits` 모드에서 코드 실행 가능 파일 쓰기 전 확인 (safer automatic edits).
- `/plugin list` · managed 배포용 버전 요구사항.

### Sonnet 5 — 기본 모델 + 1M 컨텍스트 (6월 말~7월 초)
- Claude Code 기본 모델이 Sonnet 5로 전환. **1M 토큰 컨텍스트가 기본이자 최대** (더 작은 변형 없음). 128k max output.
- 프로모션 가격 $2/$10 per MTok (~2026-08-31), 이후 $3/$15.
- **새 tokenizer가 같은 텍스트에 약 +30% 토큰 생산** (확인 필요 — 원문 미확인). 토큰 예산·컨텍스트 계산 재조정 필요.

## 하네스 결정에의 함의

1. **context reset/compaction 계산식 변화** *(2026-12-27 정정: auto-compact 기본 약 400K, 현행 판단은 [[context-reset-vs-compaction]])*: 1M 기본 컨텍스트에서는 "context anxiety 대응 reset" 필요성이 더 줄어듦 — [[../03-patterns/context-reset-vs-compaction]]의 Sonnet 4.5 전제는 구세대 이야기로 읽을 것. 단 1M을 채우면 context rot([[../07-llm-theory/context-rot-length-vs-performance]])은 여전히 유효 — "들어간다 ≠ 잘 쓴다".
2. **subagent 위임 트리 설계 가능**: 중첩(당시 기록 5단계, 현행 기본 3층)으로 orchestrator-of-orchestrators 패턴이 공식 지원. 단 깊이만큼 비용·추적성 문제 — 필요 최소 깊이로. *(⚠️ 2026-08-26 — 현행 기본 깊이는 **3**. 위 경고 참조)*
3. **hook → permission rule 다운시프트 후보**: `Tool(param:value)` 매칭으로, "특정 파라미터 조합 차단" 목적의 PreToolUse hook은 permission rule로 대체 검토 (hook-noise 감소).
4. **`--safe-mode`를 진단 절차에 편입**: 하네스 오동작 의심 시 1차 분리 실험 도구.

## 공식 블로그 6월 신규 글 (2026-07-07 lite-research로 목록 검증 — claude.com/blog-category/claude-code 직접 fetch)

| 날짜 | 글 | 라이브러리 반영 |
|------|----|----|
| 06-02 | A harness for every task: dynamic workflows in Claude Code | 제목·날짜만 확인, 본문 미독 |
| 06-03 | Lessons from building Claude Code: How we use skills | [[../03-patterns/skills-in-practice-anthropic]] ✅ |
| 06-03 | Running an AI-native engineering org | 미독 |
| 06-18 | Steering Claude Code: CLAUDE.md files, skills, hooks, rules, subagents and more | [[../05-decision-trees/steering-mechanisms-official]] ✅ |
| 06-24 | Agent identity in Claude Tag | 미독 |
| 06-30 | Getting started with loops | [[../03-patterns/loop-engineering]] ✅ |
| 07-03(추정, 목록상 07-06) | A Field Guide to Fable: Finding Your Unknowns | [[fable-5-harness-implications]] ✅ |

## 관련 자료
- 원문 발췌 백업: [[../99-sources/claude-code-whats-new-w23-w26-2026-07-07]]
- [[../02-components/subagents]] · [[../03-patterns/context-reset-vs-compaction]] · [[../02-components/hooks]]
