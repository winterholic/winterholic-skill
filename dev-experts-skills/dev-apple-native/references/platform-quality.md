# 플랫폼 통합·프로파일·배포
## 설계와 증상 진단
오프라인 앱은 UI→use case(필요 시)→저장소의 단순 경계를 우선. 비동기 IO와 CPU 작업을 UI 격리에서 분리하고, 오류·취소·복원·충돌 규칙을 명시한다. SwiftData/Core Data/파일은 query·동시성·migration·지원 OS·데이터 크기/손실 비용으로 선택. Keychain은 민감 자격 정보에 맞게 접근성과 동기화 정책을 검토. 사용자 데이터/권한을 로그에 노출하지 않는다.
| 증상 | 먼저 확인 | 흔한 오판 |
|---|---|---|
| 스크롤 hitch | frame trace, main actor workload, 이미지 decode | 무조건 lazy stack으로 교체 |
| 상태 초기화 | identity, scene/route 수명, 저장 성공 | 모든 상태를 singleton으로 이동 |
| 메모리 증가 | Allocations/Leaks, owner/task/cache 수명 | RSS 증가만으로 leak 확정 |
| 기기에서만 크래시 | OS/arch, 번들, entitlement, symbolicated log | simulator 통과=기기 합격 |
## UI와 실기기
keyboard/safe area/insets, Dynamic Type, VoiceOver, focus, landscape, 다중 window, 실제 macOS 메뉴/단축키. 입력 도중 화면 이동/키보드 열림/복원에서 화면과 저장 값의 계약을 확인한다. AP-01: 메모 CRUD·검색·복원·접근성, AP-02: 긴 리스트·취소·메모리, AP-03: 네이티브 라이브러리/모델 포함 빌드와 signing/arch 검증.
## 배포 계약
Xcode/Swift version, deployment target, device/OS, simulator/physical, build configuration, signing/provisioning, entitlements, privacy manifest 필요 여부, archive/build ID 및 심볼을 기록한다. App Store 심사 및 최신 정책은 현재 공식 문서를 확인. 비밀 키/인증서는 공유하지 않는다. release-like build의 성능과 실제 디바이스 로그를 분리. simulator·정적 fixture만으로 실제 기기/출시 통과 선언 금지.

## v3: scene, 프로세스와 저장
앱 process, scene/window, navigation destination, view identity, 저장 transaction의 수명은 다르다. iPad/macOS 다중 window에서 foreground scene 하나의 상태를 다른 scene의 것으로 덮지 않는다. scenePhase의 inactive/background 전환은 process 종료 통지 보장이 아니며 종료 시 한 번만 저장하면 강제 종료/메모리 압박에서 데이터가 사라질 수 있다. UI의 route/filter/selection은 작은 ID로 복원하고 실제 사용자 데이터는 변화마다 적절한 transaction 또는 명시 저장에 넣는다. 저장 성공/실패·충돌·재시도와 unsaved draft의 수명을 정의. 복원 전에 ID 존재/접근권한·schema migration을 확인하고 누락된 대상을 안전하게 처리. background execution은 entitlement/OS 정책/시간 예산과 scheduling에 의존; 임의로 계속 실행 가능하다고 가정 금지.
Core Data managed object/context 또는 SwiftData model context는 사용하는 concurrency contract에 맞게 소유. 다른 actor/thread에서 동일 mutable model/context를 무단 공유하지 않는다. stable identifier 또는 immutable DTO를 전달하고 각 작업의 transaction/save/merge 및 conflict를 정의. 파일의 atomic replace는 이름 전환의 원자성과 crash durability를 구분; 실제 저장소 API·보호 수준, disk full/kill/upgrade 테스트. Keychain은 secret storage 정책의 일부이며 모든 사용자 문서를 저장하는 장소가 아니다.
## v3: native inference를 앱에 연결할 때
앱 startup에서 모델 load/compile/specialization을 강제로 수행하면 cold launch가 느려질 수 있고 first use에만 미루면 첫 요청이 느려진다. 기능 활성/다운로드·lazy load·prewarm의 사용자 기대/전력/공간을 비교. 화면 이동이나 background 전환에서 GPU 사용과 메모리 압박, 모델 lease/공유 런타임·취소/배터리 정책을 명시. model load success, first token, 지속 처리량, app responsiveness 및 실제 품질을 별도 계측. Core ML computeUnits는 허용 범위이며 실제 op/device 배치의 증거가 아니다. Xcode performance report의 cached/uncached load 및 prediction/device usage는 공식 검색 발췌에서 확인; 실제 앱의 Instruments Allocations/Time Profiler 및 기기별 thermal·memory warnings를 별도 확인.
실기기 검증은 target OS/architecture, debug vs release-like archive, simulator의 다른 GPU/CPU와 실제 OS memory limit, 장시간 background/resume·memory pressure, 네트워크 없음·권한 거절·disk full·손상 데이터, 키보드/VoiceOver/Dynamic Type. 성능과 품질을 동일 사용자 동작/조건에서 비교. 서명/provisioning 및 entitlement, 포함 framework/모델의 라이선스·지원 slice 및 archive 설치를 확인하되 실제 배포/심사 성공을 추측하지 않는다. [W3-E 개발용 실물](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md)의 Linux Swift는 위 platform 검증과 별개.
원전: https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode (2027-01-01 공식 검색 발췌, 직접 페이지는 JS shell). 기존 플랫폼 API의 버전/정책 전수 조사 및 실기기 미실행.
