# Flutter: 프레임 예산과 상태 수명
2026-12-31 · 전문 판단
공식 [performance](https://docs.flutter.dev/perf/best-practices), [isolates](https://docs.flutter.dev/perf/isolates) 검색 발췌 확인. isolate 시작·데이터 이동 비용, UI 작업은 main isolate.
## 모델
Widget은 구성, Element는 트리 정체성, RenderObject는 layout/paint. key는 상태 보존/이동 목적에 맞게 선택; GlobalKey 남용 금지. build 호출 자체와 실제 layout/paint/raster 비용 구분. 상태 소유권은 화면·업무·프로세스 복원 범위로 결정. controller/subscription/timer는 소유자가 dispose, async 후 mounted와 최신 요청 여부 확인.
## 성능
60Hz 16.67ms, 120Hz 8.33ms는 프레임 간격이며 모든 작업에 별도로 주어진 시간이 아니다. UI/raster thread timeline, intrinsic layout·saveLayer/opacity·image decode·shader/메모리. const와 좁은 rebuild는 후보일 뿐 profile 결과로 확인. 큰 목록 lazy builder와 유지할 상태/scroll 위치. CPU parsing은 isolate 후보, 작은 데이터는 이동 비용이 더 클 수 있음. web compute 동작은 native와 차이 확인.
## 검증
profile/release에서 실기기·대표 데이터·회전/키보드/접근성·background/process death·복원·오류. widget test와 실제 integration/장치 profile 구분. Flutter/Dart/실기기 미실행.

## v3 판단 — 프레임과 상태 identity
[Flutter concurrency and isolates](https://docs.flutter.dev/perf/isolates). Widget rebuild, Element 재사용, RenderObject layout/paint는 서로 다른 비용이다. setState 횟수만으로 렌더 병목을 단정하지 말고 profile mode에서 UI/raster frame, image decode, shader, layout/paint 구간을 분리한다. 60Hz는 약 16.7ms, 120Hz는 약 8.3ms의 프레임 간격이며 작업의 실제 deadline을 확인한다.
같은 타입의 stateful row를 재정렬하면 stable Key가 없을 때 위치 기반 상태가 다른 행으로 갈 수 있다. business ID로 local identity를 정하고 전체 GlobalKey 도입은 피한다. controller를 외부에서 받으면 dispose 책임과 didUpdateWidget에서 교체된 구독 정리를 정의한다. context.mounted는 사용 가능성만 검사하므로 같은 화면 안에서 늦은 요청 결과가 새 의도를 덮는 문제에는 generation/cancel 정책이 별도로 필요.
작은 계산은 isolate 시작/전송 비용이 더 클 수 있다. native 반복 heavy work는 장수 isolate/메시지 계약을 검토하고 Flutter web은 별도 worker·서버·chunking 등 실제 플랫폼 대안을 검토. 실제 Flutter/device/profile NOT_RUN.
