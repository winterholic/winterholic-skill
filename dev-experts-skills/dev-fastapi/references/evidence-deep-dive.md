# FastAPI 의존성 수명과 스트리밍

FastAPI Advanced Dependencies(S07, 604–610행)는 0.121.0에서 yield dependency의 function scope가 추가되었고, function은 response 전, request는 response 전송 후 exit code가 실행된다고 설명한다. 설치 버전이 이 기능을 지원하는지 먼저 확인한다. 0.118.0 이전의 cleanup 시점은 달랐다(614–616행). 실제 버전 고정 없이 모든 yield 동작을 단일 규칙으로 설명하지 않는다.

## 선택의 조건
- 작은 인증/검사에만 쓰는 resource는 필요 이상 오래 점유하지 않는다. 응답 generator가 DB를 사용한다면 해당 resource가 stream 동안 살아 있어야 한다.
- DB commit이 성공해야 성공 응답을 내는 use case는 명시적으로 commit 결과를 응답 전 확인한다. response 전송 후 cleanup에서 발생한 실패를 이미 전송된 status로 바꿀 수 없다.
- BackgroundTasks는 프로세스 수명에 의존하는 in-process 작업이다. durable 작업은 내구성·재실행·관측을 갖춘 별도 계약이 필요하다. 요청 session을 그대로 장기 task에 넘기지 않는다.
- lifespan에서 process-level client/pool을 생성하고 try/finally로 정리. 여러 worker의 메모리와 연결 예산은 각각 합산한다. 일반 sync helper를 async handler에서 직접 호출하면 threadpool offload가 자동 발생한다고 가정하지 않는다.

## 실검증
runtime_contracts.py는 설치된 FastAPI의 TestClient에서 yield scope와 StreamingResponse의 순서를 검증할 예제. 지원하지 않는 scope는 NOT_RUN으로 보고하고 버전을 기록한다. 실제 network disconnect, worker, DB, 부하 및 production ASGI server의 테스트가 아니다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
FastAPI 0.128.2 TestClient에서 request scope open→stream→close, function scope open→close→stream을 실제 확인. 실제 네트워크 및 스트림 취소/리소스 실패, 다른 버전은 별도 평가. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
