# 03-patterns — 패턴·방법론

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [context-budget-live-vs-audit](context-budget-live-vs-audit.md) — 잔량은 네이티브 미터로, 감사는 명시 요청 때만 키워드: 컨텍스트 얼마 남았어, 컨텍스트 무거워, 설치 감사
- [context-compaction-implementations](context-compaction-implementations.md) — 압축은 "요약할까 말까"의 문제가 아니라 **①손실을 어디에 둘 것인가 ②되감을 수 있게 만들 것인가 ③프롬프트 캐시를 깨뜨릴 것인가** 세 축의 설계 문제이고, 오픈소스 하네스 둘이 **정반대 답**을 내놨다. 키워드: compaction 어떻게 구현해, condenser, 요약 말고 다른 방법, 컨텍스트 줄이면 캐시는?
- [context-preselection-repomap](context-preselection-repomap.md) — 코퍼스의 컨텍스트 관리 축은 지금까지 전부 **사후 압축**(compaction·condenser·요약)이었다. **애초에 무엇을 넣을지 고르는 축**이 비어 있었고, 그 대표 구현이 Aider의 repo-map이다. 키워드: 뭘 컨텍스트에 넣을지 어떻게 골라, repo map, aider, 코드베이스 인덱싱, 임베딩 검색 써야 하나, 파일 읽기가 토큰을 다 먹어
- [context-reset-vs-compaction](context-reset-vs-compaction.md) — 무엇을 어디서 잃어도 되는가로 고른다. 불변 조건은 compaction 밖(파일·hook)에 둔다 키워드: 컨텍스트 꽉 참, compact 할까, 새 세션, 장기 작업, 규칙을 까먹어; context reset vs compaction, context anxiety
- [generator-evaluator-separation](generator-evaluator-separation.md) — 위험·복잡도·검증 가능성으로 평가 방식을 고른다. 독립성의 실질은 컨텍스트 비공유 키워드: 리뷰어 에이전트, self-review 충분?, 평가자 붙일까, LLM judge, 교차 검증; Generator/Evaluator 분리해야 하나
- [harness-cost-measurement](harness-cost-measurement.md) — 하네스는 정확도보다 비용·실패모드를 움직인다. 해결 태스크당 토큰으로 잰다 키워드: 토큰 비용, 서브에이전트 비용, 하네스 비용 비교, 40배
- [iron-laws-pattern](iron-laws-pattern.md) — 절대 문구는 과적용과 불확실한 강제력을 낳는다. 깨지면 안 되는 건 hook·deny rule로 키워드: NEVER 규칙, 대문자 강조, 절대 규칙, 규칙이 안 지켜져; iron law 적용해야 하나
- [living-docs-governance](living-docs-governance.md) — 문서를 4역할로 나누고 사실당 소유 문서 하나, 진입 파일은 짧게 키워드: 문서가 썩어, AGENTS.md 구조, README 낡음, delete-zone
- [loop-engineering](loop-engineering.md) — **"에이전트를 프롬프트하는 사람인 자신을 대체하고, 그것을 하는 시스템을 설계한다"**(Osmani) — 2026-06에 유행한 프레임. 구조적으로는 내부 agent loop(모델의 tool call 반복) 밖에 **외부 harness loop**(작업 큐잉→실행→완료 평가→계속/재지시)를 한 겹 더 얹는 것(Ronacher). 옹호·비판 모두 1차 출처가 확보됨 — 아래 양쪽 병기. 키워드: 루프 엔지니어링이 뭐야, loop engineering, 루프 돌리는 게 유행이라던데, /goal /loop 언제 써, 자율 루프 괜찮나; 그냥 while 루프 돌리면 안 돼
- [multi-agent-what-works](multi-agent-what-works.md) — **"쓰기(write)는 단일 스레드로 두고, 추가 에이전트는 행동이 아니라 지능만 기여한다."** 이 조건을 지키면 멀티에이전트가 프로덕션에서 동작하고, 어기면 병렬 작성자 충돌로 무너진다. 키워드: 서브에이전트 써도 돼?, 멀티에이전트 되는 조건, 리뷰 에이전트, 리뷰어한테 컨텍스트 줘야 하나
- [orchestrator-worker-effort-scaling](orchestrator-worker-effort-scaling.md) — 멀티 에이전트가 이기는 이유는 **더 많은 토큰을 쓸 수 있게 해서**다. 그래서 이득은 가치 높은 폭넓은 작업에서만 비용을 상쇄하고, 나머지는 **작업 크기에 맞춘 노력 규칙·작은 eval·상태 보존**이 성패를 가른다. 키워드: 멀티에이전트로 갈까, 서브에이전트 몇 개, 노력 규모 규칙, 리드·워커 토큰 비용, rainbow deployment, end-state 평가
- [pretooluse-fact-forcing-gate](pretooluse-fact-forcing-gate.md) — 자기평가 질문 대신 검색으로만 답할 수 있는 사실을 요구한다(근거 일부 미발견) 키워드: 편집 전 게이트, PreToolUse, 자기평가 안 믿어, 사실 강제
- [progressive-disclosure](progressive-disclosure.md) — 색인은 상시, 본문은 필요할 때. 색인 예산과 compaction 재첨부 한도까지가 설계 키워드: 스킬 구조, references 나누기, 컨텍스트 아끼기, SKILL.md 길이; progressive disclosure가 뭐
- [research-methodology](research-methodology.md) — claim마다 근거 유형·확인 범위·적용 조건을 붙이고, 막히면 대체 사실을 밝힌다 키워드: 출처 확인, 근거 수준, 논문 믿어도 돼, 상충 결과, 최신인지; 최신 정보 확인해줘, Anthropic 업데이트 반영
- [skill-description-tuning](skill-description-tuning.md) — description 강도는 원칙이 아니라 측정 변수. should/should-not 세트로 precision·recall을 재고 실패 쪽만 고친다 키워드: 스킬이 안 걸려, 스킬이 자꾸 발동, description 어떻게, 트리거율 측정, pushy; description 길이 괜찮나, description 트리거 잘 안 됨
- [skills-in-practice-anthropic](skills-in-practice-anthropic.md) — Anthropic이 수백 개 내부 스킬 운영 경험을 공개(2026-06-03). 요지 3개: **스킬은 폴더다**(단일 md 아님) · **description은 요약이 아니라 트리거 로직** · **과잉 지시(railroading)가 안티패턴** — 셋 다 본 라이브러리 기존 자료의 공식 확증 + gotchas 운영법이 신규. 키워드: Anthropic은 스킬 어떻게 써, gotchas 절, railroading, 스킬 카테고리
- [tool-definition-cost-and-on-demand-loading](tool-definition-cost-and-on-demand-loading.md) — 연결한 MCP 서버가 늘수록 **요청을 읽기도 전에** 도구 정의만으로 컨텍스트가 수만 토큰 찬다. 처방은 "다 올려두고 모델이 알아서 고르게" 가 아니라 **정의를 필요할 때만 불러오는 것**이다. 스킬의 progressive disclosure 와 같은 원리를 도구에 적용한 것이다. 키워드: MCP 서버 많아서 컨텍스트 터져, Tool Search, defer_loading, 도구 정의 토큰, 코드 실행형 MCP, Code Mode, 도구 오선택
- [two-instance-skill-authoring](two-instance-skill-authoring.md) — 스킬을 만든 인스턴스(A)는 자기 의도를 알아 트리거·해석에 편향된다. **fresh 인스턴스(B)가 description·본문만으로 실제 태스크에서 써보게 하고, 거기서 드러난 gap을 A에 되먹여야** "가정이 아니라 관찰된 행동"에 근거해 스킬이 개선된다. 키워드: 스킬 잘 만들었는지 검증, fresh 세션으로 스킬 테스트, 이중 인스턴스, Claude A/B

## 역사 자료·대체됨

현재 판단에는 위 활성 문서를 쓴다. 아래는 시점 기록이나 대체된 문서다.

- [strategic-compaction-phase-boundaries](strategic-compaction-phase-boundaries.md) `[superseded → context-reset-vs-compaction]` — Phase 경계에서 수동으로 정리하고 정리 전에 계획을 파일로 쓴다. 이 내용은 [[context-reset-vs-compaction]] §5 "단계 전환"으로 옮겨졌다.
