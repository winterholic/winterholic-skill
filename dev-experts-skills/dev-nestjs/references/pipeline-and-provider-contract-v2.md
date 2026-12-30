# NestJS의 요청 파이프라인과 provider 수명
2026-12-31 · 전문 판단
NestJS [request lifecycle](https://docs.nestjs.com/faq/request-lifecycle), [injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes) 공식 발췌: middleware→guards→interceptor inbound→pipes→handler→interceptor outbound; uncaught exception 경로에서 filters. inbound/outbound의 global/controller/route 순서와 예외 필터 범위는 공식 문서/adapter별 확인.
## 책임
middleware=공통 요청 처리, guard=접근 판단(아직 pipe 변환 전이라는 점 주의), interceptor=handler를 감싸는 관측/응답 변환, pipe=입력 검증/변환, handler=서비스 호출, filter=오류 응답. interceptor가 next.handle()을 실행하지 않는 분기와 Observable의 오류/완료를 고려. validation DTO는 class runtime metadata/설정에 의존; TS interface는 런타임 검증 아님.
## DI
singleton 기본, request-scoped provider 의존은 상위 scope로 전파 가능. request별 상태를 singleton instance field에 두지 않는다. transient와 request scope의 의미 다름. 외부 module import/export/DI token과 실제 lifecycle·shutdown. 순환 의존은 도메인 책임을 먼저 분리, forwardRef는 비용을 이해한 경우만.
## 검증
실제 Nest testing module/HTTP adapter에서 정상/invalid 입력·guard·interceptor/error filter 호출 순서, 동시 요청 격리, shutdown/DB transaction. 이 wave의 JS fixture는 언어 런타임만 확인; Nest 실제 앱 미실행.
