# Flutter: 프레임 예산과 상태 수명
2026-12-31 · 전문 판단
공식 [performance](https://docs.flutter.dev/perf/best-practices), [isolates](https://docs.flutter.dev/perf/isolates) 검색 발췌 확인. isolate 시작·데이터 이동 비용, UI 작업은 main isolate.
## 모델
Widget은 구성, Element는 트리 정체성, RenderObject는 layout/paint. key는 상태 보존/이동 목적에 맞게 선택; GlobalKey 남용 금지. build 호출 자체와 실제 layout/paint/raster 비용 구분. 상태 소유권은 화면·업무·프로세스 복원 범위로 결정. controller/subscription/timer는 소유자가 dispose, async 후 mounted와 최신 요청 여부 확인.
## 성능
60Hz 16.67ms, 120Hz 8.33ms는 프레임 간격이며 모든 작업에 별도로 주어진 시간이 아니다. UI/raster thread timeline, intrinsic layout·saveLayer/opacity·image decode·shader/메모리. const와 좁은 rebuild는 후보일 뿐 profile 결과로 확인. 큰 목록 lazy builder와 유지할 상태/scroll 위치. CPU parsing은 isolate 후보, 작은 데이터는 이동 비용이 더 클 수 있음. web compute 동작은 native와 차이 확인.
## 검증
profile/release에서 실기기·대표 데이터·회전/키보드/접근성·background/process death·복원·오류. widget test와 실제 integration/장치 profile 구분. Flutter/Dart/실기기 미실행.
