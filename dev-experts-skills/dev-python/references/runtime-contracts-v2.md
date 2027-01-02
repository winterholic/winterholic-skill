# Python의 실행과 자원 계약
2026-12-31 · 전문 판단 · Python 3.11+ TaskGroup; 실제 interpreter/build 확인
[asyncio tasks](https://docs.python.org/3/library/asyncio-task.html) 공식 발췌 확인. TaskGroup은 자식 실패 시 다른 자식 취소와 종료 대기를 제공한다. CancelledError를 삼키면 structured concurrency가 깨질 수 있다. 취소는 협력적이며 이미 외부에 발생한 side effect를 되돌리지 않는다.
## 값과 소유
이름은 객체의 참조. 기본 인수는 정의 시 평가; mutable default는 호출 간 공유. 얕은 복사는 중첩 객체를 공유한다. dataclass frozen도 깊은 불변이 아니다. 의도한 공유와 우발적 aliasing을 구별. iterator/generator는 소비 후 재사용을 보장하지 않는다. context manager로 파일·연결·트랜잭션의 해제 책임을 명확히.
## 실행 모델
I/O 병렬 대기는 async 또는 bounded threads, CPU 작업은 interpreter/build/확장 모듈의 GIL·프로세스·직렬화 비용을 실측. free-threaded build를 기본 가정하지 않는다. async 함수 안의 동기 I/O는 이벤트 루프를 막는다. to_thread의 await 취소가 실행 중인 thread를 중단시키지는 않는다. queue maxsize·timeout·cleanup·실패 전파를 설계. TaskGroup/timeout은 Python 3.11+; 지원 버전 확인.
## 경계
타입 힌트는 실행 중 검증이 아니다. 외부 JSON/파일은 형태·값·단위를 검증하고 내부 타입을 생성. 예외를 처리할 수 있는 경계에서 구체적으로 잡고 원인을 보존. 의도된 None/0/빈 문자열을 truthiness 하나로 합치지 않는다.
## 재현
wave8 Python fixture는 실제 asyncio sibling 취소 및 cleanup, aliasing, 단일 소비 iterator를 확인한다. 서비스 부하·프로세스·free-threaded·외부 I/O 통합은 별도 측정. 벤치마크는 interpreter/version, dataset, warmup·반복·메모리 포함.

## v3: 객체·시간의 의미
frozen dataclass는 field assignment를 제어할 뿐 mutable list 등의 내부 변경은 막지 않음. snapshot이면 immutable 요소/tuple 등과 defensive copy를 조합하고 공유 소유권/갱신 계약을 명시. hash/equality를 사용할 때 구성요소가 hashable이고 안정적인지 별도 확인. deepcopy도 external resource/identity/순환 및 비용에 따라 적합성이 다름.
aware datetime이라고 모든 비교가 동일 instant 기준은 아니다. 동일 tzinfo 객체의 반복된 현지 시각(fold 0/1)은 비교에서 fold가 무시될 수 있다. 2024-11-03 America/New_York 01:30의 두 fold는 Python fixture에서 a == b, timestamp 차이 3600s. 사건의 고유성·정렬·elapsed 계산은 UTC instant로 정규화하고, 현지 예약/달력의 규칙에는 zone ID, 현지 날짜·시각, DST 중복/없는 시각에 대한 정책을 보존. timedelta wall-time vs elapsed time, monotonic clock 기반 timeout 및 벽시계 변경을 구분. naive 값을 임의 UTC로 replace하지 않는다(변환과 재라벨은 다름).
## v3: 구조화 동시성과 취소의 실제 경계
TaskGroup은 첫 non-CancelledError 실패에서 sibling을 취소하고 종료를 기다려 non-cancellation exceptions를 ExceptionGroup 등으로 전파. 취소를 일반 Exception과 동일시하지 않고 finally cleanup. 외부 side effect는 이미 발생했을 수 있으며 작업의 재시도·중복 방지·결과 확인을 별도로 설계. gather의 기본 첫 오류 전파와 sibling 자동 취소 여부는 TaskGroup과 다르다. to_thread가 실행 중인 thread의 동기 함수는 await task 취소만으로 멈추지 않는다; 실제 중단은 cooperative signal, 작업 timeout, 안전한 프로세스/라이브러리 계약 등으로 설계. thread가 계속 자원을 잡고 있다면 await 쪽 취소 시 permit을 먼저 돌려줘 실제 제한을 위반할 수 있음. 자원을 실제 사용하는 측의 lifecycle에서 release하도록 설계. 
HTTPX 기본 5초 network inactivity timeout은 전체 request deadline과 같지 않다. connect/read chunk/write/pool acquire timeout을 구분. requests의 기본 무제한 대기는 별개. timeout/취소/실패가 외부 결과의 미확정일 수 있음을 상태·idempotency 계약에 반영. 큐·작업자 수와 in-flight 제한, admission, deadline/예산을 함께 결정.
CPython 3.13 free-threaded는 experimental, 3.14에서는 supported build option(기본 build와 동일하다는 의미 아님). 실제 build/GIL runtime 상태·확장 모듈의 GIL 재활성화 및 thread-safety를 확인. GIL을 공유 상태의 논리적 원자성 보증으로 삼지 않는다. CPU 작업의 process/thread 선택은 확장 모듈이 GIL을 놓는지, 프로세스 직렬화 및 메모리·시작 비용에 따라 측정.
## 실제 재현
[python_contracts.py](../../../docs/refactoring-plan-v3/pilots/language-runtime-contracts/python_contracts.py): frozen list alias, DST fold, sibling 실패 후 cleanup, to_thread의 await 취소 후 worker 생존과 명시 release를 실제 Python 3.13.5에서 확인. 외부 HTTP 호출/실제 I/O load/free-threaded 미실행. 원전: https://docs.python.org/3.13/library/asyncio-task.html (TaskGroup/cancellation 관련 본문), https://www.python-httpx.org/advanced/timeouts/ (기본과 네 timeout 관련 본문), https://docs.python.org/3.13/library/datetime.html (fold 비교 관련 발췌), https://docs.python.org/3.14/whatsnew/3.14.html (free-threading 지원 관련 발췌) 2027-01-01 확인. 전체 문서/모든 버전 적합성 미확인.

## W7 정합성 교정
[asyncio task 공식 문서](https://docs.python.org/3.14/library/asyncio-task.html#asyncio.to_thread): to_thread는 블로킹 I/O에 적합하고 GIL 활성 CPython에서 순수 Python CPU 병렬화의 일반 해법이 아니다. GIL 해제 native extension/free-threaded build는 별도 측정. 이미 시작한 thread 함수는 await 취소 후에도 실행될 수 있음(실제 thread event 기반 로컬 테스트). 외부 효과는 deadline/협력 취소/멱등 처리/receipt 확인으로 관리.
