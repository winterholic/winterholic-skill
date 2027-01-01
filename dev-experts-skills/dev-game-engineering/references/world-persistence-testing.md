# 월드의 전환·저장·회귀
| 상황 | 불변식 | 검증 |
|---|---|---|
| 문/동굴 전환 | 로드 성공 후 안전 위치 활성화 | 중복 요청, 로드 실패, 되돌아오기 |
| 차량/썰매 | 입력 소유자 한 명, 안전 하차 | 반복 탑승, 포커스 상실, 경사 |
| NPC 인사 | 반응 발생/거절·중단이 명확 | 같은 event 재전송, 거리 변경 |
| 텔레포트 | 유효 지점, 속도/보간 상태 재설정 | 경계 지형, 잘못된 좌표, 이동 중 |
| 저장/복원 | schema version과 유효 stable ID | 구버전/손상/누락/중복 데이터 |
지역 streaming과 렌더 자산 소유권을 분리. 저장은 실제 진척도·설정·위치의 허용 범위를 정의, 원자적 기록·버전 migration·이전 유효 상태 복구. 입력 재개 시 누적 key와 delta를 정리. 저장 위치가 지형 변경 후 유효하지 않으면 안전한 fallback.
## 검증
GE-01: 30/60/변동 frame cadence에서 동일 입력 tick의 규칙과 이동 결과, 실제 키보드/터치 및 pause. GE-02: 문/동굴·저장/구버전·중복 이벤트·복구. GE-03: 구조 복잡성과 변경 비용·soak·profiling. 동일 seed/trace로 상태를 재생하되 실제 엔진·렌더·collision·조작감 검증을 따로 한다. 작은 1D 수치 fixture는 시간 처리의 일부만 확인. multiplayer 필요 시 권한 있는 서버 상태·지연·reconciliation을 별도 설계하며 우회/부정 방지를 약화시키지 않는다.

## v3: 월드 전환의 트랜잭션적 의미
zone 요청 generation/id → 준비/비동기 load → geometry/collision/필수 상태 준비 확인 → 안전 spawn 및 authority commit → 기존 자산 해제. 실패 시 기존 zone/안전 hub로 복구하며 중복/오래된 load completion이 최신 zone을 덮지 않게 request revision을 비교. visual fade 종료를 load commit의 증거로 취급하지 않는다. player state와 render asset을 분리; async loader가 늦게 성공했지만 lease가 끝난 경우 dispose/캐시 정책. spawn은 level version과 collision/허용 영역 기준, 카메라/velocity/input/prev transform을 의도대로 초기화. NPC·아이템·진척도의 stable ID와 지역 활성 수명은 다를 수 있다. reward/record의 동일 event id 중복과 동일 객체의 의도된 반복 획득 정책을 구별.
## v3: 저장의 계약과 실제 복구
schema version·world/content version, stable entity IDs, user settings, position/quest/inventory의 authority와 derived/cache 제외 여부를 결정. deserialize→validate→migration→cross-reference/invariant 검증→새 상태 commit; 검증 도중 현재 유효 상태를 부분 변경하지 않음. 지원하지 않는 새 version을 조용히 기본값으로 덮어쓰지 않는다. 실제 localStorage/IndexedDB/filesystem/server 저장은 용량/권한/동시 tab·partial failure 및 원자성의 범위가 다르다. 임시 파일/원자적 rename 또는 저장소 transaction과 검증된 이전 snapshot, save revision·충돌/동기화, 사용자에게 명확한 오류/복구. checksum은 손상 탐지이며 보안/업무 유효성 검증의 대체 아님. 저장 위치와 콘텐츠 migration 실패의 safe hub 정책, 기존 진행 보존, 실제 중단/재접속/복구 및 반복 저장 테스트.
[W3-D 개발 과제](../../../docs/refactoring-plan-v3/pilots/frontend-world-contracts/README.md): Set record dedup, version=1 JSON roundtrip, malformed JSON/unknown version/좌표 범위 초과의 거부 후 현재 상태 유지 확인. 메모리 문자열만 이용했으며 durable storage·old version migration·process crash·zone load·실제 세계/충돌·플레이 감각 미검증. JSON 예제는 실제 저장소 구현이나 원자성 인증이 아님.
