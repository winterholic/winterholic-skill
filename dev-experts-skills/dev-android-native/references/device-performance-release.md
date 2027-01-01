# 장치 성능·테스트·배포 계약
Android Macrobenchmark https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview (2026-12-31 검색 발췌 확인): production에 가까운 profileable, non-debuggable build를 대상으로 측정. debug build, emulator, release-like build를 서로 혼용하지 않는다. startup(cold/warm/hot)·scroll/frame timing·ANR·memory·battery/thermal을 실제 장치와 trace로 판단한다. Baseline Profile 도입 전후 동일 조건의 startup/jank 및 기능 결과 확인.
| 증상 | 증거 | 조치 가설 |
|---|---|---|
| 느린 시작 | startup trace, main-thread IO/initializers | 지연 초기화/IO 경계 |
| jank | frame timeline, recomposition/layout/image decode | 데이터 크기/안정성·decode/렌더 조정 |
| ANR | stack/log/trace와 재현 조건 | blocked main, lock/IO 원인 분리 |
| 재개 시 값 손실 | lifecycle·saved state·DB log | 적절한 소유권과 복구 |
## 매트릭스
Gradle/AGP/Kotlin/Compose compiler/runtime compatibility, build type, min/target/compile SDK, ABI, 장치 모델/OS/locale, 권한, 네트워크, configuration/process death/upgrade. 권한/manifest/signing/R8/AAB와 Play 정책·데이터 안전 관련 요구는 해당 버전 공식 자료 확인. 실제 앱을 운영에 배포하지 않고 test artifact만 검증. 키·실사용 데이터 금지.
AN-01 오프라인 목록/검색/상세 및 상태 복구, AN-02 Macrobenchmark/Perfetto 전후, AN-03 동기화·권한/네트워크·앱 재시작·migration. 기기 없는 경우 runtime/열/배터리/접근성 미검증 명시.

## v3: 성능과 실제 장치의 비용
startup cold/warm/hot, time to initial display와 실제 상호작용/콘텐츠 준비, 데이터 로딩 및 first model inference를 분리. 평균 frame time이 빠르더라도 refresh rate별 frame deadline과 jank tail, 입력 지연·ANR/메모리 pressure, GC/native allocation/graphics 및 모델의 shared buffer를 관찰. recomposition을 줄여도 layout/draw/decode/IO가 병목이면 개선되지 않을 수 있다. Baseline Profile은 ART 최적화와 startup/runtime의 일부를 개선하는 후보이며 모델 load/accelerator compile 비용 전부를 줄이는 것이 아님. Macrobenchmark의 target profileable non-debuggable build 및 실제 기기 조건을 맞추고 baseline profile/compilation mode, 반복, app version, thermal/charging, data/cache 상태를 기록. emulator와 desktop JVM 수치는 모바일 performance 인증 아님.
native 모델에는 ABI/API level, JNI/FFI ownership, loader 및 runtime의 실제 op/delegate coverage·fallback, shape/quant/batch/context, CPU threads, graphics/ML accelerator contention 확인. 모델 다운로드의 공간·검증·활성화 및 이전 버전 복구, memory pressure/앱 전환/작업 취소 후 native resource 종료, 권한·foreground service/notification 정책 및 지원 OS에 따른 제한을 실제 장치에서 시험. 사용자의 동의 없는 원격 inference fallback 금지. 앱 측의 UI 반응성과 실제 모델 품질/속도를 분리 기록.
## release-like 검증
AAB/APK의 ABI split·native library/model 포함 및 실제 설치, min/target/compile SDK 차이, 16KB page size 등 실제 지원 요구(현재 공식 정책 별도 확인), R8/resource shrink의 reflection/JNI·serialization 영향, release signing/test track 및 versioned DB/model migration. debug-only 설정과 테스트용 network endpoints가 release에 포함되지 않는지 확인. 실제 Play 배포나 정책 적합을 선언하지 않는다. [W3-E 개발용 실물](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md)의 JVM 실행은 app lifecycle/Android build/Perfetto/Macrobenchmark/실기기 성능에 해당하지 않음.
