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
