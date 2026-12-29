# 실행 순서와 자원 수명
## 값과 언어 계약
참조 동일성, coercion, Object.is/===, NaN/-0, nullish vs falsy, mutation 및 shallow copy를 구분. ==는 의도된 null/undefined 동시 검사 등 팀 계약에 맞는 제한적 선택일 수 있지만 모호한 coercion을 피한다. this는 일반 함수의 호출 방식에 의존하고 arrow는 lexical this. closure는 값 복사라는 뜻이 아니다. lexical binding과 작업 수명에 따라 stale state를 진단.
## 비동기
sync call stack, task, microtask, rendering opportunity, Node의 phase/nextTick을 구분. Promise callback은 현재 stack이 끝난 후 microtask로 실행된다. await가 자동 병렬 처리나 CPU offload를 보장하지 않는다. Promise.all은 결과를 묶지만 실패 시 다른 작업을 자동 취소하지 않는다. allSettled는 모든 결과가 필요한 독립 작업에 유용하나 필수 실패를 성공으로 바꾸지 않는다. AbortSignal은 협력적 취소 신호; 실제 작업 중단, 늦은 결과 적용, 외부 부수효과는 별도.
## 검증
순서가 역전된 두 요청, 오류/취소/cleanup, listener·timer 해제, microtask/작업 순서 및 long task. request generation과 signal을 구별. 실제 browser/Node의 버전별 timing을 측정한다. [MDN execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) 후속 전문 확인 대상. 공유 fixture는 Node에서 표준 Promise의 결과와 상태 적용 계약을 검사하며 브라우저 paint나 Node 모든 phase의 증거는 아님. 기존 JS에 TS 전환을 강제하지 말고 유지보수/빌드/경계의 비용을 판단.
