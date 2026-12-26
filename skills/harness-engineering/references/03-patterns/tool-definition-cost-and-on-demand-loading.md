---
name: tool-definition-cost-and-on-demand-loading
topic: 도구 정의가 컨텍스트를 먹는 비용과 대응 — Tool Search(defer_loading)·코드 실행형 MCP·점진 공개
category: 03-patterns
added: 2026-11-18
source: https://www.anthropic.com/research/code-execution-with-mcp · https://www.anthropic.com/research/advanced-tool-use (따까리 지식도서관 2026-11-10 수집본 발췌 확인)
tags: [mcp, tool-search, defer_loading, code-execution, progressive-disclosure, token-cost, tool-selection]
status: partial
verification_note: 두 글 모두 벤더 자사 측정이다(독립 재현 아님). 수치는 원문 인용이고 모델·구성이 바뀌면 달라진다. Programmatic Tool Calling·Tool Use Examples 의 세부 수치는 읽지 않아 적지 않았다(확인 필요).
---

# 도구 정의 비용과 온디맨드 로딩

## 핵심 한 줄
연결한 MCP 서버가 늘수록 **요청을 읽기도 전에** 도구 정의만으로 컨텍스트가 수만 토큰 찬다. 처방은 "다 올려두고 모델이 알아서 고르게" 가 아니라 **정의를 필요할 때만 불러오는 것**이다. 스킬의 progressive disclosure 와 같은 원리를 도구에 적용한 것이다.

## 본문

### 1. 비용이 실제로 얼마인가 (원문 수치)
- 5개 서버 구성: GitHub 35개 도구 약 26K, Slack 11개 약 21K, Sentry 5개 약 3K, Grafana 5개 약 3K, Splunk 2개 약 2K 토큰. **58개 도구에 약 55K 토큰**. Jira 하나만 약 17K. Anthropic 내부에서는 최적화 전 **134K 토큰**까지 봤다.
- 토큰 외에 **오선택**이 흔한 실패다. 이름이 비슷한 도구(`notification-send-user` vs `notification-send-channel`)와 잘못된 인자.
- 중간 결과도 비용이다. 모델을 거쳐 도구 A 결과를 도구 B 에 넘기면 그 내용이 두 번 컨텍스트를 지난다(원문 예: 2시간 회의록이면 약 50K 토큰 추가).

### 2. 처방 A — Tool Search (API 기능)
- 도구 정의는 전부 API 에 주되 `defer_loading: true` 로 표시하면 **초기 컨텍스트에서 빠지고**, 검색 도구가 필요한 3~5개만 펼친다. 자주 쓰는 핵심 도구는 `defer_loading: false` 로 둔다. MCP 는 서버 단위로 미루면서 특정 도구만 로드 상태로 둘 수 있다.
- 원문 수치: 50개 이상 MCP 도구 기준 **약 77K → 약 8.7K 토큰(85% 감소)**. MCP 평가 정확도 Opus 4 **49% → 74%**, Opus 4.5 **79.5% → 88.1%**.
- **프롬프트 캐시를 깨지 않는다.** 미룬 도구는 초기 프롬프트에 없고 검색 뒤에만 들어오므로 시스템 프롬프트·핵심 도구 정의의 캐시가 유지된다([[../07-llm-theory/context-engineering-principles]] 의 just-in-time).
- 검색은 regex·BM25 기본 제공, 임베딩 등 커스텀 구현도 가능.
- **언제 쓰나(원문 기준)**: 도구 정의가 10K 토큰 초과, 선택 정확도 문제, 여러 MCP 서버, 도구 10개 이상. **덜 유익한 경우**: 도구 10개 미만, 모든 도구를 매 세션 쓴다, 정의가 짧다. 검색 단계가 지연을 더하므로 절감이 그보다 커야 이득이다.

### 3. 처방 B — 코드 실행형 MCP
- MCP 서버를 호출 문법이 아니라 **코드 API(파일 트리)** 로 제시한다. 에이전트는 디렉터리를 훑어 필요한 도구 파일만 읽고, 코드로 호출한다. 원문 예시는 **150,000 → 2,000 토큰(98.7% 절감)**. Cloudflare 가 같은 발견을 "Code Mode" 로 발표했다고 원문이 인용한다.
- 이점 다섯: 필요한 도구만 로드 / 큰 결과를 코드에서 필터해 모델에는 요약만(10,000행 시트를 5행으로) / 루프·조건·오류 처리를 코드로 / 중간 결과가 기본적으로 실행 환경에 머물러 **개인정보를 모델 컨텍스트 밖에 둘 수 있음**(필요하면 하네스가 토큰화) / 작업 상태를 파일로 보존하고 잘 만든 코드를 재사용 함수·스킬(SKILL.md)로 승격.
- **비용도 원문이 명시**: 에이전트가 쓴 코드를 돌릴 **샌드박스·자원 한도·모니터링**이 필요하다. 이득과 운영 복잡도를 저울질하라는 것이 결론이다.
- 도구 검색을 서버에 넣는 변형도 있다: `search_tools` 에 세부 수준(이름만 / 이름+설명 / 전체 스키마) 매개변수를 두어 컨텍스트를 아낀다.

### 4. 이 사용자 하네스에서 읽는 법
- Claude Code 자체가 이미 이 방향이다. 이 세션도 지연 로드 도구를 이름만 노출하고 `ToolSearch` 로 스키마를 불러온다. **사용자가 직접 정할 자리**는 (a) 자기 MCP 서버를 몇 개 상시 연결할지, (b) 따까리처럼 자체 에이전트 런타임을 만들 때 도구 정의를 어떻게 올릴지다.
- 판단 순서: 정의 합계가 10K 토큰을 넘나? → 안 넘으면 그대로 둔다. 넘으면 ①안 쓰는 서버를 끈다 ②서버 단위로 지연 로드 ③그래도 중간 결과가 문제면 코드 실행형을 검토(샌드박스 비용 감수).
- 스킬과의 경계: 절차·지식은 스킬, 외부 시스템 접근은 MCP 라는 구분은 [[../05-decision-trees/mcp-vs-skill]] 가 맡는다. 이 문서는 **MCP 를 쓰기로 한 뒤** 비용을 줄이는 쪽이다.
- 측정 없이 줄이지 말 것. `/context` 로 도구 정의 몫을 먼저 본다([[../04-anti-patterns/description-bloat]] 와 같은 원칙).

## 관련 자료
- [[../07-llm-theory/context-engineering-principles]] — attention budget, just-in-time retrieval
- [[../07-llm-theory/context-rot-length-vs-performance]] — 길이가 늘수록 성능이 떨어지는 근거
- [[../07-llm-theory/function-calling-tool-design]] — 도구 설계 쪽 원칙
- [[../02-components/mcp]] — MCP 컴포넌트 개요
- [[../01-fundamentals/mcp-spec-2026-07-28]] — 2026-07-28 사양

## 출처
- https://www.anthropic.com/research/advanced-tool-use ("Introducing advanced tool use on the Claude Developer Platform") — 지식도서관 수집 2026-11-10, 확인 2026-11-18
- https://www.anthropic.com/research/code-execution-with-mcp ("Code execution with MCP: Building more efficient agents") — 동일
