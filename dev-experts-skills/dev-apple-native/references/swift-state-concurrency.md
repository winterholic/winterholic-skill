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

## v3: 값의 소유권과 isolation의 실제 의미
struct가 참조형 property를 소유하면 그 내부까지 자동 깊은 불변이 되지 않는다. copy-on-write collection의 동일 버퍼 공유는 구현 최적화이며 값 의미와 실제 copy 비용은 별도. Swift 6의 strict concurrency diagnostics는 Sendable/actor isolation을 검사하지만 업무 불변식·외부 I/O·unsafe/FFI의 정확성까지 증명하지 않는다. compiler language mode, default actor isolation, SDK의 annotation 및 dependency의 @preconcurrency를 구분. 무조건 nonisolated/unchecked Sendable로 오류를 없애지 않고 실제 소유자와 공유 안전성을 정한다.
actor는 격리된 상태의 접근을 serialize하지만 suspension point 이후 이전 상태가 여전히 유효함을 보장하지 않는다. 예: 검색 A가 revision 1을 저장한 뒤 네트워크 대기, B가 revision 2와 결과를 저장, A가 재개되면 stale. await 이전에 본 재고/권한/scene/선택이 이후에도 동일한지 재검사. 검사와 commit 사이에 추가 suspension이 있다면 다시 경쟁할 수 있다. actor 안에서 외부 요청을 오랫동안 기다리게 한다고 전체 함수가 하나의 transaction은 아님. 외부 서버에서 이미 일어난 효과는 actor의 rollback이나 revision 비교로 취소되지 않는다.
structured child task는 scope와 함께 관리; Task {}와 detached task는 별도 unstructured 수명과 context 상속/격리 정책을 가진다. 사용자가 화면을 닫았을 때 결과 표시를 취소할지, 이미 수락한 파일 저장/결제를 완료할지 업무 의미에 맞게 task owner를 분리. Task.cancel은 신호이며 실행 중 native library/continuation을 자동 중지하지 않는다. cancellation handler와 underlying operation의 취소·한 번만 resume·자원 release, 이미 완료된 결과와 race를 검증. 실제 취소를 무시하는 API라면 revision/scene generation을 확인하고 취소 후에도 worker 자원을 갖고 있는 동안 admission permit을 먼저 돌려주지 않는다.
@MainActor는 UI 상태의 isolation. async 함수라고 자동으로 CPU 작업이 별도 executor에 가는 것은 아니며 Swift 버전·isolation 설정의 영향. 동기 decode/모델 prefill/파일 파싱을 UI에서 실행하면 hitch가 날 수 있다. offload할 때 immutable Sendable input/result, task lifetime, priority·cancellation과 실제 trace를 확인. detached를 무조건 쓰면 구조화된 취소/priority/local context를 잃을 수 있다.
## v3: SwiftUI identity와 상태의 경계
Apple WWDC21 Demystify SwiftUI의 identity/lifetime/dependency 관계: body는 View 값의 계산, state storage는 View identity와 연결. 조건 분기에서 타입/구조적 위치가 바뀌거나 명시 id가 바뀌면 subtree의 상태가 초기화될 수 있다. 동일 데이터 ID여도 독립 window/편집 session의 상태는 구분해야 한다. stable ID는 한 목록의 의미 있는 sibling identity이며 새 UUID를 매 body에서 만들지 않는다. 상태 reset이 의도된 경우와 사용자의 draft 손실인 경우를 구분.
지원 버전에서 @State와 Observation 기반 @Observable 객체, @Bindable 및 기존 @StateObject/@ObservedObject는 owner와 관찰 방식의 계약이 다르다. 부모가 객체를 만들고 자식이 관찰할 때 자식의 lifetime으로 새 객체를 반복 초기화하지 않는다. @StateObject 초기값은 해당 identity 수명 동안 계속 사용될 수 있으므로 입력 ID가 바뀔 때 새 데이터를 로드할지 의도적 reset할지 결정. @Environment를 전역 mutable store로 사용하면 window 독립성과 테스트를 훼손할 수 있다. .task(id:)의 cancellation/restart 역시 cooperative; 실제 task가 끝나기 전의 외부 IO 및 stale 결과 검증 필요.
## 실제 실행 범위
[W3-E 개발용 실물](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md): Linux Swift 6.2.1, Swift 6 language mode. continuation으로 old actor operation을 실제 suspend, new 결과를 적용한 뒤 old resume에서 revision guard로 거부. cancel() 후 continuation은 gate가 명시적으로 release할 때 재개, Task.isCancelled 검사로 결과 거부. gate는 단일 대기자의 합성 test helper이며 production cancellation adapter 아님. Apple SDK, SwiftUI/Observation, MainActor의 Apple UI thread, OS lifecycle/IO NOT_RUN.
원전: https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html 공식 검색 발췌(직접 open은 redirect만), https://docs.swift.org/latest/documentation/swift/task/cancel%28%29/ 검색 발췌, https://developer.apple.com/videos/play/wwdc2021/10022/ 관련 transcript 발췌(2027-01-01). 영상 전체 시청 및 모든 Swift 6.2 annotation/SDK 조합 검증 아님.
