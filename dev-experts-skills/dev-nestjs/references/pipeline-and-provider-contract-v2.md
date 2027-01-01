# NestJS의 요청 파이프라인과 provider 수명
2026-12-31 · 전문 판단
NestJS [request lifecycle](https://docs.nestjs.com/faq/request-lifecycle), [injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes) 공식 발췌: middleware→guards→interceptor inbound→pipes→handler→interceptor outbound; uncaught exception 경로에서 filters. inbound/outbound의 global/controller/route 순서와 예외 필터 범위는 공식 문서/adapter별 확인.
## 책임
middleware=공통 요청 처리, guard=접근 판단(아직 pipe 변환 전이라는 점 주의), interceptor=handler를 감싸는 관측/응답 변환, pipe=입력 검증/변환, handler=서비스 호출, filter=오류 응답. interceptor가 next.handle()을 실행하지 않는 분기와 Observable의 오류/완료를 고려. validation DTO는 class runtime metadata/설정에 의존; TS interface는 런타임 검증 아님.
## DI
singleton 기본, request-scoped provider 의존은 상위 scope로 전파 가능. request별 상태를 singleton instance field에 두지 않는다. transient와 request scope의 의미 다름. 외부 module import/export/DI token과 실제 lifecycle·shutdown. 순환 의존은 도메인 책임을 먼저 분리, forwardRef는 비용을 이해한 경우만.
## 검증
실제 Nest testing module/HTTP adapter에서 정상/invalid 입력·guard·interceptor/error filter 호출 순서, 동시 요청 격리, shutdown/DB transaction. 이 wave의 JS fixture는 언어 런타임만 확인; Nest 실제 앱 미실행.

## v3 판단 — 수명과 요청 경계를 테스트 가능한 계약으로
[NestJS injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes) 공식 검색 발췌, [module reference](https://docs.nestjs.com/fundamentals/module-ref) 검색 발췌. singleton인 서비스에서 this.userId에 요청마다 값을 저장하고 await하면 다른 요청이 덮어쓸 수 있다. 로컬 변수·명시 인자부터 검토하고, request scope는 실제 요청별 객체 수명이 필요한 경우 선택한다. AsyncLocalStorage는 논리 요청 정보 전달에 유용하나 권한 검증의 대체가 아니며 detached 작업에 요청 수명 전체를 넘기지 않는다. transient는 소비자 단위의 새 인스턴스이며 request scope와 다르다.
Guard는 pipes보다 앞서므로 변환된 DTO를 이미 받았다고 가정하지 않는다. whitelist는 decorator 기준이며 strict reject 정책과 단순 strip을 구분한다. interceptor가 실제 handler를 호출하지 않고 cache 응답을 반환하면 handler 측 관측/부수효과도 실행되지 않는다. 캐시·인가의 순서/범위를 검증한다.
실제 검사 설계: 서로 다른 사용자로 동시에 두 요청, guard 거절 시 handler 미호출, 잘못된 DTO가 서비스까지 안 가는지, handler 예외의 filter 처리, 애플리케이션 종료 시 자원 해제. NestJS 설치 및 HTTP adapter 실행은 NOT_RUN.
