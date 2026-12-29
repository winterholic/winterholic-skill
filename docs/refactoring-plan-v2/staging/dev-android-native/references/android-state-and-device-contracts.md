# Android 상태·수명·실기기 계약
2026-12-29 · 조사/구현 초기본. 프로젝트의 Gradle/AGP/Kotlin/JDK/Compose BOM, min/target/compile SDK, ABI, 기기/OS·build variant부터 고정. 최신 공식 지원 확인 전 버전 추천 금지.
## 1. 상태와 복원
| 상태 | 소유 후보 | 복원 범위 |
|---|---|---|
| 순간 UI | remember | composition 수명 |
| 작은 UI 선택/입력 | rememberSaveable | 지원되는 saved-state 복원 |
| 화면 업무 상태 | ViewModel + StateFlow | configuration change, process 재생성은 별도 |
| 복원용 ID/작은 query | SavedStateHandle | 시스템 지원 process 재생성 |
| 실제 기록/대용량 데이터 | Room/파일/repository | 명시적 지속·migration·오프라인 |
ViewModel 생존은 process death 생존과 다르다. 저장 상태는 작고 직렬화 가능한 값/ID 중심. 사용자가 강제로 종료/삭제한 경우까지 복원 보장하지 않는다. 데이터 저장 완료와 UI 표시를 구분. 한 화면 안에서도 입력/서버 상태/파생 상태·권한·오류를 구분한다.
## 2. Compose와 lifecycle
state hoisting은 변경 소유권·재사용·테스트의 선택이지 모든 state를 ViewModel로 옮기는 규칙이 아니다. UI 이벤트→상태/작업→렌더의 단방향 흐름, lifecycle-aware collect, LaunchedEffect의 key와 DisposableEffect cleanup, navigation scope. composable 본문에서 I/O를 반복 실행하지 않는다. cancellation과 늦은 결과를 구분; 취소해도 외부 작업이 이미 완료될 수 있으므로 최신 요청인지 확인. suspend가 메인 스레드의 CPU 작업을 자동 분리하지 않는다. structured concurrency와 필요한 dispatcher를 선택. WorkManager는 지속되어야 하는 지연 가능한 작업 후보이지 정밀한 시간/무한 background 실행 보장 아님.
## 3. 실제 기기 진단
- startup cold/warm/hot, jank/frame timing, main-thread blocking, allocation/GC, ANR, 네트워크/배터리·thermal, memory pressure를 구분. Debug/emulator 결과와 release/profileable 실제 기기를 분리.
- Compose recomposition 수가 적어도 비싼 layout/draw가 있으면 느릴 수 있다. Lazy list key, stability, 이미지·데이터, 렌더/입력 비용의 실제 trace를 확인.
- rotation/window resize/foldable, keyboard/insets, back, permission denial/revocation, offline, process recreation, locale/large text/TalkBack, 앱 업데이트와 DB migration.
- [Macrobenchmark](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview): 앱 밖에서 startup/scroll 등 측정, build/compilation mode와 실제 device 조건 기록. Microbenchmark와 역할 구분.
## 4. 수락 과제
AN-01 오프라인 Compose 메모 앱: 회전·process 재생성·동일 요청/권한·복원. AN-02 실제 저사양/고주사율 장치의 목록과 입력, Perfetto/Macrobenchmark 전후. AN-03 build/ABI/권한·업데이트 migration. 예제의 순수 상태 모델 검증은 OS 재생성이나 실기기 결과 아님. 실제 앱/기기/접근성/배포가 없으면 NOT_RUN.
## 5. 원전
[Android architecture recommendations](https://developer.android.com/topic/architecture/recommendations), [Save UI state](https://developer.android.com/develop/ui/compose/state-saving), [SavedStateHandle](https://developer.android.com/topic/libraries/architecture/viewmodel/viewmodel-savedstate), [Macrobenchmark](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview). 공식 설명/검색 발췌 확인; 전체 샘플 빌드 및 버전별 검증 미실행. 권고는 앱 규모·제약에 맞춰 적용.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
