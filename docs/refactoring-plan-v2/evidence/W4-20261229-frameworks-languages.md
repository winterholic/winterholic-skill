# W4 — framework and language judgment, 2026-12-29 KST

Parent 0859d163e4ca235cac4dd66126f0126a26a5c7bf. Sixteen existing DEV skills, each with a revised core creed and explicit advanced reference route. Initial implementation, VERIFICATION_PENDING. No new active skills, harness edits, router/install changes, independent A/B/C or deployment. Existing reference and script bodies retained; full cross-audit and script runs remain pending. Entry files were fetched and their opening/creed and reference lists inspected, not every existing line.

| Skill | New knowledge |
|---|---|
| Next.js | Version-dependent cache boundaries, RSC/client payload, request scope, mutation and navigation |
| CSS/Tailwind | Cascade layers, intrinsic layout, overflow/stacking, contextual composition |
| JavaScript | Execution order, value semantics, promise ownership, stale responses |
| TypeScript | Structural types, narrowing, runtime decode, config and consumer boundaries |
| Java | Shallow value semantics, numeric/time contracts, runtime and virtual-thread tradeoffs |
| Spring | Proxy vs other transaction modes, propagation, rollback/side effects and resource lifetimes |
| Spring JPA | Unit of work, fetch shapes, fanout/pagination, context and SQL |
| Python | Execution models, mutable state, structured task ownership and cancellation |
| FastAPI | ASGI execution, lifespan vs request, streaming cleanup, validation |
| Django | Query evaluation and relation loading, transaction and migration |
| NestJS | Provider scope, interceptor wrapping, request state and lifecycle |
| Vue | Reactivity boundaries, computed/watch, stale work and SSR |
| Go | Goroutine/channel ownership, errors, cancellation and workload |
| Rust | Ownership expression, shared state, async lifetime and unsafe boundary |
| C#/.NET | Task/context, enumeration, resource and DI lifetime |
| C/C++ | RAII and non-owning views, ABI/FFI, defined behavior and verification |

## Research receipts
2026-12-29 official search excerpts inspected, not full-text review. Version-dependent guidance must be checked against the installed framework and runtime; dev/latest docs may describe other versions.
- Next.js [Caching](https://nextjs.org/docs/app/getting-started/caching), [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components), [v15 caching](https://nextjs.org/docs/15/app/guides/caching), [cacheComponents](https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents): distinct cache modes/scope and component boundary.
- MDN [Specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity): specificity applies within the relevant origin/layer.
- TypeScript [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing): guards, control flow, discriminated union.
- Spring [Using Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html): default proxy mode vs weaving, self-invocation.
- Python [3.12 asyncio tasks](https://docs.python.org/3.12/library/asyncio-task.html): TaskGroup failure, cancellation and cleanup. Fixture ran on 3.13.5.
- FastAPI [lifespan](https://fastapi.tiangolo.com/advanced/lifespan/): app-lifetime resources.
- Django [QuerySet reference](https://docs.djangoproject.com/en/dev/ref/models/querysets/): relation loading; development documentation is not the installed version.
- NestJS [Injection scopes](https://docs.nestjs.com/fundamentals/injection-scopes): provider lifetime and scope costs.
- Vue [reactivity fundamentals](https://ko.vuejs.org/guide/essentials/reactivity-fundamentals): proxy and tracking.
- Rust [Book](https://doc.rust-lang.org/stable/book/): ownership and concurrency.
- Microsoft [task cancellation](https://learn.microsoft.com/dotnet/csharp/programming-guide/concepts/async/cancel-an-async-task-or-a-list-of-tasks): cancellation token propagation.
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines): R.1/R.2/R.20/R.21 resource handling/ownership distinction.
Go, MDN execution model, Jakarta Persistence/Hibernate, OpenJDK JEPs and Nest request lifecycle are follow-up source candidates; no full-text verification claimed. No third-party asset reproduction. Further original literature, claim ledger, actual framework apps and comparative work remain.

## Actual execution receipts
Local Linux container; exact authored source blobs checked against local git hash-object.
- Node v22.16.0, TypeScript 5.8.3: tsc --strict --target ES2022 --module commonjs --outDir out runtime_contracts.ts; node out/runtime_contracts.js. PASS input decoder (valid/invalid), intentional negative type check, stale response guard, Promise.all does not automatically cancel sibling.
- Python 3.13.5: python3 task_group_contract.py. PASS child failure observed and sibling cleanup completed.
- javac 21.0.12.1: javac ValueContracts.java; java ValueContracts. PASS shallow record, defensive copy and BigDecimal comparison distinction.
- g++ 14.2.0: g++ -std=c++20 -Wall -Wextra -pedantic -fsanitize=undefined,address -g ownership_contract.cpp -o ownership_contract; ./ownership_contract. PASS ownership move, non-owning view and exception cleanup. No sanitizer report during this execution.
- runtime_contracts.ts: 27db7a7c083946c9bba48b4220b2d68f2a084b77
- task_group_contract.py: 101ae4433b9b8b1664157560c2c74acba3e02ed1
- ValueContracts.java: eebaecc835e1365d26d448c76767d84a88158039
- ownership_contract.cpp: 75b4dd2792c8dfc7a9ab31a9549193b5a0dd01f5

No dependency installation or real app build, no Spring/JPA database integration, ASGI/Django/Nest/Vue/Next execution, CSS browser validation in this batch, actual JDK virtual-thread benchmark, Go execution, Rust compilation (rustc unavailable) or .NET runtime tests. These four independent example programs verify narrow language contracts only; they do not measure skill effects. W2 CLI integration and A/B/C runner remain pending. No independent evaluator or supervisor used.

Cumulative 66 existing initial implementations of 254 + 12 staged new = 78 of 266; 188 untouched; accepted 0. Next: remaining DEV architecture/refactoring, platform/operations and BIZ domains; deeper source and actual artifact work plus evaluation before acceptance.
