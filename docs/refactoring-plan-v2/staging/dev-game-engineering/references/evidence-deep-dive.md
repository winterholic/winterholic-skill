# 게임 시간축, 입력 소비, 순간이동과 복원

## tick과 frame의 분리
Godot 4.8 interpolation 문서(S07, 33–70행)는 물리와 렌더링의 분리, 초기 배치·순간이동에서 이전 transform을 갱신해야 하는 이유를 설명한다. 실제 프로젝트 engine 버전을 우선. fixed tick은 일정한 시뮬레이션 모델의 수단이지 플랫폼간 determinism을 보장하지 않는다.

- simulation: 고정 tick에서 입력·collision·상태 전이를 적용. render는 previous/current snapshot을 alpha로 보간; 상태를 임의 수정하지 않는다.
- input: 지속 axis와 단발 edge를 분리. 120Hz render와 60Hz simulation에서 한 번의 상호작용이 2회 소비되거나 사라지지 않게 queue/id로 명시.
- hitch: 최대 처리 tick 수를 정하고 시간 손실/지연 정책을 명시. pause나 background 복귀의 큰 delta를 무제한 catch-up하지 않는다. 네트워크 동기화가 필요한 게임은 별도 계약.
- teleport: current와 previous transform을 함께 reset, camera/velocity/동행 NPC 정책·collision 검사. 잘못된 목적지라면 복구. 이동 보간을 거쳐 세계를 가로지르는 연출은 별개의 의도.
- persistence: stable ID, schema version, 원자적인 durable write, 부정합/삭제된 지역 fallback. 일시적인 애니메이션 state를 전부 저장하지 않는다.

## 실제 관찰
동일 입력 sequence와 총 simulation time에서 서로 다른 render frame partition을 비교한다. edge 단일 소비, teleport 직후 보간, hitch 정책을 독립 테스트. 공유 fixture는 정수 tick과 scalar 위치만 검증한다. 실제 엔진의 물리/카메라/NPC·프레임 지연·재현성·저장/로드는 별도 실행 필요.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-B 탐험 실물 파일럿 (2026-12-30)
Node 고정 0.05초 step에서 이동 방향 정규화, 달리기, 바위 충돌, 발견 중복 방지, 동료 상태·복귀 불변식을 실제 검증했다. 현재 충돌은 바위만, NPC는 직접 추적이라 막힘 가능, 브라우저 입력/프레임 타이밍·물리 엔진·저장·모바일은 미검증. 전체 경로와 실패 복구를 검증하지 않은 성공 replay는 충분하지 않다. [실행 근거와 한계](../../../evidence/phase3-pilot-b-exploration-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미실행.
