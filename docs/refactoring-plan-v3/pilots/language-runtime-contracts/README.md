# Language runtime contracts — W3-A public development probes
2027-01-01. Original local fixtures; not production load tests or sealed holdout.
## Reproduce
Run in a temporary checkout/directory. Java 21+, Python 3.11+ (tested 3.13.5), Node 22.16.0, TypeScript 5.8.3. Java tested OpenJDK 21.0.12.1. No remote network/third-party dependencies required.
- javac RuntimeContracts.java && java RuntimeContracts
- python python_contracts.py (do not disable assertions)
- node javascript_contracts.mjs
- tsc --strict --exactOptionalPropertyTypes --noUncheckedIndexedAccess --target es2022 --module commonjs --outDir out typescript_contracts.ts && node out/typescript_contracts.js
## Results and meaning
Java: mutable list aliased by record, copied list snapshot, default array identity equality, eager/lazy Optional, 12 actual virtual-thread tasks limited to 2 concurrent synthetic operations via semaphore. No JDK24+ pinning/real I/O load/DB benchmark.
Python: frozen dataclass shallow, same-zone fold values equal but instants differ by 3600s, TaskGroup sibling cleanup on failure, cancellation of to_thread await does not stop running thread. No free-threaded build, actual network service or HTTPX timeout measurement.
JS: Promise.all rejects while sibling can still complete, single-flight rejected entry eviction and retry, safe integer boundary/BigInt. No actual remote IO/AbortSignal or bounded production cache.
TS: explicit type predicate can lie, runtime parser rejects bad inputs, absent vs present undefined and indexed access checks, compile and actual Node execution. First compile failed because script-scope name collided with lib.dom.d.ts name (TS2451); export {} creates module scope, recompile/run passed. @ts-expect-error deliberately tests flag contracts; not production suppression recommendation. No external schema library/tsconfig migration/application validation. Test parser intentionally narrow; production inputs need real domain/schema and boundary checks.
No full bundle audit or A/B/C independent model effect.
