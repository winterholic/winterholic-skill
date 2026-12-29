# Async·열거·리소스 수명
Task는 작업 완료/결과 계약, async는 자동 병렬 실행이 아님. await의 context 복귀와 UI SynchronizationContext, ASP.NET Core의 실행 모델, blocking wait의 deadlock 가능성과 thread-pool starvation을 구분. CancellationToken은 전파/협력적 취소, Task.WhenAll 실패 시 다른 작업의 실제 상태 확인. [Microsoft cancellation](https://learn.microsoft.com/dotnet/csharp/programming-guide/concepts/async/cancel-an-async-task-or-a-list-of-tasks). async void는 일반 호출자의 오류/완료 관측이 어려워 event handler 등 계약 확인.
## 데이터와 소유권
IEnumerable은 지연 실행일 수 있으나 구체 자료구조일 수도 있다. IQueryable provider translation과 in-memory LINQ·enumeration 횟수·DB query count 구분. materialize는 snapshot/반복 비용 vs memory. IDisposable/IAsyncDisposable, DI scope와 scoped service를 singleton이 잡는 수명 오류, HttpClient/handler 수명과 DNS/connection pool의 실제 환경. 시간의 instant/offset/local schedule을 구분하며 DateTimeOffset만으로 timezone recurrence의 의미를 표현한다고 가정하지 않는다.
## 검증
실제 runtime에서 cancellation/cleanup·scope·stream response, query translation/반복 열거·thread pool, package/SDK compatibility. UI와 서버의 async를 동일한 deadlock 원인으로 일반화하지 않는다. 실제 .NET runtime/DB 테스트 미실행.
