# Python 비동기 작업 소유권과 HTTP deadline

Python 3.13 asyncio docs(S05, 274–275, 362–366행)는 TaskGroup의 일반 child failure 시 sibling 취소와 gather의 기본 실패 전파 차이를 설명한다. TaskGroup은 구조화된 작업 수명에 유용하지만 독립 작업의 일부 결과를 유지해야 할 때는 의도적인 다른 정책이 적합할 수 있다. CancelledError 처리 후 cleanup, 재전파, ExceptionGroup의 오류 분류를 확인. blocking thread offload의 await를 취소해도 실행 중인 함수가 실제로 중단된다고 단정하지 않는다.

HTTPX 공식 timeout 안내(S06, 54–58, 87–92행)는 기본 5초의 네트워크 비활동 제한과 connect/read/write/pool timeout을 명시한다. 이를 전체 요청 deadline과 혼동하지 않는다. requests와 HTTPX의 기본값을 동일하게 가정하지 않는다. 연결/읽기 제한, 전체 작업 시간 예산, retry와 취소, client lifetime을 별도로 설계.
가변 기본값, shallow copy, iterator 소진, 외부 입력 검증과 type hints의 차이를 유지. free-threaded build나 C extension의 GIL 동작은 실제 interpreter와 지원 조건을 확인.

## 검증
runtime_contracts.py는 event를 이용해 TaskGroup sibling cleanup을 확인하고 실제 HTTPX client의 기본 timeout 값을 검사한다. 외부 네트워크 요청·timeout 시간·CPU 처리량 측정이 아니다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
Python 3.13.5의 TaskGroup에서 하위 실패 관측 및 sibling 취소 후 finally 정리를 확인했다. 외부 작업/스레드 종료나 ASGI 운영 성능을 증명하지 않는다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
