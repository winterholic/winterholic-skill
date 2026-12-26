---
name: vendor-narrative-provenance
topic: 벤더 서사와 출처 세탁 — "하네스를 걷어내라"는 권고를 어떻게 읽어야 하는가
category: 04-anti-patterns
added: 2026-08-25
source: claude.com/blog 2026-07-24 · anthropic.com/engineering 2026-03-24 · Boris Cherny YC 인터뷰 2026-07-28 + 현장 추적
tags: [vendor-bias, provenance, scaffolding, marketing, 2026-08]
status: active   # 1차 인용 verbatim 확인 완료. '따랐더니 나빴다'의 반증만 미확보
---

# 벤더 서사와 출처 세탁 (vendor narrative provenance)

## 핵심 한 줄
벤더가 "하네스를 걷어내라"고 말한 문장은 **실재한다.** 그러나 같은 벤더가 같은 분기에 **채널마다 조건절 유무가 다른 메시지**를 냈으므로, 한 문장만 떼어 읽으면 반드시 오독한다.

> **근저 학술 물리**: [[benchmark-score-credulity]] — 저쪽이 벤더의 *숫자*를 다루고 이 문서는 벤더의 *문장*을 다룬다.

---

## 1. 실제로 존재하는 문장들 (1차 확인)

### (a) claude.com/blog, 2026-07-24 — Thariq Shihipar (MTS)
"The new rules of context engineering for Claude 5 generation models"

> **"We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations."**

권고 6가지: ① 경직된 규칙 대신 Claude의 판단에 맡겨라 ② 사용 예시를 주지 말고 **툴 인터페이스를 잘 설계**하라 ③ progressive disclosure — 미리 넣지 말고 필요할 때 로드하라 ④ 툴 설명을 단순화하고 **여러 곳에 같은 지시를 반복하지 마라** ⑤ 수동 CLAUDE.md 대신 **자동 메모리에 의존**하라 ⑥ 단순 명세보다 **코드·HTML 아티팩트·테스트 스위트 같은 풍부한 형식**을 참조하라.
`claude doctor` 명령으로 사용자 스킬·CLAUDE.md 축소를 자동화까지 한다.

### (b) Boris Cherny (Claude Code 창시자), YC 인터뷰 2026-07-28
> **"every 6 months, delete your claude.md file, delete your skills, and delete your hooks. Then see what the model does."**

단, 보안·컴플라이언스·파괴적 명령 차단·워크플로 강제는 삭제 대상에서 **제외**한다는 단서가 붙는다.

### (c) anthropic.com/engineering, 2026-03-24 — Prithvi Rajasekaran
"Harness design for long-running application development"

같은 벤더가 **반대 방향**도 말한다:
> *"I started by removing the sprint construct entirely… Given the improvements in Opus 4.6, there was good reason to believe that the model could natively handle the job without this sort of decomposition."*
> *"**I kept both the planner and evaluator**, as each continued to add obvious value. Without the planner, the generator under-scoped."*
> *"For the parts of the build that were still at the edge of the generator's capabilities, the evaluator continued to give real lift."*

---

## 2. 정본 판정 기준 — 벤더 자신이 준 한 문장

> **"Every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing."**
> — anthropic.com/engineering/harness-design-long-running-apps, 2026-03-24

**이것이 "떼라 vs 두라"의 정답이다.** 질문은 "하네스가 필요한가"가 아니라 **"이 부품이 방어하던 가정이 아직 참인가"** 다.
- 제거가 옳은 조건 — 모델 세대가 올라가 그 부품이 방어하던 실패모드가 사라졌고, 부품 비용이 남은 lift보다 클 때
- 유지가 옳은 조건 — 생성기가 아직 **능력 경계에 있는 구간**

---

## 3. 채널별 조건절 차이 (이 문서의 핵심 발견)

| 채널 | 날짜 | 조건절 |
|---|---|---|
| anthropic.com/engineering (harness-design) | 2026-03-24 | **있음** — planner/evaluator는 유지하라고 명시 |
| claude.com/blog (context engineering) | 2026-07-24 | **없음** — 예외 조건 없이 축소 권고 |
| YC 인터뷰 (Cherny) | 2026-07-28 | **있음** — 보안·컴플라이언스·파괴적 명령은 예외 |

세 채널은 서로 모순은 아니지만, **조건절이 붙은 채널과 안 붙은 채널이 갈린다는 사실 자체**가 오독의 원인이다. 인용할 때는 반드시 셋을 묶어라.

**시점 충돌 주의** — 2025-09-29 "Effective context engineering"의 *right altitude / Goldilocks zone*(적게가 아니라 **적정**)과 2026-07-24의 축소 권고는 사실 충돌이 아니라 **시점·모델 세대 충돌**이다. **2025년 문장을 현재 공식 입장으로 인용하지 말 것.**

---

## 4. 정직한 미확보 (이 문서가 하지 않는 주장)

**"하네스를 걷어냈더니 결과가 나빴다"의 1차 증거는 확보하지 못했다.** 이 스킬의 2026-08-25 조사(7런·21 에이전트)에서 명시적으로 찾았으나 못 찾았다. **증거 부재이지 부재의 증거가 아니다.**

근거로 쓰일 뻔한 것과 왜 못 쓰는지:
- **4/23 포스트모템** — 여기서 회귀를 부른 것은 **하네스를 뗀 것이 아니라 하네스를 잘못 건드린 것**(reasoning-effort 기본값 하향·캐싱 버그·verbosity 제한)이다. 방향이 다르다. → [[product-layer-silent-regression]]
- 그 3% 저하도 **원문이 "테스트에서 측정됐다"고 명시**한다. *"eval이 못 잡았다"* 형태로 인용하면 **사실과 어긋난다.**

**7/24 블로그를 "하네스를 걷어내라"로 요약하는 것도 부정확하다.** 같은 글이 progressive disclosure를 강하게 쓰라 하고, verification skill을 만들어 CLAUDE.md에서 참조하라 하고, 시스템 프롬프트에 대해 *"this is where you should spend a lot of time"* 이라고 말한다. 실제 권고는 **과잉 *제약*(over-constraint) 제거**이지 **컴포넌트 제거**가 아니다 — *"Avoid making them overconstrained, **except in highly important areas**"*.
⇒ 그런 의미에서 이 글은 [[../01-fundamentals/fable-5-harness-implications]]·[[rule-over-enforcement]]와 **같은 편**이고, [[../03-patterns/iron-laws-pattern]]과는 긴장 관계다.

### 마케팅성 판정의 근거 (분리해서 기록)
7/24 글이 마케팅성 성격을 띤다고 볼 근거: (a) eval 이름·태스크·샘플 수·신뢰구간이 전무하고 **80%라는 숫자 하나뿐**, 재현 경로 없음 (b) 게재 위치가 포스트모템·evals가 실리는 `anthropic.com/engineering`이 아니라 **제품 도메인 `claude.com/blog`** (c) Opus 5 / Fable 5 출시 시점에 맞춰 게재.
**단 (a)~(c)는 성격 판정이지 내용 반박이 아니다.** 위에서 본 대로 내용 자체는 컴포넌트 제거를 권하지 않는다.

### 기각된 프레임 — "말로는 제약을 지워라, 코드로는 제약을 추가한다"
조사 중 이 대비가 "가장 값어치 높은 발견"으로 보고됐으나 **검증에서 기각됐다.** 근거로 든 "세션당 200 서브에이전트 캡"은 같은 창(v2.1.224)에 **철회**됐고, 같은 기간 중첩 depth는 1→3으로 **완화**, subagent forking은 기본 **활성화**됐다.
⇒ 실제로는 **안전·자원 가드레일은 강화 / 위임 제약은 완화**로 갈렸다. 단일 방향이 아니다. → [[../01-fundamentals/2026-07-08-claude-code-updates]]
**교훈: doctrine에 잘 맞아떨어지는 서사일수록 확증편향 위험이 크다.**

---

## 5. 출처 세탁 패턴 (수치가 원문에 없는 경우)

**사례 1 — "툴 80% 삭제 → 성공률 80%→100%, 274초→77초, 토큰 37% 감소"**
커뮤니티에 널리 도는 이 수치를 추적한 결과, **검색엔진이 출처로 지목한 MindStudio "Subtraction Principle" 글(2026-05-06) 본문에 그 수치가 존재하지 않았다.** 그 글 자체가 방법론·태스크 수·평가 하네스 설명이 전무한 벤더 마케팅 포스트이며 primary source 링크도 없다.
> 결론의 범위에 주의: 이것은 *"수치가 틀렸다"* 가 아니라 **"이 URL은 그 수치의 출처가 아니다"** 까지다. 표본 1건으로 서사 전반을 일반화하지 말 것.

**사례 2 — 2차 블로그가 서로 다른 두 연구를 뒤섞는다**
"직접 121,000 토큰 → 서브에이전트 2개 513,000(4.2배)"라는 수치가 유통되나, **1차 출처 어디에도 없다.** 실제 Systima *The Subagent Tax* 수치는 전혀 다르고(→ [[../03-patterns/harness-cost-measurement]]), 121k는 별개 연구(하네스 오버헤드 비교)의 다단계 누적치다. 집계 블로그가 두 연구를 합성했다.

**사례 3 — 벤더가 만든 벤치마크로 벤더 제품이 1위**
"recall 벤치 1위 시스템이 적대적 삭제에서 4.4~7.0%로 붕괴"(ForgetEval / ForgetEval-Adv, 2026-06)라는 관측이 **벤더 발표를 뒤집는 독립 검증**처럼 유통된다. 실제로는 **그 벤치를 저작·배포한 DeepLethe가 같은 벤치에서 약 93%로 1위를 받은 Lethe의 제작사**다(`github.com/deeplethe/lethe`, 스스로 *"the best-benchmarked open-source AI memory system"* 표방).
게다가 Graphiti의 낮은 점수는 성능 붕괴가 아니라 **채점 방식 불일치**의 산물이다 — deterministic substring 채점인데 Graphiti는 엣지를 합성 저장해 표면형을 버리며, **385케이스 중 143건이 N/A** 처리된다.
⇒ 이 사례는 반증 근거가 아니라 **「벤더 자체 벤치 + 채점 편향」 안티패턴 예시**로만 쓸 것.

---

## 판별 절차 (실사용 산출물)

1. **문장을 찾았으면 채널과 날짜를 먼저 적는다.** 같은 벤더의 다른 채널에 조건절이 붙은 판본이 있는지 확인한다.
2. **수치를 봤으면 원문에서 그 수치를 직접 찾는다.** 검색엔진이 지목한 URL ≠ 출처다.
3. **벤치마크를 봤으면 저작자와 1위 제품의 소유 관계를 확인한다.**
4. **내 문제의식에 잘 맞아떨어지는 발견일수록 한 번 더 반박을 시도한다.** (이 문서의 §4 기각 사례가 그 증거다.)
5. **"증거를 못 찾음"과 "없다는 증거"를 구분해 적는다.**

## 관련 자료
- [[benchmark-score-credulity]] — 벤더 *숫자* 쪽
- [[product-layer-silent-regression]] — "셋업 안 바꿨는데 나빠졌다"의 선례
- [[../01-fundamentals/fable-5-harness-implications]] — 과잉 명세 위험(같은 편 문서)
- [[../05-decision-trees/harness-component-stress-test]] — 정본 판정 기준의 결정 트리판
- [[rule-over-enforcement]] · [[../03-patterns/iron-laws-pattern]] — 긴장 관계

## 출처
- https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (2026-07-24, **본문 WebFetch 직접**, verbatim 확인)
- https://www.anthropic.com/engineering/harness-design-long-running-apps (2026-03-24, 수집 에이전트 본문 fetch)
- Boris Cherny, Y Combinator 인터뷰 2026-07-28 (검증 에이전트 확인, 영상 원문 미시청)
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (2025-09-29)
- https://www.anthropic.com/engineering/april-23-postmortem
- https://www.mindstudio.ai/blog/subtraction-principle-removing-agent-tools-improves-performance (수치 부재 확인)
- work-history 2026-08-25.md
