# Apple 앱의 수명과 재진입: 논리적 경쟁 조건

## 데이터 레이스 안전과 원자성은 다르다
Swift Evolution SE-0306(S02, 검색 발췌 Actor reentrancy)은 actor-isolated async 함수가 suspension point에서 interleave될 수 있음을 설명한다. SwiftUI의 task(id:) 설명(S03, 검색 발췌)은 ID 변화 및 view 이탈의 취소 계약을 제공한다. 실제 컴파일러/언어 모드별 executor 규칙은 해당 버전에서 확인한다. await가 CPU 작업을 자동으로 백그라운드에 보내거나 취소가 이미 발생한 부작용을 되돌리는 것은 아니다.

## 구체적인 실패
검색 A 시작→검색 B 시작→B 완료→A 완료. actor를 사용해 데이터 레이스를 막아도 오래된 결과가 마지막으로 적용될 수 있다. 해결은 작업 소유자와 요청 generation을 명시하고 실제 적용 직전 현재 ID·취소·scene/계정 상태를 검사하는 것. 외부 저장/결제가 이미 처리된 경우에는 단순 최신 응답 필터를 넘어 상태 확인과 정합성 복구가 필요하다.
- UI transient: view identity/scene의 수명과 연결, 입력 중인 값과 서버로 저장된 값 구별.
- Durable data: explicit repository/transaction, schema version, atomic persistence, 오류/복구. scene 복원으로 DB 저장을 대신하지 않는다.
- Actor: await 전후 invariant를 확인. CPU-heavy 작업의 실행 경계·cancel 협조·Sendable 및 실제 language mode를 진단. 경고를 unchecked로 숨기지 않는다.

## 실기기 진단
UI hitch는 body recomputation, layout/draw, 이미지 decode, main actor CPU block, I/O, allocation/GC가 아니라 ARC/메모리 압력 등으로 구분한다. 단일 FPS 수치에만 의존하지 말고 입력 지연과 p95 frame time, 반복 scene 전환과 memory high-water mark를 같이 관찰한다. OS 버전, device/simulator, build configuration, refresh rate, trace 기록. iOS/macOS의 UI/entitlement/sandbox와 다른 OS Swift의 언어 test를 혼동하지 않는다.
공유 fixture의 generation 모델은 순서와 취소의 계약만 검증한다. SwiftUI/actor 실제 실행, Xcode, Instruments 및 실기기 미실시.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-E 실제 실행 파일럿 (2026-12-30)
Swift 6 언어 모드로 실제 Linux actor 코드를 컴파일해 continuation으로 A→B→A 완료를 통제했다. actor 단독은 A, generation 검사 적용은 B가 최종 결과였다. 논리적 최신성과 데이터 레이스 안전은 다르다. 실제 SwiftUI/scene/cancellation/외부 부작용·Xcode·실기기 검증은 아니다. [실행 근거 및 한계](../../../evidence/phase3-pilot-e-native-sdk-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
