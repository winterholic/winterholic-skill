# React와 외부 런타임의 소유권
[React Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects), [Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects): 외부 시스템과의 동기화, cleanup 및 재동기화의 공식 설명. Effect는 파생값 계산/사용자 이벤트를 대신하지 않지만, 외부 엔진·구독·DOM 연동에서는 적절한 수단이다.
| 상태 | 책임 | 주의 |
|---|---|---|
| React UI | 선택/필터/메뉴/사용자-visible state | 변경 시 render, 최소 필요한 state |
| 실시간 엔진 | 위치/물리/animation tick·GPU resource | 매 frame React setState를 강제하지 않음 |
| 외부 I/O | 연결/요청/구독·취소 | effect lifecycle와 stale result 차단 |
| 공유 자원 | cache/texture/geometry/worker owner | 참조 수명과 unmount/해제 책임 |
시각 engine state를 React와 매 frame 양방향 복제하면 feedback loop·GC·과도한 render 비용 가능. UI에 필요한 변화만 구독/샘플링하고 엔진의 소유권을 유지한다. React Strict Mode의 개발 재실행을 숨기는 플래그로 lifecycle 결함을 덮지 않는다. setup→cleanup→setup에서 같은 사용자-visible 결과, 중복 구독/애니메이션/네트워크가 없는지 검사.
실제 최적화: React Profiler의 commit render 비용과 browser performance/GPU frame time·long task·memory trace를 분리; memo/virtualization으로 실제 사용자 동작이 빨라지는지. [Three.js dispose](https://threejs.org/manual/pages/how-to-dispose-of-objects.html)는 외부 GPU 자원 책임의 예. DOM unmount나 scene remove만으로 모든 texture/material을 dispose했다고 간주하지 않는다. 실제 GPU pipeline은 realtime-graphics 후보의 책임. React render 감소와 시각 품질 보존을 별도 검증.
