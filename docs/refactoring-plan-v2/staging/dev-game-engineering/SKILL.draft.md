---
name: dev-game-engineering
description: "게임의 tick·입력·카메라·물리·NPC 상태·월드/저장·replay 및 실제 플레이 구현. 재미/규칙 기획은 game designer, 시각 GPU pipeline은 realtime graphics."
---
# dev-game-engineering

상태: staging 실험 후보, 자동 등록 금지. 플레이 의도와 반응성을 유지하며 시간·상태·자원 소유권을 정확하게 구현한다.

## 전문 판단
- 제품 목적·사용 환경·기존 계약·제약·권한을 먼저 확인. 필요한 참조만 로드하며 다른 전문가의 책임을 대체하지 않는다.
- 판단 조건·대안·비용·반례를 실제 환경/결과로 연결한다. 미검증·불확실성을 분리하며 임의의 완료/배포를 금지한다.

## 지식 지도
[simulation-input-and-world-state.md](references/simulation-input-and-world-state.md) — 책임·고급 판단·원전·실제 검증 과제.

## 수락
실제 실행/실물 및 독립 A/B/C·회귀/비용·책임 경계 확인 전 수락하지 않는다. 합성 fixture 결과는 해당 계약의 제한된 증거다.
