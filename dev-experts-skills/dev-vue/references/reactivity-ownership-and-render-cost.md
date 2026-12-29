# 반응성 소유권과 렌더 비용
ref/reactive와 proxy identity·원본 객체, destructuring의 추적 여부(일부 compiler transform/버전 예외), shallowRef/markRaw의 외부 엔진 연동, computed의 순수 파생/캐시와 watch의 부수효과를 분리. [Vue 반응성 기본](https://ko.vuejs.org/guide/essentials/reactivity-fundamentals). props 변경 책임과 emit/model, store vs local state; Options API도 유지보수 가능한 기존 선택. template/compiler version별 ref unwrapping의 예외.
## 작업 수명
watch cleanup과 request generation, scheduler flush 시점과 nextTick의 DOM 갱신 계약. nextTick이 모든 외부 I/O/paint를 보장하지 않는다. watcher async 구간에서 dependency tracking 및 cleanup 등록 타이밍은 API별 확인. keyed list의 identity, component mount/unmount, KeepAlive activate/deactivate 및 외부 자원. SSR/hydration의 시간/랜덤/브라우저 API 및 request-specific state.
## 검증
실제 Vue test에서 prop 변화·list reorder·computed·watch cleanup·stale response, component 생명주기/SSR, scroll 및 큰 데이터. render/recompute 횟수와 사용자 비용을 구분. Vue runtime 미실행이면 순수 JS async 테스트를 Vue 보장으로 쓰지 않는다.
