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
