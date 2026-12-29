# React Native 네이티브 경계와 프레임 진단
## 선택 조건
Expo managed/development build와 직접 네이티브 프로젝트의 빌드/설정/확장/배포 차이는 현재 SDK·라이브러리·native module/entitlement 요구에 따라 검토. 단순 JS 기능은 기존 스택을 유지할 수 있고, 모델 runtime/Metal 등 native 기능은 native module 또는 전용 앱의 작은 spike에서 확인. 런타임·architecture·OS·장치·build mode 고정. 최신 지원 상태는 [React Native 공식 docs](https://reactnative.dev/docs/performance) 및 Expo 공식 문서에서 실제 버전 확인(이번에는 RN 원전 전문 미열람).
## 병목의 분리
JS thread에서 무거운 데이터 변환/상태 갱신, UI thread의 layout/animation/gesture, native module·render/GPU 및 I/O를 분리. 목록 virtualize는 item height·measurement/recycling, scroll position/focus·빈/로딩·실제 내용 보존과 비교. animation이 JS stall에서 영향을 받는지 실제 device에서 측정. 렌더 횟수/JS FPS 하나로 사용자 체감이나 전체 GPU frame을 판정하지 않는다.
## 플랫폼 상태
keyboard safe area/insets, accessibility, background/resume/permission denial, rotation/멀티윈도우, app process death·state restore, 네이티브 요청 취소와 오래된 응답. 개발 모드에서 잘 되는 것과 release artifact의 실제 기기 동작은 구분. JS/native resource 소유권·이벤트 unsubscribe 및 장면 전환 반복, 앱 업데이트/실제 native compatibility. 동일 기능·데이터·기기에서 startup, scroll/jank, p95 interaction, memory/thermal 및 기능/미감 회귀를 비교. 사용자 데이터·권한과 배포 승인 유지.
