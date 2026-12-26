---
name: _README
topic: 10-domains 폴더의 목적, hub 목록, hub 작성·승격 기준
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: 내부 설계 (차세대 고도화 계획 2026-12-27)
tags: [hub, domain-map, navigation, index]
status: active
revision_note: 2026-12-27 감사 반영: hub 표의 작업 단계 표식 '(W5b 작성)'을 지웠다.
---

# 10-domains: 영역별 hub

## 핵심 한 줄
하네스 질문을 "어느 영역의 결정인가"로 먼저 분류하고, 그 영역의 요약·결정 규칙·지도를 한 화면에서 보게 하는 진입점 폴더다.

## 이 폴더가 하는 일
01부터 07까지의 폴더는 자료의 형식(개념, 컴포넌트, 패턴, 안티패턴, 결정 트리, 사례, 이론)으로 나뉜다. 실제 질문은 형식이 아니라 영역으로 들어온다. "컨텍스트가 빨리 찬다", "에이전트가 너무 일찍 끝났다고 한다" 같은 질문은 여러 형식 폴더에 흩어진 자료를 함께 봐야 답할 수 있다.

hub 는 그 흩어진 자료를 영역 단위로 묶는다. hub 자체는 지식을 새로 쌓지 않는다. 각 hub 는 핵심 원칙 요약, 상황별 결정 규칙, 적용하지 말아야 할 조건, 측정 지표, 세부 자료로 가는 지도만 담는다. 세부 근거와 수치는 링크된 canonical 파일에 있다. 같은 사실이 hub 와 canonical 파일에 따로 자라면 둘 중 하나가 낡는다. 그래서 hub 에는 한 줄 요약과 링크만 둔다.

모델 특성, 런타임 기능, 사용자 하네스 기능은 섞지 않는다. 모델 특성은 [08-model-profiles](../08-model-profiles/_README.md), 런타임 사실은 [09-runtime-profiles](../09-runtime-profiles/_README.md)가 정본이다. hub 는 그 사실을 인용할 때 링크로만 가리킨다.

## hub 목록

| hub | 한 줄 역할 |
|---|---|
| [[model-adaptive-harness]] | 모델이 바뀔 때 하네스를 재평가하고 규칙을 덜어내는 방법 |
| [[context-engineering]] | 창 크기와 유효 길이의 차이, 도구 결과·compaction·캐시를 다루는 결정 |
| [[tool-engineering]] | 도구 수·설명·노출 방식, CLI·MCP·API 선택, 권한 경계 |
| [[environment-engineering]] | 저장소·린트·CI·브라우저 검증처럼 에이전트가 일하는 환경을 설계하는 일 |
| [[agent-orchestration]] | 단일·멀티·계획-실행·생성-평가·DAG 같은 구조 선택과 각 구조의 금지 조건 |
| [[state-engineering]] | 작업 상태를 대화 밖에 두고 재개·인계·대조하는 방법 |
| [[autonomous-execution]] | 목표 유지, 성급한 완료와 무한 루프, 실행 예산과 에스컬레이션 |
| [[harness-evaluation]] | 하네스 변경이 실제로 나아졌는지 재는 방법과 판정자 한계 |
| [[observability]] | 운영 중 신호 수집과 trace |
| [[reliability-recovery]] | 재시도·복구·실패 격리 |
| [[cost-performance]] | 비용과 지연을 품질과 함께 보는 법 |
| [[trust-security]] | 권한·공급망·주입 방어 |
| [[harness-portability]] | 여러 런타임에 같은 하네스를 옮기는 법 |
| [[harness-lifecycle]] | 하네스의 도입·유지·폐기 주기 |
| [[self-evolving-harness]] | 하네스를 자동으로 고치는 루프와 그 가드레일 |

마스터 결정 체계는 [[harness-decision-framework]]이고, 핵심 원리는 [[harness-design-principles]]에 있다. hub 는 이 둘을 영역별로 펼친 것이다.

## hub 작성 규칙
- 구조: 핵심 한 줄 → 언제 이 hub 를 여나 → 핵심 원칙(근거 ID 포함) → 결정 규칙 → 적용하지 말아야 할 조건 → 측정 지표 → 관련 자료(지도) → 출처.
- 원칙은 조건과 이유를 붙여 쓴다. 근거가 preprint 하나뿐이면 그렇게 적는다.
- 벤치마크 수치는 실사용 성능으로 일반화하지 않는다.
- 크기는 대개 3KB에서 9KB 사이다. 이보다 길어지면 세부가 hub 로 새어 들어온 것이다.

## hub 승격 기준
hub 는 처음에 이 폴더의 파일 하나로 시작한다. 그 영역에만 속하는 전용 문서가 hub 밖에 4개 이상 쌓이면 hub 를 폴더로 승격한다. 예를 들어 `10-domains/agent-orchestration/` 아래에 hub 본문과 전용 문서를 함께 둔다. 4개 미만이면 전용 문서는 형식 폴더(03-patterns 등)에 두고 hub 에서 링크한다. 승격할 때 파일명 stem 은 바꾸지 않는다. 위키 링크 `[[slug]]`가 stem 으로 해석되기 때문이다.

## 관련 자료
- [[harness-decision-framework]] — 영역을 가로지르는 마스터 결정 체계
- [[harness-design-principles]] — hub 원칙들이 기대는 상위 원리
- [08-model-profiles](../08-model-profiles/_README.md) — 모델 특성 정본
- [09-runtime-profiles](../09-runtime-profiles/_README.md) — 런타임 사실 정본

## 출처
- 내부 설계: 차세대 고도화 파일 계획(2026-12-27)
