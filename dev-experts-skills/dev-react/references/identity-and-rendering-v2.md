# React: 상태의 소유권과 렌더 비용
2026-12-31 · 전문 판단
공식 [Preserving and Resetting State](https://react.dev/learn/preserving-and-resetting-state), [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect) 검색 발췌 확인.
## 상태
컴포넌트 타입·트리 위치·key가 상태 보존을 결정한다. 편집 가능한 행은 안정적인 업무 ID를 key로; 배열 위치가 바뀌면 index key는 입력 상태를 다른 행에 연결할 수 있다. key 변경은 의도적 초기화에 사용. selection은 객체 복제 대신 ID와 현재 데이터에서 계산하되 삭제된 ID의 의미를 정한다. 서버 데이터와 수정 중 draft는 다른 상태이며 무조건 동기화하지 않는다.
## 실행
render는 순수 계산, commit 이후 실제 DOM/외부 동기화. 이벤트로 생긴 작업은 handler, 외부 구독/연결은 Effect 및 cleanup. 개발 StrictMode의 추가 setup/cleanup과 운영 실행 구분. 요청의 오래된 결과를 AbortSignal 및 revision/ignore로 차단; 취소가 외부 변경 rollback은 아니다. 의존성을 억지로 제거하지 말고 책임/반응 범위 재설계.
## 성능
상태 위치는 의미와 공유 범위로 결정; 작은 state가 항상 최하위는 아니다. memo/useMemo/useCallback은 비교 비용·참조 안정성·compiler 설정 확인. transition/deferred value는 우선순위 조절이지 계산량 절감이 아님. Profiler의 commit/렌더, browser layout/paint/long task, 네트워크를 구분. 리스트 가상화는 focus/스크롤/접근성·동적 높이와 함께 검증.
## 검증
행 삭제/정렬 후 입력 ID 유지, 요청 역전, unmount cleanup, hydration, 키보드. 실제 React 앱/프로파일 및 compiler 모드 검증은 별도; 브라우저 순수 DOM 예제를 React 테스트로 세지 않는다.

## v3: 렌더의 identity와 소유권
React의 state는 JSX 객체에 저장되는 것이 아니라 tree 위치·component type·sibling key에 연결된다. key는 전역 ID가 아니며 동일 parent의 형제에서 안정적이어야 한다. 타입이 바뀌거나 다른 부모 아래로 옮기면 같은 key라도 state가 유지되지 않을 수 있다. 컴포넌트 정의를 다른 컴포넌트의 render 내부에 두면 매 render 새 타입이 되어 subtree가 초기화될 수 있다. 불변 정적 리스트의 index는 문제가 없을 수 있지만 편집 가능한 행에서 재정렬/삽입/삭제하면 다른 업무 대상의 state가 연결될 수 있다. state reset, focus, draft 손실이 의도인지 확인. 업무 ID와 UI instance identity를 구분한다(같은 상품의 서로 다른 편집 세션 등).
render는 순수 계산이며 commit되지 않을 수도 있다. render 중 외부 쓰기/자원 획득을 피하고 이벤트의 원인과 상태 동기화의 원인을 구별. Effect의 setup/cleanup은 dependency 변경·unmount 및 개발 검증에서 반복될 수 있다. 현대 StrictMode는 render purity, Effect 및 callback ref cleanup을 개발에서 추가로 검사; root가 아닌 일부 트리에서 최초 mount Effect의 추가 실행을 생략하는 예외가 있다. useMemo는 성능 최적화로서 외부 자원 lifetime 또는 정확성 보장이 아님. Compiler 유무와 실제 render/commit 비용, browser paint, network를 분리.
## v3: 외부 엔진과 React 연결
per-frame simulation/renderer와 React의 화면 의미 상태는 서로 다른 주기. 게임의 위치·velocity는 엔진의 authoritative state에 두고 React는 명령 입력과 필요한 snapshot만 구독하는 구조를 비교. ref를 화면의 authoritative state 대신 쓰면 렌더 갱신이 발생하지 않음. useSyncExternalStore는 subscribe의 unsubscribe 및 getSnapshot의 안정된 identity/immutable snapshot 계약이 필요. 변화 없이 새 object를 매번 반환하지 않는다. SSR/hydration을 지원할 때 getServerSnapshot이 초기 client snapshot과 일치해야 한다. 외부 store가 Transition 중 변경되면 React가 snapshot을 재확인하고 blocking update로 재시도할 수 있으므로 Transition이 외부 store의 모든 변경을 저우선으로 만드는 것은 아님. 엔진 리소스 생성/해제는 mount/unmount와 context loss, shared ownership을 함께 본다.
## 실제 반례와 검증 범위
[W3-D 실물](../../../docs/refactoring-plan-v3/pilots/frontend-world-contracts/README.md): 실제 Chromium의 React 16.0.0 class state에서 a:1 클릭 후 [a,b]→[b,a]. 안정 key는 a:1을 보존, index key는 a:0이 되어 상태 identity가 위치에 붙는 반례. 이 runtime에는 hooks가 없으므로 현대 StrictMode Effect/useSyncExternalStore, concurrent rendering, hydration, Compiler/Profiler는 실행하지 않았다. 별도 JS World를 React로 렌더링했다는 뜻도 아님.
원전 2027-01-01: https://react.dev/learn/preserving-and-resetting-state, https://react.dev/reference/react/StrictMode, https://react.dev/reference/react/useSyncExternalStore 관련 본문 직접 확인(페이지 React 19.3 표시). 기존 역사적 원전 전체와 최신 runtime은 별도 검증.

## W7 정합성 교정
[React StrictMode](https://react.dev/reference/react/StrictMode) 공식 문서: 개발 중 추가 render 및 effect setup/cleanup 검사; root 아닌 subtree에만 StrictMode가 적용된 경우 초기 mount effect의 추가 실행이 다를 수 있다. production remount/dependency 변화에서도 setup은 반복 가능. 사용자 이벤트 핸들러 자체는 업무 exactly-once 계약이 아니므로 결제/제출 재시도는 서버 멱등 처리와 분리. React runtime 이번 pass 미실행.
