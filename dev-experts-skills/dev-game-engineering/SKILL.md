---
name: dev-game-engineering
description: "게임 루프·입력·물리·상태 전이·저장 복구 전문 후보. 게임/탐험 월드의 동작 구현. 플레이 재미·밸런스는 game-designer, GPU 렌더는 realtime-graphics, 조형·애니메이션은 BIZ 담당. 단순 CSS 애니메이션이나 서버 CRUD에는 과잉 구조 금지. 수락 전 자동 라우팅/설치 등록 금지."
---

# dev-game-engineering — 게임 루프·입력·물리·상태 전이·저장 복구
> 기준: 2026-12 · IMPLEMENTED_UNVALIDATED. 명시적 후보 검토용; 활성 카탈로그 미등록.

## 책임 경계
게임/탐험 월드의 동작 구현. 플레이 재미·밸런스는 game-designer, GPU 렌더는 realtime-graphics, 조형·애니메이션은 BIZ 담당. 단순 CSS 애니메이션이나 서버 CRUD에는 과잉 구조 금지.
프로젝트의 목표와 지원 환경·기존 계약을 우선. 실제 버전/권한/라이선스 확인 후 작업한다.
## 지식 지도
- `references/simulation-state.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `references/world-persistence-testing.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `examples/pilot-brief.md` — 개발용 합성 과제와 한계(holdout 아님).
## 핵심 안티패턴
- frame에 비례한 고정 이동거리 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- teleport 후 이전 위치로 보간 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- pause 복귀에 큰 delta를 그대로 누적 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- state 변경의 중복 이벤트 허용 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 모든 소규모 게임에 ECS/네트워크 강제 금지. 위 지식의 원인·대안·실제 검증으로 판단.
## 증거 계약
사용자 목표/지원 범위와 불변식을 고정한다. 실제 증상과 원인 가설을 구분하고 버전·환경을 명시한 최소 재현 및 대조를 선택한다. 정적·합성 검증과 실제 환경 결과를 구분. 증거·재현 방법·잔여 위험 및 미검증을 남긴다. 기존 조합 대비 A/B/C 독립 평가와 별도 holdout 전 수락하지 않는다. 실제 프로젝트 비공개 소스/키/데이터의 공개 저장소 반입 금지.
## 개발용 평가
GE-01~03: 작은 탐험 월드의 이동·상호작용·저장 복구. fixture는 30/60/변동 tick 합계, 중복 이벤트, 복원 상태 검증. 추가 실제 Chromium의 수동 cadence 주입, bounded catch-up, pause, teleport, record dedup과 JSON restore 검증. 실제 엔진·조작감·충돌·영속 저장·실제 플레이 NOT_RUN.

## v3 전문 판단
`references/simulation-state.md`: authoritative tick·입력 sampling·보간·overload와 `references/world-persistence-testing.md`: 전환·소유권·저장 버전·복구 불변식. 후보 비활성 유지.
