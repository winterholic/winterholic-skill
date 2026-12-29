# 실행 모델과 작업 소유권
## 데이터와 경계
iterator/generator는 지연 평가/일회 소비 가능, list는 반복/인덱스 접근 비용과 메모리. mutable default, shallow/deep copy, dataclass frozen의 얕은 불변성을 구분. type hints 자체는 runtime validation이 아니다. 외부 입력은 파서/검증으로 실제 타입·의미 확인. context manager/ExitStack은 획득/반납의 대칭을 보존; 실패/partial acquisition도 고려.
## 실행 선택
CPU-bound Python bytecode, blocking I/O, async-compatible I/O, native extension/GIL release, process IPC/serialization을 구분. GIL의 실제 의미는 interpreter/build/version별로 확인; free-threaded build/extension 호환을 일반 CPython의 성능과 동일시하지 않는다. async 함수 안 blocking call은 event loop를 막을 수 있다. thread offload 취소가 이미 실행 중인 blocking call의 중지를 보장하지 않는다.
[asyncio TaskGroup](https://docs.python.org/3.12/library/asyncio-task.html): 자식의 non-cancellation failure와 sibling cancellation/종료 대기, ExceptionGroup. gather와 다른 실패 계약. CancelledError는 cleanup 후 일반적으로 전파. bounded concurrency·deadline·queue·task owner 및 자원 정리. timeout과 remote side effect를 구분.
## 실물
TaskGroup에서 child failure→다른 task cleanup, finally 완료 및 exception 관측을 deterministic event로 테스트. 실제 interpreter/version 기록. network/CPU 성능이나 모든 cancellation race는 별도. 표준 라이브러리 우선은 유지보수/품질 후보이지 적합한 검증된 라이브러리 배제 원칙 아님.
