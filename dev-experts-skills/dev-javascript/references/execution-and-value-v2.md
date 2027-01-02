# JavaScript 실행 모델과 값 계약
2026-12-31 · 전문 판단
MDN [execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model), [microtasks](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide/In_depth) 검색 발췌 확인. 각 job run-to-completion; task와 microtask 구분. Node의 nextTick/타이머/IO 세부 순서는 host/version에 따름.
## 상태와 순서
await는 다음 코드가 재개될 때까지 제어권을 내준다. 시작 순서와 완료 순서가 다를 수 있으므로 최신 요청 revision과 취소 상태 확인. Promise.all의 첫 rejection은 나머지 작업을 자동 취소하지 않는다. 독립 작업 전체 결과 필요하면 allSettled를 고려; 동시 요청 수와 deadline 제한. AbortSignal은 이를 지원하는 작업에서 협력 취소, 외부 변경의 rollback 아님.
## 값
||은 0/false/빈 문자열도 대체, ??는 null/undefined만. === 기본, nullish 비교의 의도적 == null은 팀 규약/명시적 계약에 따름. Object.is는 NaN/-0 차이, Map/Set은 SameValueZero. shallow spread는 nested reference 공유. sort는 원본 변경, 정렬 comparator와 지원 버전 확인. Number는 safe integer 범위 확인, 금액은 정수 최소 단위/검증된 decimal.
## 검증
wave8 Node fixture에서 microtask/타이머의 제한된 순서, stale 결과 무시, nullish, 배열 alias를 검사. 브라우저 렌더·Node I/O 단계·대량 부하로 일반화 금지. 실제 event loop delay 및 heap 관측.

## v3: 비동기의 수명과 결과 소유권
Promise는 진행 중 작업의 결과를 나타내며 그 자체가 작업을 시작/중단하는 일반 취소 핸들이 아니다. Promise.all의 input 순서대로 결과가 배열화되는 것과 실제 완료 순서는 다르다. 첫 rejection을 보고하는 fail-fast는 sibling 실행 중단이 아니므로, 성공한 외부 쓰기나 늦은 응답을 되돌릴 수 없다. 전체 결과가 필요하면 allSettled, 실제 취소가 필요하면 작업이 지원하는 AbortSignal·정리·종료 관측 계약. race의 timeout도 loser 작업을 취소하지 않는다. 시작된 작업, queue/admission, 동시 실행 수, rate limit, 전체 deadline, 부분 성공 및 idempotency를 별도로 모델링한다. 반드시 순차여야 하는 의존 관계나 원격 순서 보장·낮은 부하 조건에서 순차 await는 좋은 선택이다.
single-flight는 동일 key에 진행 중 Promise를 공유하는 국소 조정이다. 동기 예외도 rejection으로 바꾸기 위해 Promise.resolve().then(build)를 먼저 만들고 cache에 삽입할 수 있다. 실패 entry가 계속 남으면 일시 오류 후 재시도를 차단하므로 계약에 따라 제거; 제거 시 현재 entry identity가 같은지 비교하여 늦은 완료가 교체 entry를 삭제하지 않게 한다. 성공 TTL/메모리·취소 호출자 수명·scope 및 key의 사용자/테넌트/요청 파라미터 분리는 별도. 프로세스 간 분산 작업/DB 정합성을 이 Map으로 보장하지 않는다.
## v3: 값과 경계
Number 정수 최소 단위는 모든 입력과 중간 결과가 safe integer 범위일 때 정확하다. Number.MAX_SAFE_INTEGER를 넘는 정수에서 값이 합쳐질 수 있다. BigInt는 소수 연산이 아니고 Number와 혼합 산술을 허용하지 않으며 JSON의 기본 직렬화 대상도 아니다. 원래 문자열에서 정수/decimal을 생성하고 단위/정밀도/반올림·범위 검사를 명시; 이미 Number로 손실된 ID를 뒤늦게 BigInt로 바꿔 복원할 수 없다. 음수·세금·비율·여러 통화의 반올림 시점을 도메인 정책으로 둔다. spread/toSorted는 바깥 구조의 복제이지 element의 깊은 불변이 아니다. Map key와 object property의 동등성·소유권 차이를 구분한다.
## 실제 검증
[javascript_contracts.mjs](../../../docs/refactoring-plan-v3/pilots/language-runtime-contracts/javascript_contracts.mjs) Node 22.16.0 실행 PASS: Promise.all reject 이후 sibling 완료, 동일 Promise의 공유 및 일시 실패 eviction 후 재시도, safe integer 초과 표현 충돌/BigInt. 실제 네트워크·AbortSignal·프로세스 간 coordination·메모리/부하 미실행. MDN Promise.all https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all 관련 본문 2027-01-01 확인; 기존 실행 모델/마이크로태스크 발췌와 실제 Node 표본은 범위가 다름.

## W7 정합성 교정
[MDN Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises): Promise.all의 aggregate rejection은 이미 시작한 sibling operation을 취소하지 않는다. 실제 deferred Promise fixture로 rejection 이후 sibling effect 완료를 확인. abort 요청도 서버 commit/외부 효과 철회를 보장하지 않음. 장기 작업은 durable intent/reconciliation을 구분. Node test만으로 여러 worker/외부 시스템 atomicity를 인증하지 않는다.
