# 네이티브 상태·수명·성능 판단
## 1. 지원 행렬부터 고정
Xcode/Swift language mode·SDK·deployment target·OS·CPU architecture·device/simulator·Debug/Profile/Release·entitlements를 기록. 앱의 minimum target과 현재 build SDK를 혼동하지 않는다. iOS 17/macOS 14 이상 등 Observation 지원은 실제 대상에서 확인; 더 낮은 target에는 ObservableObject 등 기존 방식이 필요할 수 있다. UIKit/AppKit interop을 기존 자산/복잡한 플랫폼 기능에 활용할 수 있으며 SwiftUI 전면 재작성은 목적이 아니다.

## 2. 상태와 소유권
| 범위 | 선택 후보 | 주의 |
|---|---|---|
| view transient | State, Binding | view identity 변경/재생성으로 사라질 수 있음 |
| feature state | Observation/ObservableObject 등 소유자 | 상태의 단일 소유자·일관된 업데이트 |
| 앱/scene | scene/application 모델, environment | 여러 창·scene의 독립 상태와 공유 상태 구분 |
| 지속 데이터 | 저장소/Core Data/SwiftData/파일 | migration·오류·복구·동시 저장 |
| 비밀 | Keychain 및 권한 정책 | 로그/일반 상태 저장 금지 |
view body는 값에서 화면을 표현하고 작업을 임의로 반복 생성하지 않는다. .task의 ID/수명과 cancellation을 검토. async는 자동 background 실행이 아니다. UI 상태는 적절한 MainActor 격리, CPU 작업은 별도 소유/실행 경계; actor는 await에서 다른 작업이 진행될 수 있으므로 응답 적용 시 최신 요청/상태를 다시 확인. Sendable을 무리하게 unchecked로 붙여 진단을 숨기지 않는다.
../../examples/native_request_gate.swift는 순서가 뒤집힌 결과와 취소된 결과의 상태 적용을 차단하는 순수 Swift actor 예제. Linux Swift 실행은 언어 계약만 확인하며 실제 Apple UI/기기 결과가 아니다.

## 3. 진단 분기
- 느린 목록: UI thread/main actor trace, layout/identity·데이터 크기·이미지 decode/캐시/네트워크 구분. 60/120Hz의 프레임 예산은 전체 pipeline을 공유한다.
- 메모리: retain cycle·실제 소유권·ARC와 캐시/네이티브 모델 buffer·메모리 압박/앱 종료 구분. Allocation/Leaks·실제 기기 footprint, 반복 진입/종료.
- 상태: rotation/keyboard/background/process termination·복원·다중 scene·권한 거부·네트워크 실패. 앱 background가 언제나 계속 실행된다는 가정 금지.
- 배포: 실제 target/아키텍처·bundle·서명/entitlement·privacy 정책·release build 실행 및 crash symbolication. 자격증명 없이 출시 완료 주장 금지.

## 4. 수락
AP-01 실제 iOS/macOS 오프라인 앱의 CRUD/복원/키보드/Dynamic Type/VoiceOver; AP-02 실기기 Instruments의 hitch/메모리/취소 및 동일 기능 전후; AP-03 bundle/arch/권한·서명 검증. simulator/언어 test를 기기 성능이나 App Store 통과로 대체하지 않는다.

## 5. 원전
[Apple Managing model data](https://developer.apple.com/documentation/SwiftUI/Managing-model-data-in-your-app), [Building your app’s content with SwiftUI](https://developer.apple.com/documentation/technologyoverviews/building-your-apps-content-with-swiftui), [Swift 6 migration](https://www.swift.org/migration/documentation/migrationguide/), [Data Race Safety](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/dataracesafety/). 공식 설명 일부 확인; Apple OS별 기능/스토어 정책 최신성은 실제 프로젝트에서 재확인.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
