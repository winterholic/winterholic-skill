---
name: dev-apple-native
description: "Apple 네이티브 앱의 상태·동시성·생명주기·실기기 품질 전문 후보. Swift/SwiftUI/UIKit/AppKit 기반 iOS·iPadOS·macOS 구현과 진단. 크로스플랫폼은 기존 모바일 스킬, 모델 실행 자체는 on-device-ai, 표현·경험은 BIZ 담당. watchOS/tvOS/visionOS의 세부 API는 초기 범위 밖. 수락 전 자동 라우팅/설치 등록 금지."
---

# dev-apple-native — Apple 네이티브 앱의 상태·동시성·생명주기·실기기 품질
> 기준: 2026-12 · IMPLEMENTED_UNVALIDATED. 명시적 후보 검토용; 활성 카탈로그 미등록.

## 책임 경계
Swift/SwiftUI/UIKit/AppKit 기반 iOS·iPadOS·macOS 구현과 진단. 크로스플랫폼은 기존 모바일 스킬, 모델 실행 자체는 on-device-ai, 표현·경험은 BIZ 담당. watchOS/tvOS/visionOS의 세부 API는 초기 범위 밖.
프로젝트의 목표와 지원 환경·기존 계약을 우선. 실제 버전/권한/라이선스 확인 후 작업한다.
## 지식 지도
- `references/swift-state-concurrency.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `references/platform-quality.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `examples/pilot-brief.md` — 개발용 합성 과제와 한계(holdout 아님).
## 핵심 안티패턴
- UI 상태를 전역으로 이동해 identity 문제 은폐 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- actor를 사용하면 await 전후 invariant가 유지된다고 가정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 취소 호출만으로 늦은 응답이 사라진다고 가정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 시뮬레이터 수치로 실기기 성능 판정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 배포 대상·entitlement·서명 확인 없이 출시 선언 금지. 위 지식의 원인·대안·실제 검증으로 판단.
## 증거 계약
사용자 목표/지원 범위와 불변식을 고정한다. 실제 증상과 원인 가설을 구분하고 버전·환경을 명시한 최소 재현 및 대조를 선택한다. 정적·합성 검증과 실제 환경 결과를 구분. 증거·재현 방법·잔여 위험 및 미검증을 남긴다. 기존 조합 대비 A/B/C 독립 평가와 별도 holdout 전 수락하지 않는다. 실제 프로젝트 비공개 소스/키/데이터의 공개 저장소 반입 금지.
## 개발용 평가
AP-01~03: 오프라인 메모의 상태 소유권·stale async response·복원 계약, 실제 iOS/macOS 빌드와 Instruments/실기기 확인. Linux Swift 6.2.1 실제 컴파일 및 actor 재진입·stale result·협력적 취소 검증을 추가. Apple SDK/서명/실제 앱은 NOT_RUN.

## v3 전문 판단
`references/swift-state-concurrency.md`의 isolation과 작업 수명·SwiftUI identity, `references/platform-quality.md`의 scene/저장/실기기 검증 및 모델 통합 비용을 연결. 후보 비활성 유지.
