# Provider 수명과 요청 의미
Nest singleton scope는 기본 후보이며 mutable per-request state를 singleton에 넣지 않는다. request scope는 dependency graph를 따라 상위 소비자에도 영향을 줄 수 있어 생성 비용/메모리/tenant 격리를 확인. transient는 주입 대상별 인스턴스 계약으로 실제 lifecycle 확인. [Injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes). context 전달은 explicit parameter, request-scoped provider, AsyncLocalStorage 등의 비용·누락·cleanup을 비교.
## 요청 파이프라인
middleware, guards, interceptors의 before/after, pipes, handler, exception filters의 실행 순서와 scope(전역/controller/route)를 구분. interceptor는 handler 전후를 감쌀 수 있으므로 단순 마지막 단계가 아니다. adapter/version/transport별 의미. DTO validation pipe 설정과 transformation/unknown fields 정책, 업무 불변식은 별도. custom parser/stream/다른 transport에서도 입력 계약을 보존. singleton service의 DB transaction은 실제 요청별 unit-of-work를 통해 처리; provider lifetime과 DB transaction 동일시 금지.
## 검증
실제 app/bootstrap, test override·module visibility, 두 동시 요청의 사용자 상태 격리, validation/exception/stream cleanup, shutdown, DB rollback. [Request lifecycle](https://docs.nestjs.com/faq/request-lifecycle)은 후속 전문 검토. 실제 Nest runtime 미실행.
