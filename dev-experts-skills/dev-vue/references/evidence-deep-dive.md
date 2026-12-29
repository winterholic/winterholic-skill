# Vue: watcher의 수명, 반응성 및 사용자 동작

Vue Watchers 공식 문서(S08,455–457,494–525,528–534행)는 Vue3.5+ onWatcherCleanup의 동기 등록 조건과 callback 인자로 받은 onCleanup의 차이, DOM update와 watcher flush 시점을 설명한다.

## 설계 판단
검색 A→B에서 이전 watcher의 cleanup이 네트워크 취소를 전달해도 A의 결과가 늦게 도착할 수 있다. 실제 상태 적용 직전에 request generation과 owner를 검증. onWatcherCleanup은 await 이후 호출하지 않으며 설치 버전이 지원하는지 확인. onCleanup 인자 역시 적시에 등록하여 stale work가 발생하지 않게 한다. DOM 측정이 필요하면 flush:'post'/nextTick을 실제 목적에 맞게 쓰고 모든 외부 I/O/paint 완료를 가정하지 않는다. sync watcher는 batching이 없어 대량 변형에서 비용 증가 가능.
computed는 일반적인 순수 파생 상태에 적합. asynchronous job, 외부 resource, state transition은 별도 책임이 필요. reactive proxy·shallowRef·markRaw의 선택은 외부 엔진의 state ownership과 실제 업데이트 요구를 따른다. Options API 기존 프로젝트에 Composition을 강제하지 않는다.
목록 편집은 stable identity와 DOM state를 보존하는지 중간 삭제/reorder로 확인. index key가 고정된 단순 목록에서 항상 오류라는 뜻은 아니다. KeepAlive activation과 unmount를 구분하고 SSR request state를 공유하지 않는다.

## 실물
request-contracts.cjs의 generation guard는 일반 Node 논리 모델이다. Vue watcher, cleanup 등록, scheduler, 실제 DOM/SSR 실행 NOT_RUN. 실제 Vue runtime에서 변경→정리→재실행, 늦은 결과, unmount 및 post flush를 검증한다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
