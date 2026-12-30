# JavaScript 비동기 실패와 작업의 생명주기

MDN Promise.all(S08, 221–230행)은 결과의 입력 순서, 첫 rejection의 전파, 나머지 작업의 미취소를 설명한다. 실패 시 실제 작업도 끝났다고 가정하면 중복 실행과 stale write가 생긴다. Promise.all은 이미 만들어진 promise를 모으는 조합기이고 concurrency limiter가 아니다. allSettled는 모든 결과가 필요할 때 적합하지만 실패 결과를 업무 성공으로 판정하지 않는다.

## 구체적 설계
사용자 검색 A→B에서 B가 먼저 성공하고 A가 늦게 성공할 때 결과 적용 직전에 request generation이 현재인지 검증한다. AbortController는 지원하는 API에 취소를 전달할 수 있으나 서버의 commit이나 모든 callback을 되돌리지 않는다. subscription/timer의 소유권과 release, 장기 promise의 반복 등록을 고려. microtask가 연속 생성되면 task/paint가 지연될 수 있으며 browser와 Node host scheduling의 세부는 환경별로 확인.
금액 최소 단위도 Number.MAX_SAFE_INTEGER를 초과하면 정확성이 깨질 수 있다. BigInt의 JSON 변환/decimal 정책을 별도 설계. equality와 object identity, shallow copying, mutable alias를 구분.

## 검증
runtime_contracts.cjs에서 실제 Node Promise.all 실패 후 sibling 완료, 결과 순서, generation gating 및 안전한 정수의 한계를 검사. browser paint나 모든 이벤트 루프 단계, 외부 요청은 검증하지 않는다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
Node 22 실제 실행에서 Promise.all의 조기 실패 이후 별도 promise가 계속 실행되고 결과 순서는 입력 순서임을 확인했다. 기존 요청 상태 공유 반례·세대 guard도 실행했다. 브라우저 lifecycle과 실제 AbortSignal 전달은 별도다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
