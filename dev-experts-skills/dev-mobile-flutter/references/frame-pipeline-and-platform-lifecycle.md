# Flutter의 실제 프레임 비용과 플랫폼 상태
[Flutter DevTools Performance view](https://docs.flutter.dev/tools/devtools/performance)는 UI thread와 raster thread의 frame work를 구분하고 profile build에서 측정하도록 설명한다. 화면 재생률에 따른 예산은 60Hz 약 16.7ms, 120Hz 약 8.3ms이며 단순 build 시간만으로 frame miss를 판단하지 않는다.
| 현상 | 확인 | 선택 후보 |
|---|---|---|
| UI time 증가 | rebuild/layout, 동기 parsing, 큰 목록, allocations | lazy list, state scope, isolate/transfer 비용 비교 |
| raster time 증가 | 복잡한 clip/layer, 그림자/이미지/overdraw | cache, layer/asset 전략, visual regression |
| 첫 진입만 느림 | startup/load/decode/shader 등 cold path | 준비 작업·lazy load 비교 |
| 화면 재진입 누수 | controller/listener/stream/image cache | 생성/해제 소유권, repeat open/close |
const, memoization, repaint boundary는 목적과 비용이 있는 도구. 실제 trace에서 이득 확인. platform channel은 serialization·native 호출/스레드·취소/오류·lifecycle, OS 버전/권한/keyboard/rotation/back navigation/앱 복원 경계 검증. native SDK의 지원이 중요하면 Swift/Android 소규모 spike와 Flutter 연동 비용을 비교하며 특정 프레임워크를 강제하지 않는다. 검증은 profile/release 실제 기기·대표 규모 데이터·frame time/메모리/동작/화면, emulator/debug 결과 별도. Native 전체 플랫폼 기획은 apple/android-native 후보와 역할 분리.
