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
