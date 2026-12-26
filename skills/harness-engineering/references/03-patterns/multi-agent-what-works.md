---
name: multi-agent-what-works
topic: 멀티에이전트가 실제로 되는 조건 — 쓰기는 단일 스레드, 추가 에이전트는 지능만 기여
category: 03-patterns
added: 2026-08-25
source: https://cognition.com/blog/multi-agents-working (2026-04-22, 메인 직접 fetch로 독립 확인)
tags: [multi-agent, subagents, review-loop, generator-evaluator, 2026-04]
status: revised-2026-12-27
last_verified: 2026-12-27
volatility: experiment
revision_note: 2026-12 공식·학술 근거로 조건을 보강했다. 최신 모델의 과잉 위임 경향, 서브에이전트를 컨텍스트 단위로 나누라는 공식 권고, 단일 에이전트가 충분했던 preprint 결과를 추가했다. 멀티에이전트 결정 전체 지도는 10-domains/agent-orchestration hub로 넘긴다.
verification_note: 1차 본문 확인. 수치는 벤더 자기보고, 외부 검증 없음
---

# 멀티에이전트가 실제로 되는 조건

## 핵심 한 줄
**"쓰기(write)는 단일 스레드로 두고, 추가 에이전트는 행동이 아니라 지능만 기여한다."** 이 조건을 지키면 멀티에이전트가 프로덕션에서 동작하고, 어기면 병렬 작성자 충돌로 무너진다.

> 코퍼스의 [[harness-cost-measurement]]는 **서브에이전트 세금**(토큰 2.6~5.9배, 벽시계가 한 번도 안 빨랐음)을 보여준다. 이 문서는 **그럼에도 되는 조건**을 채운다. 둘은 반대가 아니라 짝이다.

## 출처의 성격 — 공개 자기수정
Cognition의 Walden Yan이 2025-06 자신의 글 *"Don't Build Multi-Agents"* 를 **2026-04-22에 공개적으로 수정**한 글이다. *"A lot has changed since then."* 다만 **병렬 작성자 충돌에 대한 원 관찰은 유효하다고 유지**한다.
> 자기 입장을 뒤집으면서 **무엇이 유효하고 무엇이 바뀌었는지 분리**한 형태라 [[../04-anti-patterns/vendor-narrative-provenance]] 기준으로도 신뢰도가 높은 축이다. 단 **수치는 자사 제품 자기보고**다.

## 되는 패턴 3종

### ① 코드리뷰 루프 — ★ 이 문서의 최고 밀도
전용 리뷰 에이전트가 **PR당 평균 2건의 버그**를 잡고, 그중 **약 58%가 severe**(로직 오류·누락된 엣지 케이스·보안 취약점).

> **★★ 반직관 조건**: 최상의 결과는 **리뷰어와 코더가 사전에 공유 컨텍스트가 없을 때**(*"no shared context beforehand"*) 나온다. **짧은 컨텍스트 윈도가 오히려 탐지율을 높인다.**

이것이 코퍼스의 세 갈래와 정확히 맞물린다:
- [[generator-evaluator-separation]] — 분리의 **이유**가 "역할 분담"이 아니라 **컨텍스트 비공유**임이 밝혀진다
- [[two-instance-skill-authoring]] — *"저자 인스턴스의 자기평가가 아니라 fresh 인스턴스의 관찰로 검증한다"* 와 같은 원리
- [[../04-anti-patterns/fake-multi-agent-verification]] — 그래서 **검증자가 진짜 독립 실행됐는지**가 결정적이다. 공유 컨텍스트에서 연기된 검증은 이 이득을 통째로 잃는다

### ② Smart Friend (교차 프론티어)
서로 다른 프론티어 모델(Claude·GPT)을 짝지어 프로덕션에서 *"a meaningful stretch"* 동안 실질 이득을 냈다. 단 **에스컬레이션 체계라기보다 능력 라우터**로 기능했다.

### ③ 매니저 위임
매니저 에이전트가 자식 에이전트를 띄우는 상위 위임 — Devin에 **현재 라이브**.

## 실패한 패턴
**SWE-1.5를 primary로 쓴 smart-friend 실험** — 비용·속도 이점에도 불구하고 **품질 상한이 너무 낮아** 실패했다.

> ⚠️ **인용 정정**: 5차 라운드 수집 에이전트는 이를 *"약한 primary가 에스컬레이션 시점을 판단하지 못해서"* 라고 보고했으나, **메인이 원문을 다시 열어 확인한 결과 본문 표현은 "품질 상한이 낮았다"에 가깝다.** 에스컬레이션 판단 실패라는 인과 서술은 **원문이 아니라 수집자의 해석**이므로 그렇게 인용하지 말 것.
> (이 런은 **배치 검증자가 API 연결 끊김으로 사망**해 claim들이 미검증 상태였고, 메인이 헤드라인 1건만 직접 재확인했다. 나머지 R4 항목은 confidence를 낮춰 다뤄야 한다.)

## 실사용 규칙
1. **동시에 파일을 쓰는 에이전트를 둘 이상 두지 마라.** 스타일·코드 패턴에 대한 암묵적 결정이 파편화된다
2. **검증자에게 생성자의 컨텍스트를 주지 마라.** 주고 싶은 유혹이 크지만 그게 탐지력을 깎는다
3. **약한 모델을 primary로 두지 마라.** 상한이 primary에 고정된다. 보조로 큰 모델을 붙여도 못 넘는다
4. 추가 에이전트가 **행동(쓰기)** 을 하려 하면 설계를 의심하라. **지능(판단·탐지)** 만 기여하는 자리인지 확인

## 2026-12 보강: 언제 쓰지 말아야 하나

- **최신 모델은 쉽게 위임한다.** Opus 4.6은 서브에이전트를 과하게 쓰는 경향이 강하고 Opus 5도 이전 모델보다 쉽게 위임한다 [Official Doc · R1a:C8]. Fable 5.2는 위임을 권하는 제품 프롬프트에서 적극 위임하며, 도구 설명에 서브에이전트 비용을 적자 서브에이전트 수가 약 절반으로 줄었다 [Official Doc · R2:E5, 수치는 Anthropic 내부]. 상시 위임 지시는 재검토 대상이다 [R2:B1].
- **컨텍스트 단위로 나눈다.** Anthropic Applied AI 글은 서브에이전트를 줄이고 progressive disclosure로 맥락과 도구를 주는 쪽이 품질·비용·지연을 개선할 수 있다고 쓴다. 서브에이전트가 맞는 경우는 측정된 컨텍스트 비대, 버릴 수 있는 병렬 fresh context, 도구 선택 실패나 지시 충돌 세 가지다. 문제 유형별 분할은 "telephone game"이 된다 [Official Eng/Blog · 2026-10-22 · R2:F1, V-R2 #15].
- **단일 에이전트가 충분한 경우.** 코드 리뷰 과제에서 단일 에이전트가 멀티에이전트와 비슷하거나 나았다는 결과가 있다 [Preprint · arXiv 2611.23283 · R4:C-32, abstract·수치 없음]. 자동 생성 MAS는 CoT-Self-Consistency보다 못하면서 비용이 최대 10배였다 [Preprint · arXiv 2606.13003 · R5:R5-24]. 같은 논문의 "전문가 설계 MAS가 낫다"는 저자 synthetic 데이터셋에서만 보인 결과다(V-R5).
- 판단은 이 문서의 규칙 1~4에 위 조건을 더해 [[agent-orchestration]] hub에서 한다.

## 관련 자료
- [[agent-orchestration]] — 멀티에이전트 결정 hub
- [[orchestrator-worker-effort-scaling]] — 리서치 시스템의 노력 규모 규칙
- [[harness-cost-measurement]] — 서브에이전트 세금(비용 측). 이 문서와 짝
- [[generator-evaluator-separation]] — 컨텍스트 비공유가 분리의 실질
- [[two-instance-skill-authoring]] — 같은 원리의 스킬 저작판
- [[../04-anti-patterns/fake-multi-agent-verification]] — 분리가 실제로 일어났는지 확인하는 문제

## 출처
- https://cognition.com/blog/multi-agents-working (2026-04-22, Walden Yan — **메인 직접 fetch 확인**)
- https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop (2026-10-22, V-R2 원문 대조)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1a C8, R2 B1·E5·F1, R4 C-32, R5 R5-24
- 선행 글: Cognition "Don't Build Multi-Agents" (2025-06)
- work-history 2026-08-25.md
