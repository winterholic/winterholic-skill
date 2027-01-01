# W5-D1 language and resource judgment
2027-01-02 KST · baseline 6f6b47d48a3d28d0c040aabf0e008fa4fb2ae840
Nine SKILL bodies and existing v2 references consulted for targeted integration; selected legacy evidence reviewed. Not a complete audit of all legacy evidence or v2 workpack questions. Consulted official Go pipelines/Context, Rust Book interior mutability, Kotlin cancellation and timeout API (available search extracts), Microsoft DI, Python bisect, Linux fsync, NIST binomial interval, and cppreference reserve/weak_ptr. No claim of complete upstream/version audit.
- Go: fix closed-channel receive loop; separate owner and cancellation; real Go 1.23.2 linux/amd64 go test -race -v ownership_test.go: 2 passed.
- C++: clarify non-owning span and vector/weak ownership, GCC 14.2 C++20 warnings-as-errors ASan/UBSan executable exit 0.
- Kotlin: scope and cancellation vs operation outcome, shallow alias; kotlinc-jvm 1.9.0 JRE 21.0.12 locally bundled coroutines, KOTLIN_PASS. Coroutines jar version not established.
- Rust: correct conflation of unwrap with unsafe and overly broad compiler rejection claim; Rust toolchain absent, NOT_RUN.
- .NET: DI worker scoping, task and enumeration contracts; SDK absent, NOT_RUN.
- Concurrency: cancellation/overload and invariant boundaries; Go and Kotlin tests are supporting observations, full load test NOT_RUN.
- Algorithms, CS, statistics: Python 3.13.5 unittest 3 passed (lower_bound exhaustive differential: 1,764 pairs; local replace/sync; Wilson endpoints); no performance, power-loss or statistical coverage claim.
Fixtures: [w5-language-contracts](../pilots/w5-language-contracts/README.md).
No harness, routing metadata, external preserved bundle or candidate install changes. Full source/workpack reconciliation, actual installation, independent A/B/C, holdout, and product/workload validation remain pending. All nine remain AUDIT_IN_PROGRESS.
