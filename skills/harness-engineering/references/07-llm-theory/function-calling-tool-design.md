---
name: function-calling-tool-design
topic: FC/툴 설계 원칙 — 공식 "Writing effective tools for agents" + 툴 개수 성능 감쇠 학술 근거
category: 07-llm-theory
added: 2026-07-07
source: https://www.anthropic.com/engineering/writing-tools-for-agents (WebFetch 직접 확인 2026-07-07) · arXiv:2411.15399 (초록 직접) · arXiv:2410.14594 (제목만 — 확인 필요)
tags: [function-calling, tools, namespacing, token-efficiency, tool-count, mcp]
status: partial
verification_note: 공식 글·arXiv 2411.15399 초록은 직접 확인. Toolshed(2410.14594)는 제목·ID만 검증, "툴 카탈로그 증가 시 선택 정확도 7~85% 손실" 수치는 검색 합성 경유 — 원문 미확인, 인용 금지.
---

# FC/툴 프롬프트 설계 원칙

## 핵심 한 줄
공식 원칙은 "신입 팀원에게 설명하듯" 툴을 기술하고 **적을수록 낫다**는 것 — 학술 측정으로 "selectively reducing the number of tools available to LLMs significantly improves their function-calling performance"(arXiv:2411.15399). MCP 서버 도입 결정([[../05-decision-trees/mcp-vs-skill]])의 이론 바닥.

## Anthropic 공식 원칙 (verbatim)

1. **Description = 신입 온보딩 문서**: "When writing tool descriptions and specs, think of how you would describe your tool to a new hire on your team." 파라미터는 무모호하게 — "instead of a parameter named `user`, try a parameter named `user_id`."
2. **Namespacing**: "Namespacing (grouping related tools under common prefixes) can help delineate boundaries between lots of tools." — 서비스별(`asana_search`/`jira_search`)·리소스별(`asana_projects_search`).
3. **토큰 효율**: "implementing some combination of pagination, range selection, filtering, and/or truncation with sensible default parameter values." + `response_format` enum("concise"/"detailed").
4. **통합 > 다수의 원자 툴**: "Instead of implementing a `list_users`, `list_events`, and `create_event` tools, consider implementing a `schedule_event` tool which finds availability and schedules an event." — 여러 API 호출을 한 툴 밑으로.
5. **툴도 eval 대상**: "Building an evaluation allows you to systematically measure the performance of your tools." 에이전트 transcript를 Claude Code에 넣어 툴 개선 제안까지 — "You can even let agents analyze your results and improve your tools for you."

## 학술 근거 — 툴 개수 감쇠

- **arXiv:2411.15399 "Less is More: Optimizing Function Calling for LLM Execution on Edge Devices"** (초록 직접): "selectively reducing the number of tools available to LLMs significantly improves their function-calling performance, execution time, and power efficiency" — 실행 시간 최대 70%↓·전력 40%↓ + agentic success rate 향상.
- arXiv:2410.14594 "Toolshed" — 대형 툴 카탈로그를 RAG 검색으로 스케일하는 접근 (제목만 확인. 수치 인용 금지).

## 하네스 결정에의 매핑

1. **MCP 서버 하나 = 툴 여러 개 상시 점유**: "쓸지도 모르니 연결"은 4번(통합)과 학술 근거 둘 다에 역행 → [[../05-decision-trees/mcp-vs-skill]]의 "연결 최소화" 논거 보강. Claude Code의 ToolSearch 지연 로드(deferred tools)는 Toolshed류 RAG-tool retrieval의 제품화로 읽힘 (추론).
2. **툴 description도 distractor**: 안 쓰는 툴의 장황한 설명이 attention budget을 소모 — [[context-rot-length-vs-performance]]·[[context-engineering-principles]] 연결.
3. **툴 반환값 크기**가 컨텍스트 오염 주범일 때: 공식 처방은 툴 쪽 truncation/pagination — 하네스 쪽 후처리보다 상류에서.

## 관련 자료
- [[../05-decision-trees/mcp-vs-skill]] · [[../02-components/mcp]] · [[context-engineering-principles]]
