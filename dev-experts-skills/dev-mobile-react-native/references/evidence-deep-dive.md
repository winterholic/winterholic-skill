# React Native: JS/UI 경계와 실제 기기 비용

React Native Performance Overview(S10,63–80행)는 JS thread의 작업과 native main thread의 UI 처리를 구분하고 release build에서 측정하라고 설명한다. 최신 문서의 표현을 사용 중인 RN/Expo version의 보장으로 간주하지 않는다.

## 선택
예: 스크롤은 계속 움직이지만 버튼 피드백이 늦다면 JS thread stall 또는 callback 지연을 조사한다. 반대로 JS가 한가해도 UI layout/animation/image/GPU에서 jank가 발생할 수 있다. JS FPS만으로 전체 렌더링을 합격시키지 않는다. 실제 작업에 따라 native animation/gesture, state 범위, 데이터 변환과 cache, virtualized list를 비교.
- native module은 설치된 RN architecture/OS/API 및 Expo development build 지원을 검증한다. JSI가 존재한다고 data copy/thread crossing/serialization 비용이 모두 없어지거나 함수가 thread-safe해지는 것은 아니다.
- 목록 최적화: item 측정과 실제 높이가 맞을 때만 getItemLayout의 이점, window 크기와 memory·blank area·접근성·입력 상태를 비교. 컨텐츠 삭제로 속도만 개선하지 않는다.
- 모델 런타임/영상/그래픽 등 장시간 native 작업: JS 요청과 native worker의 취소, 결과 generation, ownership 및 background/foreground 종료, 기기별 열·메모리를 검증한다.
- native SDK, 배포·업그레이드 제약이 큰 경우 Expo/RN/별도 native 구현을 실제 spike로 비교한다. 2018년 사례를 지금의 절대적 결론으로 옮기지 않는다.

## 검증 계획
동일 iOS/Android 실기기에서 release artifact, cold/warm, scroll/interaction, JS/UI trace, memory, native module 실패, background 복귀/권한을 비교. RN/Expo native build와 device가 없어 NOT_RUN. 일반 Node의 stale-response 모델은 native thread 검증이 아니다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
