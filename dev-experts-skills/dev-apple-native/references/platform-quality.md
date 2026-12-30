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
