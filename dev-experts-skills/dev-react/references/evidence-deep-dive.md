# React Effect의 계약과 외부 엔진 소유권

React useEffect reference(S10, 73, 84, 128–145행)는 dependency 변경 시 이전 cleanup 후 새 setup, unmount cleanup, Strict Mode의 개발용 추가 cycle을 설명한다. effect를 컴포넌트 mount 이벤트로만 이해하지 않고 외부 구독의 한 주기로 이해한다.

## 실제 구현의 판단
파생값을 effect에서 다시 state에 쓰면 추가 commit과 일시적 불일치가 생길 수 있다. 사용자 이벤트는 event handler, 외부 시스템 동기화는 effect, 화면에 필요 없는 mutable handle은 ref 또는 외부 owner로 선택. 프레임마다 변하는 3D 위치는 engine이 소유하고 React에는 실제 UI에 필요한 변화만 전달하는 구조를 비교. 반대로 실시간 숫자가 필수인 UI에 갱신을 무조건 차단하지 않는다.
setup은 등록한 listener/timer/worker/resource를 정확히 해제하고, 공유 resource는 소유권 계약에 따라 마지막 사용자가 해제한다. 비동기 결과가 cleanup 이후 도착하는 경우 generation/cancel로 차단. effect의 dependency를 억지로 줄이지 말고 값의 책임과 수명을 정리. useLayoutEffect는 paint 전 측정이 정말 필요한 경우에 한해 비용을 비교한다.

## 검증
Node fixture의 subscribe/unsubscribe 및 stale result는 추상적 수명 모델이다. React runtime/StrictMode 실제 mount, hydration, Profiler 및 GPU frame time은 NOT_RUN. 실제 앱에서는 mount→change→unmount→remount와 동일한 UX를 확인한다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
