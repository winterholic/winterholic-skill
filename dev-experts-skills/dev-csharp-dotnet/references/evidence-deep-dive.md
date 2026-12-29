# C#/.NET: 실행 컨텍스트와 HttpClient·열거 수명

Microsoft Learn HttpClient guidelines(S05, 33–45,59–61행)는 connection pool, 연결 생성 시 DNS 확인, 장수 client의 connection lifetime, factory가 handler를 재사용하는 이유를 설명한다. 객체를 new 했는지보다 handler 및 연결의 소유권이 중요하다.

## 실무 결정
- 기존 UI/클래식 ASP.NET의 context 복귀와 ASP.NET Core의 실행 모델 차이. Core에서 같은 context deadlock이 덜 흔해도 일반적인 lock/Task 상호 대기와 threadpool starvation은 여전히 가능하다. async를 일관되게 전파하고 실제 작업 수명과 cancellation을 관측한다.
- Task.WhenAll: 각 작업 완료/오류/취소 결과와 aggregate의 상태를 구분한다. 토큰 전달만으로 원격 작업이 중단되었다고 단정하지 않는다.
- IEnumerable의 실행은 열거 시점에 따라 달라질 수 있다. 같은 query를 count/foreach로 반복 평가할 때 DB round-trip·snapshot 변화·메모리를 확인. IQueryable의 provider translation과 LINQ to Objects를 구분한다.
- HttpClient: 장수 client+환경에 맞는 PooledConnectionLifetime 또는 factory의 short-lived client/pooled handler 선택. 고정 DNS lifetime 예시를 보편값으로 복제하지 않는다. 응답 스트림·취소·connection 반환 및 cookie 공유/격리 요구를 확인.
- DI scope: singleton이 scoped 객체를 잡고 있으면 요청 종료 후 사용 위험. background worker는 단위 작업별 scope를 관리하고 async disposal을 보장할 필요가 있다.

실제 .NET SDK 없음: 컴파일, HttpClient 연결 재사용, EF query 및 ASP.NET 실측 NOT_RUN. 대상 버전에서 cancellation, response disposal, scope, DNS 변경 및 반복 enumeration을 검증할 과제로 남긴다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
