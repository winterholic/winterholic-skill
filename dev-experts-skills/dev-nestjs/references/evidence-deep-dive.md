# NestJS: provider 수명과 동시 요청 상태

Nest 공식 injection scopes 검색 발췌(S07)는 request-scoped provider가 dependency chain의 소비자에도 영향을 준다는 점을 확인할 후보를 제공한다. v8 명시 발췌로 확인했으며 현재 설치 버전의 본문은 접근 불가. 특정 버전 최신성 및 durable provider의 세부는 미검증.

## 결정
하나의 service instance가 요청 A의 userId를 field에 넣고 await하면 요청 B가 이를 덮을 수 있다. Node의 단일 JS thread가 논리적 요청 격리를 보장하지 않는다. stateless singleton+명시적 context 전달, request scope, AsyncLocalStorage의 비용과 누락/propagation을 비교한다. auth 및 업무 접근 범위의 결정을 ambient context에만 암묵적으로 맡기지 않고 계약으로 드러낸다.
request scope는 injection graph를 따라 생성 비용을 넓힐 수 있고 transient는 request당 정확히 하나라는 뜻이 아니다. tenant마다 공유 가능한 상태와 request마다 고유한 상태를 분리한다. DB unit of work는 DI scope와 별도 transaction 의미를 가진다.
interceptor의 전후, guard, pipe 및 handler, filter의 error path를 실제 adapter에서 검증. DTO validation과 변환, 업무 불변식, shutdown 중 신규 요청과 기존 작업의 종료 정책. HTTP와 queue/websocket의 context 차이.

## 실물
request-contracts.cjs: Node에서 두 논리적 요청을 promise gate로 교차시켜 shared field 오염 반례와 explicit context 대조. Nest DI/bootstrap/transport/DB 자체 테스트 아님. 실제 module scope와 두 동시 요청, lifecycle 및 rollback integration을 후속 실행한다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
