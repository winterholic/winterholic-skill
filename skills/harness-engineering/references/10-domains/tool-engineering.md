---
name: tool-engineering
topic: 도구 수·설명·노출 방식, CLI·MCP·API 선택, 구조화 출력, 권한 경계를 다루는 도구 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: R2:D18·D19·D20·E5, R3:D4·C11·X4, R4:C-04·C-08·C-15·C-30, R5-03·R5-04·R5-05·R5-06·R5-13, R6-33, tool-definition-cost-and-on-demand-loading
tags: [tool-design, tool-search, mcp, cli, code-mode, permissions, structured-output]
status: active
verification_note: 사실은 R2·R3·R4·R5·R6 연구 파일과 V-R2·V-R4·V-R5 검증(2026-12-27)에서 가져왔다. R5-06 은 V-R5 의 partially 판정에 따라 그림 수치와 본문 서술이 다르다는 점을 함께 적었다. 구조화 출력 원칙은 내부 원칙이며 정량 근거는 없다.
revision_note: 2026-12-27 감사 반영: 결정 규칙에 '로컬 스킬이냐 호스팅 스킬이냐' 분기를 추가하고 [[skills-api-hosted]]를 관련 자료에 연결했다.
---

# 도구 엔지니어링

## 핵심 한 줄
도구는 많을수록 좋지 않지만 적을수록 좋은 것도 아니다. 줄이는 이득은 모델에 따라 다르므로 정확도만이 아니라 비용과 회귀로 판단하고, 권한 경계는 도구 설명이 아니라 구조로 둔다.

## 언제 이 hub 를 여나
- "MCP 서버를 열 개 붙였더니 느려졌어. 줄여야 해?"
- "이 기능을 MCP 로 만들까, CLI 로 둘까, 그냥 API 를 부를까?"
- "에이전트가 엉뚱한 도구를 고르거나 같은 오류를 반복해."
- "도구를 Bash 하나로 줄이면 더 좋아진다던데 우리도 해볼까?"
- "위험한 도구 호출을 어디서 막아야 해?"

## 핵심 원칙
1. **도구 수와 성능의 관계는 단조롭지 않다.** 도구 풀을 넓히자 통과율은 올랐지만 비용이 크게 늘고 이전에 풀던 과업을 잃었다(BWT 음수) [R4:C-15, preprint]. 반대로 Anthropic Tool Search 자료는 도구 정의를 미뤄 로드하자 정확도가 올랐다고 보고한다([[tool-definition-cost-and-on-demand-loading]]). 측정 조건이 다르므로 "도구를 줄이면 정확도가 오른다"를 일반 법칙으로 쓰지 않는다. 판단 기준은 비용과 회귀다.
2. **많은 도구는 미뤄서 노출한다.** Anthropic API 는 `defer_loading`과 tool search 도구를, Claude Code 는 `ToolSearch`를 둔다 [R2:D19]. OpenAI 도 `tool_search`와 `defer_loading`을 제공한다 [R3:D4]. 두 벤더가 같은 방식으로 수렴했다.
3. **설명보다 실패 시 반환 메시지가 더 큰 지렛대일 수 있다.** 도구 설명과 구현을 함께 고친 trace 기반 최적화가 설명만 고친 경우보다 대부분 도메인에서 나았다. τ²-bench Telecom 에서 +7.25pp 로 유의했고 나머지 일부 도메인은 비유의였다 [R4:C-30, preprint]. 도구 설명은 위임 행동도 바꾼다. Fable 5.2 에서 도구 설명에 서브에이전트 비용을 길게 쓰자 서브에이전트 수가 약 절반이 됐다 [R2:E5, Anthropic 내부 테스트].
4. **도구 축소의 이득은 모델 의존이다.** 같은 Bash-only 조건에서 강한 모델은 호출 한 번에 명령을 여러 개 묶어 rename 과제 토큰이 65.3k→28.9k 로 줄었고, 약한 모델은 113.7k→112.7k 로 거의 그대로였다 [R5-03, 데모 수준·반복 없음]. 학술 연구도 typed tool 은 약한 모델에 도움이 되고 bash 를 잘 쓰는 모델에서는 bash-only 가 더 쌌다고 보고한다 [R4:C-08]. Claude Code 안의 Opus 5 에서는 file-edit 도구를 빼도 45과업 기준 1과업 이내 차이였다 [R4:C-04, 검출력 낮음].
5. **줄이는 축과 늘리는 축은 따로 판단한다.** Factory 는 처음 보내는 도구를 11개에서 2개로 줄여 도구 정의 토큰을 줄였지만 시스템 프롬프트는 늘렸다. 그림 기준 −46%와 +33%, 본문 서술 기준 −45%와 +31%다 [R5-06, V-R5 정정]. "전부 줄인다"는 사례가 아니다.
6. **셸로 표현 못 하는 능력은 도구로 남긴다.** 최소 하네스에도 이미지 보기는 별도 도구가 필요했고, 오래 걸리는 명령은 백그라운드 handle 과 디스크 로그로 처리했다 [R5-04]. Vercel d0 는 도구 17개를 bash 중심으로 줄였지만 잘 정돈된 semantic layer 를 전제로 했고, 그 전제가 없으면 "faster bad queries"가 나온다고 저자가 경고했다 [R5-13, n=5].
7. **기계가 읽는 출력은 스키마로 고정한다.** 하류 단계가 파싱하는 결과는 자유 산문보다 정해진 구조가 낫다. Antigravity Dynamic Workflows 는 각 에이전트가 JSON Schema 로 구조화된 결과를 돌려주게 한다 [R3:X4]. 이 원칙의 효과를 잰 정량 근거는 이번 조사에서 찾지 못했다(내부 원칙).
8. **권한 경계는 도구 바깥 구조에 둔다.** Claude Code 에서 deny rule 에 걸린 호출은 분류기가 보지도 않는다 [R2:D18]. Codex 는 샌드박스(무엇을 할 수 있나)와 승인 정책(언제 묻나)을 별개 축으로 두고, 자동 리뷰어가 틀릴 수 있으니 샌드박스를 유지하라고 쓴다 [R3:C11]. 한 세션에서 신뢰 불가 입력, 민감 데이터, 외부 상태 변경 중 최대 둘만 허용하라는 Rule of Two 도 같은 계열이다 [R6-33].

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 도구 정의가 턴 0 토큰의 큰 몫 | Tool Search·on-demand. 자주 쓰는 소수만 상시 노출 | [[tool-definition-cost-and-on-demand-loading]] |
| 외부 서비스 통합 방식 고민 | 인증·상태·여러 런타임 공유가 필요하면 MCP, 절차·지식이면 스킬 | [[mcp-vs-skill]], [[mcp]] |
| 스킬을 로컬 파일로 둘지 호스팅(Skills API)으로 올릴지 | 로컬 파일 시스템·git 조작이 본체거나 내부 규칙이 든 스킬은 로컬. API 로 팀·서비스에 배포하고 코드 실행 샌드박스에서 돌려도 되면 호스팅. 호스팅은 표준 frontmatter 필드만 받으므로 Claude Code 확장 필드를 쓴 스킬은 그대로 못 올린다 | [[skills-api-hosted]], [[trust-security]] |
| 모델이 셸을 잘 쓰고 대상이 CLI 로 충분 | CLI 를 Bash 로 호출. 표현 못 하는 능력만 도구로 | [[function-calling-tool-design]] |
| 직접 만든 하네스에서 여러 호출을 묶어야 함 | API 직접 호출이나 코드 실행형(Code Mode 류) 검토. Claude Code 의 Code Mode 는 experimental [R2:D20] | [[claude-code]] |
| 같은 오류를 반복하거나 엉뚱한 도구 선택 | 설명 문구보다 실패 메시지를 행동 가능한 지시로 고침 | [[environment-engineering]] |
| 도구 축소 실험을 하려 함 | 주력 모델에서 같은 과제로 before/after 를 재실행 포함 측정 | [[harness-evaluation]] |
| 위험한 도구 호출 차단 | deny rule·sandbox·hook. 설명 문구에 "절대 쓰지 마"를 적는 것으로 대신하지 않음 | [[trust-security]], [[enforcement-placement-and-promotion]] |
| 하류가 파싱하는 출력 | 스키마나 고정 형식 | [[agent-orchestration]] |

## 적용하지 말아야 할 조건
- 다른 모델의 도구 축소 사례를 측정 없이 따라 하지 않는다. 약한 모델에서는 이득이 없었다 [R5-03].
- 2차 글의 수치를 1차 출처 확인 없이 인용하지 않는다. Code Mode 글은 Factory 의 서로 다른 두 비교(하네스 간 +3.5pt, Script mode 대 직접 호출 −15%)를 한 문장으로 합쳤다 [R5-05, V-R5 확인]. [[vendor-narrative-provenance]] 참조.
- 환경(데이터·문서·테스트) 품질이 낮은데 도구부터 줄이지 않는다 [R5-13].
- 소수 trace 로 공유 도구를 고친 뒤 held-out 없이 반영하지 않는다. 저자도 과적합 위험을 명시했다 [R4:C-30].
- 자동 승인 리뷰어를 샌드박스 대신 쓰지 않는다 [R3:C11].

## 측정 지표
- 턴 0 의 도구 정의 토큰
- 과업당 도구 호출 수와 도구 오류율
- 잘못된 도구 선택 비율
- 도구 추가 후 이전 과업 회귀(BWT 관점)
- 해결 과업당 비용

## 관련 자료
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의 비용과 Tool Search 수치(정본)
- [[function-calling-tool-design]] — 공식 도구 설계 원칙과 도구 개수 감쇠 학술 근거
- [[mcp-vs-skill]] — MCP 와 스킬 선택 결정 트리
- [[skills-api-hosted]] — 로컬 스킬과 호스팅 스킬의 실행 모델·공개 범위 차이
- [[mcp]] — MCP 컴포넌트
- [[mcp-spec-2026-07-28]] — MCP 사양 개정
- [[orchestrator-worker-effort-scaling]] — 도구 설명 개선 실무 교훈
- [[trust-security]] — 권한·공급망·주입 방어 hub
- [[claude-code]], [[codex]] — Tool Search·권한·샌드박스 런타임 사실
- [[harness-bloat-family]] — 도구·지시 비대 안티패턴 계열

## 출처
- Claude Tool search tool, Claude Code CHANGELOG, Rethinking Claude Code best practices (R2:D18·D19·D20): https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool, https://claude.dev/blog/rethinking-claude-code-best-practices/
- Prompting Claude Fable 5.2 §Set expectations for subagents (R2:E5)
- OpenAI Tool search, Codex Sandbox (R3:D4·C11): https://developers.openai.com/api/docs/guides/tools-tool-search.md, https://learn.chatgpt.com/docs/sandboxing.md
- Antigravity Dynamic Workflows (R3:X4): https://antigravity.google/docs/dynamic-workflows/
- arXiv preprint 2609.20804, 2609.04280, 2610.34679, 2610.04433 (R4:C-04·C-08·C-15·C-30)
- Schmid 토크 https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got, Factory https://factory.com/news/frontier-harness, Vercel https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools (R5-03·R5-04·R5-05·R5-06·R5-13)
- Meta Agents Rule of Two https://ai.meta.com/blog/practical-ai-agent-security/ (R6-33)
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R4-academic.md, R5-industry.md, R6-eval-methods.md, V-R5.md
