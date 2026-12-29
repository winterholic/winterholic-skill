# Flutter: isolate, 프레임 단계 및 플랫폼별 성능

Flutter 공식 Concurrency and isolates(S09,33–41,148–152행)는 main isolate의 연산 지연과 helper isolate, 웹 compute의 main-thread 실행 차이를 설명한다. 모바일에서 동작하는 offload를 웹 성능 개선으로 그대로 주장하지 않는다.

## 원인을 분리한다
동일 60Hz 약 16.7ms/120Hz 약 8.3ms의 frame interval이라도 UI build/layout과 raster, asset decode/upload, 플랫폼 callback의 지연을 따로 본다. frame pipeline에서 단계가 겹칠 수 있으므로 시간을 단순 합산해 frame drop을 확정하지 않는다.
- 큰 JSON 처리: async I/O 뒤 synchronous parse가 UI isolate를 오래 점유하는지 확인. native에서 compute/Isolate.run을 선택할 때 spawn/전달/복사 비용과 task 크기, 장시간 worker의 종료를 비교. 웹은 분할 연산/worker 등 지원 환경을 별도로 조사.
- 목록: lazy builder, stable key, extent, image decode 크기 및 스크롤 위치를 비교. 원본 decode가 필요한 확대/편집은 목적에 맞게 허용하고 메모리 예산을 측정.
- state: widget lifetime와 controller/stream/animation owner, await 이후 mounted 확인 및 이전 결과 차단. 단순 mounted 검사만으로 외부 자원 해제가 보장되지 않는다.
- platform plugin: background isolate 지원과 native callback·OS permission·lifecycle은 플러그인 버전과 실제 기기에서 검증한다.

## 실물 검증 계획
동일 fixture의 작은/큰 payload를 main과 helper에서 비교해 UI/raster frame time, end-to-end 시간, memory·복구를 측정. web/native 분리, profile/release와 실제 기기 사용. Dart/Flutter SDK 없음: 실행 NOT_RUN. 계산 예산은 설계 참고치이지 실측 아님.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
