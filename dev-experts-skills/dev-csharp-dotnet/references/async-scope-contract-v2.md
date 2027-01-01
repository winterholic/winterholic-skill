# .NET의 수명과 비동기 계약
2026-12-31 · 전문 판단
Microsoft [service lifetimes](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes) 공식 발췌: singleton에서 scoped service 직접 캡처 금지, 필요 시 명시적 scope. singleton 구현의 thread safety는 DI가 자동 보장하지 않는다.
## 실행과 취소
Task를 반환하는 비동기 함수는 호출자가 완료/실패를 관측할 수 있어야 한다. CancellationToken을 호출 경계에 전달하고 실제 취소 지원 확인. timeout과 취소를 구별, 이미 발생한 side effect는 rollback되지 않는다. UI/legacy synchronization context의 sync-over-async 교착과 ASP.NET Core의 스레드풀 고갈을 분리하며 Core에서도 일반 교착은 가능. ConfigureAwait는 동기 대기의 만능 해법 아님.
## 수명과 데이터
transient/scoped/singleton, IDisposable/IAsyncDisposable 및 컨테이너 소유자. DbContext는 동시 사용 금지, background worker는 자체 scope에서 처리 후 해제. LINQ deferred evaluation은 재열거 시 비용과 결과 변경 가능, materialize는 메모리/일관성 비용. IQueryable은 provider가 해석하는 표현식이므로 LINQ-to-Objects와 동일 동작 가정 금지. Span/Memory의 수명·async 제약은 언어 버전 확인.
## 검증
실제 .NET target/runtime에서 scope 검증·동시 요청·취소·자원 해제, SQL 및 allocation 프로파일. 현재 .NET 빌드/EF 통합 미실행.

## v3 판단 보강 — background worker와 작업의 수명
[Microsoft .NET DI](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview). HostedService는 요청 scope를 자동 상속하지 않는다. worker의 반복 업무 단위에서 scope factory로 scope를 생성하고 내부에서 scoped 의존성을 얻으며 해당 작업의 await 완료 및 disposal을 보장한다. batch 전체 또는 항목별 scope는 트랜잭션 경계·실패 격리·추적 비용에 따라 선택한다. scope에서 나온 DbContext나 tracked entity를 장수 singleton에 보관하지 않는다. 병렬 처리 시 각 작업의 scope/context와 동시성 상한이 필요하다. Task.WhenAll은 모든 task가 끝나는 것을 관찰하지만 자동으로 형제 task를 취소하는 계약은 아니다. timeout/취소/실제 DB commit 결과를 분리한다.
재열거 문제는 원본이 이미 배열인지, 지연 실행인지, 외부 provider인지 먼저 판별한다. materialize는 필요한 결과만 저장하고 큰 스트리밍 데이터는 1회 순회로 구성한다. .NET SDK/EF 실제 실행은 NOT_RUN.
