# 시간과 상태 계약
Godot physics interpolation 소개 https://docs.godotengine.org/en/4.5/tutorials/physics/interpolation/physics_interpolation_introduction.html (2026-12-31 검색 발췌 확인). 고정 물리 tick과 불규칙한 렌더 간 변환의 보간, 시각적 지연과 카메라/입력 tradeoff. 실제 엔진 버전의 동작은 별도 검증.
## 루프
입력 수집→고정 tick에서 명령/규칙/physics→이전·현재 상태 snapshot→렌더 보간. 속도는 거리/초, tick에서 delta를 한 번 적용. 프레임당 일정 거리 이동은 FPS 종속. accumulator, max substeps, frame stall 시 catch-up 정책·pause/visibility의 delta 재설정. 과부하를 숨기려고 제한을 무한 증가시키지 않는다. 렌더 보간은 authoritative physics state를 변경하지 않으며 teleport 직후 previous=current로 스냅해 고스트 이동 방지. replay는 tick, seed, input ordering, 엔진·부동소수점 환경에 의존; fixed tick만으로 플랫폼 간 determinism을 보증하지 않는다.
## 상태/입력
pressed/held/released 구분, 반복 입력·focus loss·touch cancel에서 stuck key 해제. 소유권이 명확한 state machine 또는 작은 객체 구조부터; ECS는 대규모 데이터 지향 갱신/조합이 필요한 경우 비교. 명령·이벤트·UI 피드백 분리, 동일 상호작용 ID의 중복 효과 금지. NPC idle/approach/greet/follow/recover에서 전이 guard·timeout·취소 및 이동 가능 경로.
## 물리
kinematic/rigid body, collider/trigger, layer/mask, ground contact, slope/step, fast object tunneling 및 실제 physics engine의 CCD 지원. root motion과 이동 velocity의 소유자를 하나로 정한다. 경사·충돌·낙하·카메라 obstruction·NPC stuck은 실제 시뮬레이션에서 재현. 플레이 입력과 화면 반응의 시간차는 frame time과 별도 관측.
