---
name: dev-android-native
description: "Android 앱·Compose/Views·프로세스 복원·성능·배포 전문 후보. Android SDK 기반 네이티브 앱과 장치/OS 진단. 언어 자체는 Kotlin, 크로스플랫폼은 Flutter/React Native, 모델 추론은 on-device-ai. 모든 소규모 앱에 대형 샘플 아키텍처를 복제하지 않는다. 수락 전 자동 라우팅/설치 등록 금지."
---

# dev-android-native — Android 앱·Compose/Views·프로세스 복원·성능·배포
> 기준: 2026-12 · IMPLEMENTED_UNVALIDATED. 명시적 후보 검토용; 활성 카탈로그 미등록.

## 책임 경계
Android SDK 기반 네이티브 앱과 장치/OS 진단. 언어 자체는 Kotlin, 크로스플랫폼은 Flutter/React Native, 모델 추론은 on-device-ai. 모든 소규모 앱에 대형 샘플 아키텍처를 복제하지 않는다.
프로젝트의 목표와 지원 환경·기존 계약을 우선. 실제 버전/권한/라이선스 확인 후 작업한다.
## 지식 지도
- `references/android-state-architecture.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `references/device-performance-release.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `examples/pilot-brief.md` — 개발용 합성 과제와 한계(holdout 아님).
## 핵심 안티패턴
- ViewModel로 process death까지 자동 복구한다고 가정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- Bundle에 대형 데이터 저장 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- debug/emulator 수치로 출시 성능 판정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 권한 거부를 비정상 종료로 처리 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 대형 아키텍처를 작은 앱에 강제 금지. 위 지식의 원인·대안·실제 검증으로 판단.
## 증거 계약
사용자 목표/지원 범위와 불변식을 고정한다. 실제 증상과 원인 가설을 구분하고 버전·환경을 명시한 최소 재현 및 대조를 선택한다. 정적·합성 검증과 실제 환경 결과를 구분. 증거·재현 방법·잔여 위험 및 미검증을 남긴다. 기존 조합 대비 A/B/C 독립 평가와 별도 holdout 전 수락하지 않는다. 실제 프로젝트 비공개 소스/키/데이터의 공개 저장소 반입 금지.
## 개발용 평가
AN-01~03: Activity/프로세스 복원과 stable ID, 권한/동기화, 실제 release-like 앱의 Macrobenchmark. Kotlin/JVM 실제 코루틴 취소/cleanup·stale revision 및 작은 ID 복원 검증 추가; Android 빌드·실기기 NOT_RUN.

## v3 전문 판단
`references/android-state-architecture.md`의 composition/lifecycle/process·Flow/task 수명, `references/device-performance-release.md`의 실제 빌드/장치 성능/추론 및 배포 계약. 후보 비활성 유지.
