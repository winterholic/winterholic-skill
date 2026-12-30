# FastAPI의 요청·응답·자원 수명
2026-12-31 · 전문 판단
[Concurrency and async / await](https://fastapi.tiangolo.com/async/) 및 [lifespan](https://fastapi.tiangolo.com/advanced/lifespan/) 공식 발췌: 일반 def path operation은 외부 threadpool에서 실행; 직접 부르는 일반 utility는 자동 offload되지 않는다. lifespan API는 설치 버전에 맞춘다.
## 요청과 자원
앱 lifespan=공유 client/pool 등 프로세스 수명, 요청 dependency=세션/권한/요청 자료. worker마다 별도 프로세스이므로 in-memory singleton은 분산 상태가 아니다. sync driver를 async handler에서 직접 호출하지 않는다. async driver와 DB session의 동시 사용 계약 확인. blocking pool, DB pool, timeout, queue 한계를 함께 설계.
## commit과 응답
입력 DTO validation, 서비스 불변식, DB transaction, 결과 serialization은 다른 층. 성공 상태코드를 보내기 전에 필수 commit 성공을 확인한다. yield dependency의 teardown 시점/streaming response는 FastAPI 버전별로 확인하며 무조건 teardown commit에 의존하지 않는다. rollback 및 close, 외부 side effect는 commit 후 또는 durable outbox. BackgroundTasks는 내구성 있는 작업 큐가 아니다.
## 오류와 검증
422 등의 응답 포맷은 버전/앱 계약; domain conflict와 validation/infra error를 구분. response_model은 의도한 출력 경계이며 무조건 모든 민감정보 보호를 대신하지 않는다. 실제 테스트 client lifespan context, 정상/invalid 입력, rollback 및 재요청, 동시성/취소. wave8 FastAPI fixture는 자체 앱의 422, 응답 모델, lifespan만 실행; 실제 DB/운영 부하는 미검증.
