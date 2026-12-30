# JavaScript 실행 모델과 값 계약
2026-12-31 · 전문 판단
MDN [execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model), [microtasks](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide/In_depth) 검색 발췌 확인. 각 job run-to-completion; task와 microtask 구분. Node의 nextTick/타이머/IO 세부 순서는 host/version에 따름.
## 상태와 순서
await는 다음 코드가 재개될 때까지 제어권을 내준다. 시작 순서와 완료 순서가 다를 수 있으므로 최신 요청 revision과 취소 상태 확인. Promise.all의 첫 rejection은 나머지 작업을 자동 취소하지 않는다. 독립 작업 전체 결과 필요하면 allSettled를 고려; 동시 요청 수와 deadline 제한. AbortSignal은 이를 지원하는 작업에서 협력 취소, 외부 변경의 rollback 아님.
## 값
||은 0/false/빈 문자열도 대체, ??는 null/undefined만. === 기본, nullish 비교의 의도적 == null은 팀 규약/명시적 계약에 따름. Object.is는 NaN/-0 차이, Map/Set은 SameValueZero. shallow spread는 nested reference 공유. sort는 원본 변경, 정렬 comparator와 지원 버전 확인. Number는 safe integer 범위 확인, 금액은 정수 최소 단위/검증된 decimal.
## 검증
wave8 Node fixture에서 microtask/타이머의 제한된 순서, stale 결과 무시, nullish, 배열 alias를 검사. 브라우저 렌더·Node I/O 단계·대량 부하로 일반화 금지. 실제 event loop delay 및 heap 관측.
