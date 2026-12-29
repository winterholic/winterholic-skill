# ASGI와 의존성 수명
## 실행과 용량
async def handler는 async-compatible I/O를 기다릴 때 유용; sync def route/dependency의 thread pool 처리와 직접 호출한 sync helper의 실행을 혼동하지 않는다. blocking I/O/CPU 작업의 pool 및 concurrency budget, worker별 process state/connection pool·model memory. worker 증가는 DB/메모리 비용과 연결. lifespan은 app instance/process의 초기화·종료 계약이고 요청별 DB transaction과 구분한다. [FastAPI lifespan](https://fastapi.tiangolo.com/advanced/lifespan/).
## 의존성과 응답
yield dependency의 cleanup 시점은 실제 FastAPI version/scope 및 streaming response에 따라 확인. session을 generator/background task로 넘길 때 요청 종료 후 수명을 검증. background task는 내구성 있는 작업 큐가 아니다. client disconnect, partial stream, timeout/commit, exception handler 및 resource cleanup. response model의 필터링/직렬화 범위와 직접 Response 반환·파일/stream의 별도 계약. Pydantic validation/coercion과 domain invariant/authorization를 분리. 요청 모델의 optional/default/null semantics, 실제 응답 contract.
## 검증
실제 ASGI app test client/lifespan, request dependency override, invalid/missing/null·응답 필드, 실패 rollback/cleanup, stream 중 종료, concurrency/worker. 순수 Python task 검사는 ASGI integration과 별개. 현재 버전별 yield semantics 전문 확인 및 실제 FastAPI 실행 전 해당 항목 NOT_RUN.
