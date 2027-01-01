# FastAPI의 요청·응답·자원 수명
2026-12-31 · 전문 판단
[Concurrency and async / await](https://fastapi.tiangolo.com/async/) 및 [lifespan](https://fastapi.tiangolo.com/advanced/lifespan/) 공식 발췌: 일반 def path operation은 외부 threadpool에서 실행; 직접 부르는 일반 utility는 자동 offload되지 않는다. lifespan API는 설치 버전에 맞춘다.
## 요청과 자원
앱 lifespan=공유 client/pool 등 프로세스 수명, 요청 dependency=세션/권한/요청 자료. worker마다 별도 프로세스이므로 in-memory singleton은 분산 상태가 아니다. sync driver를 async handler에서 직접 호출하지 않는다. async driver와 DB session의 동시 사용 계약 확인. blocking pool, DB pool, timeout, queue 한계를 함께 설계.
## commit과 응답
입력 DTO validation, 서비스 불변식, DB transaction, 결과 serialization은 다른 층. 성공 상태코드를 보내기 전에 필수 commit 성공을 확인한다. yield dependency의 teardown 시점/streaming response는 FastAPI 버전별로 확인하며 무조건 teardown commit에 의존하지 않는다. rollback 및 close, 외부 side effect는 commit 후 또는 durable outbox. BackgroundTasks는 내구성 있는 작업 큐가 아니다.
## 오류와 검증
422 등의 응답 포맷은 버전/앱 계약; domain conflict와 validation/infra error를 구분. response_model은 의도한 출력 경계이며 무조건 모든 민감정보 보호를 대신하지 않는다. 실제 테스트 client lifespan context, 정상/invalid 입력, rollback 및 재요청, 동시성/취소. wave8 FastAPI fixture는 자체 앱의 422, 응답 모델, lifespan만 실행; 실제 DB/운영 부하는 미검증.

## v3 요청 종료와 내구성
FastAPI의 0.106~0.117과 0.118 이후 teardown 시점이 다르고 0.121+는 function scope를 선택할 수 있다. request-scope에서 yield 이후 예외가 일어나면 이미 응답이 전송되어 상태코드를 바꾸지 못할 수 있다. function-scope는 응답 전 정리가 가능하지만 streaming iterator가 자원을 계속 참조하면 수명 불일치가 발생한다. 요청 종료와 transaction 종료를 동일한 것으로 강제하지 않는다. 앱 공유 engine/client/pool, 단일 업무 unit of work, streaming reader, background worker는 소유자와 종료 조건이 다르다. scope nesting 및 dependency cache는 설치 버전과 의존성 설정에 따라 확인. sync utility를 async endpoint에서 직접 호출하면 자동 threadpool offload가 아니다. 스레드/async task 사이 Session/AsyncSession 공유와 connection checkout은 별도 계약.
입력 validation → 업무 불변식/인가 → 실제 DB 변경 → 필요한 receipt/outbox record → commit 성공 → HTTP 응답. response 모델을 만들었다는 것은 commit 성공 아님. 반대로 commit 후 serialization/응답 전송 실패도 가능하므로 사용자가 500/timeout을 보았다고 반드시 변경이 없었다고 결론 내리지 않는다. 동일 의도의 재전송을 식별하는 key, 대상/tenant/payload 일치, 완료 결과 보존, 충돌/처리 중/미확정 상태, retention 및 동시 key 선점의 DB 제약을 설계. 201 replay는 한 계약일 뿐 표준 강제 아님. 외부 publish는 별도 실패 지점: 업무 변경과 durable outbox 기록을 같은 DB transaction에 넣더라도 relay 발행/ack 간 중복, 재시도/정렬/consumer dedup·모니터링이 남는다. BackgroundTasks는 durable queue 아님.
실제 [backend_contracts.py](../../../docs/refactoring-plan-v3/pilots/backend-contracts/backend_contracts.py): FastAPI 0.128.2+SQLAlchemy 2.0.50+SQLite. 동일 key 재전송, 충돌, 422, 실패 trigger로 업무/receipt/outbox 원자적 rollback, 두 concurrent request의 잔량/중복, request-scope teardown 실패 200 vs function-scope 500 관측. TestClient raise_server_exceptions=False. SQLite BEGIN IMMEDIATE가 writer를 직렬화하므로 PG/운영 부하·실제 네트워크/stream/disconnect·인가/relay 검증 아님. 공식 https://fastapi.tiangolo.com/advanced/advanced-dependencies/ 의 yield scope·streaming·background tasks 관련 본문 2027-01-01 직접 확인.
