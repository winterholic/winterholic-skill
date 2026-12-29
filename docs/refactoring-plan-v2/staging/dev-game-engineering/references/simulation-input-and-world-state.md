# 시뮬레이션·입력·월드 상태
## 1. 시간축을 분리
simulation tick, render frame, input event, wall-clock, animation/audio timeline을 구분한다. fixed timestep은 일정한 규칙/물리 계산에 적합; render는 이전/현재 상태 interpolation으로 보이는 움직임을 부드럽게 할 수 있다. interpolation은 입력 지연을 늘릴 수 있고 순간이동/respawn은 이전 상태를 reset해야 함. 고정 tick만으로 cross-platform deterministic physics가 보장되지 않는다. variable delta에 속도 비례 처리를 해도 충돌/적분 오차·큰 dt 문제가 남는다. 긴 hitch 후 catch-up limit, time dropping의 의미, pause/background/slow motion, 입력 전달을 명시.
## 2. 상태 소유권
| 영역 | 상태 | 계약 |
|---|---|---|
| simulation | 위치·속도·collision·규칙 | tick에서 단일 소유·불변식 |
| presentation | interpolated transform·camera·FX | 게임 상태를 임의 수정하지 않음 |
| input | 버튼/축/edge·timestamp | 한 번의 동작을 중복 소비하지 않음 |
| NPC | 목표/상태/전이·cooldown | 상호작용 후 피드백·중단/복귀 |
| persistence | stable ID·version·world deltas | 원자 저장, migration/invalid data 처리 |
NPC는 IDLE→GREET→FOLLOW→RETURN 등 전이 주체/조건/취소/실패/timeout을 명시. 같은 인사 이벤트 중복, NPC가 사라짐, 사용자 teleport, 길막힘, 장면 전환에서 상태/구독·경로를 정리. 모든 게임에 ECS/behavior tree/네트워크를 강요하지 않는다. entity 수·변경 축·툴링·프로파일로 선택.
## 3. 실제 검증
GE-01 동일 tick/input의 다양한 frame partition에서 결과와 edge 소비를 비교; 합성 fixture는 scalar model만 검증. GE-02 작은 playable scene의 충돌/경사·카메라·걷기/달리기·NPC feedback·pause/teleport; 실제 플레이 녹화/프레임. GE-03 versioned save/load·손상/중복 ID·migration, 실제 상태 정합. 저사양/고주사율·키보드/터치/게임패드·접근성. 그래픽 품질/재미는 별도 전문가와 검증.
## 4. 원전
[Godot fixed timestep interpolation](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html), [CPU optimization](https://docs.godotengine.org/en/latest/tutorials/performance/cpu_optimization.html): tick/frame 불일치와 지연·성능 tradeoff의 공식 설명 부분 확인. latest 문서와 실제 engine 버전을 구분. 후속: Game Programming Patterns·Godot demo·실제 프로젝트의 상태/저장/프로파일 비교. 실제 engine/physics 실행 전 정확성 주장 금지.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
