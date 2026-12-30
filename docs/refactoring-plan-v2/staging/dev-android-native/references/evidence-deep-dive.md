# Android 상태 복원의 실제 경계와 측정

## 무엇을 복원하는가
Compose 공식 Save UI state(S04, 47–111, 199–200행)는 saved instance state를 통한 소규모 UI 상태 복원, 제한된 Bundle 크기, ViewModel과 process death의 차이를 설명한다. 작은 식별자/선택 상태를 보존하고 무거운 화면 데이터는 지속 저장소에서 재구성하는 구조를 선택한다. 모든 transient 상태를 무조건 복원할 필요는 없다.

| 실패 환경 | 요구되는 계약 |
|---|---|
| recomposition | 순수 렌더와 안정적인 state 소유권 |
| configuration change | 선택/입력 보존, 리소스 재생성 |
| 시스템 process death | 작은 saved state + durable data 재조회 |
| 사용자 강제 종료/삭제 | 명시적 지속 정책과 지원 범위 |
| 계정 변경/권한 철회 | 이전 데이터의 무단 표시 금지, 상태 무효화 |

예: 목록 전체를 SavedStateHandle에 넣으면 크기 제한과 stale snapshot 위험이 있다. 선택 ID와 query를 복원하고 repository에서 목록을 다시 얻는다. 저장되지 않은 작업은 draft 정책을 별도로 설계. 기존 ID가 삭제되거나 권한을 잃었다면 빈 상세/오류 및 안전한 목록 복귀를 제공한다.

## Compose 작업과 성능
LaunchedEffect의 key와 작업 소유자, lifecycle-aware collect, view model scope와 persistence를 분리. suspend만으로 CPU 부하가 off-main으로 이동하지 않는다. 동일 요청이 반복 제출되거나 늦은 결과가 도착하는 사례를 상태 모델에서 검토한다.
Macrobenchmark 공식 문서(S05, 299–371행)는 emulator 성능의 대표성 한계, 반복 trace/JSON, compilation mode 및 startup mode를 설명한다. cold/warm/hot와 컴파일 상태를 섞지 않는다. baseline profile 적용 전후를 동일 release/profileable 구성과 실제 기기에서 측정. 실제 trace를 통해 startup, main thread, rendering, I/O를 나눈다.

## 과제
합성 복원 fixture는 작은 selection/query와 저장소 데이터를 분리하고 누락된 ID 및 계정 변경을 테스트한다. Android instrumentation, Bundle byte size, Activity/process recreation, Macrobenchmark를 대신하지 않는다.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-E 실제 실행 파일럿 (2026-12-30)
Kotlin/JVM 컴파일 후 별도 프로세스에서 14바이트 계정/선택 ID를 저장·복원했다. 현재 목록의 ID는 복원하고 삭제·계정 전환은 NONE 처리했다. Android SavedStateHandle/Bundle/Activity/실제 process death 검증은 아니며 원자적 저장/스키마 버전도 미구현. [실행 근거 및 한계](../../../evidence/phase3-pilot-e-native-sdk-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
