# Swift와 UI의 상태·수명
## 값, 참조, 소유권
struct의 값 의미와 class의 참조 정체성을 구별한다. collection copy-on-write의 동작과 실제 메모리 비용은 프로파일로 확인. ARC는 강한 참조 순환을 자동 해소하지 않으므로 owner→task/closure/delegate→owner 수명 그래프를 그린다. weak/unowned는 의미가 맞는 경우에만 사용하며 unowned는 수명이 보장되지 않으면 위험하다. 모든 closure에 weak self를 적용하는 규칙은 작업 중 의도치 않은 해제·결과 유실을 일으킬 수 있다.
## 동시성
Swift Language Guide Concurrency https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html (2026-12-31 검색 발췌 확인): 구조화된 task, actor 격리, 협력적 취소. actor가 mutable state 접근을 직렬화해도 await 전후에는 다른 작업이 실행될 수 있다. await 후 상태·세대 번호를 다시 확인한다. MainActor는 UI 상태 격리이며 CPU 작업을 main thread에서 실행하라는 뜻이 아니다. Sendable, 언어 모드, SDK, 배포 대상에 따라 검사/지원이 다르므로 프로젝트의 실제 toolchain으로 컴파일한다.
## SwiftUI identity
Apple WWDC21 Demystify SwiftUI https://developer.apple.com/videos/play/wwdc2021/10022/ (검색 발췌 확인): identity·lifetime·dependency 관계. View 값의 재생성과 상태 수명의 종료는 다르다. 목록의 데이터 ID는 안정적이고 유일해야 한다. 재정렬할 때 index 또는 매 렌더 UUID를 쓰면 편집 상태·선택이 다른 항목에 붙거나 초기화될 수 있다.
| 상태 종류 | 후보 소유자 | 주의 |
|---|---|---|
| 작은 일시 UI | View state | identity 변경 시 초기화 가능 |
| 편집/화면 상태 | 화면 소유 모델·binding | 중복 source of truth 금지 |
| 복구할 선택·route | scene/복원 가능한 작은 ID | 영속 데이터 전체를 저장하지 않음 |
| 사용자 데이터 | 저장소/파일/DB | 원자적 저장·migration·오류 처리 |
Observation과 기존 ObservableObject 방식은 지원 OS/toolchain에 맞춰 선택. UIKit/AppKit interop에서는 coordinator/delegate 수명, update와 dispose, 양방향 feedback loop를 검증한다. UIKit만으로 가능한 작업에 강제 SwiftUI 이식 금지.
## 비동기 검색 예
검색 A가 시작된 뒤 B가 완료되고 A가 뒤늦게 완료되는 경우 취소만 믿지 않는다. query revision과 요청 ID가 현재 값일 때만 적용한다. background 전환·화면 이탈·다중 scene에서 취소 및 stale response를 검증. 동일 상태를 초기화와 task에서 중복 호출하지 않는다.
