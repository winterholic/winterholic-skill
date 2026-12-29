# Core engineering deep pass — scoped audit (2026-12-30 KST)

Baseline cac888961535e54f2b1902a73076a4518bf192f2. Read the eight entrypoints' relevant sections and their eight previous contextual references. Not a complete audit of all legacy evidence, tools, routing or runtime. Eight active entrypoints now link concrete new deep-dive documents. No frontmatter, install mapping, harness or main changes.

| Skill | Decision |
|---|---|
| chief architect | separate decisions by invariant/evidence; do not force subagent invocation |
| system design | correct fixed QPS/peak assumptions; resource-cost scenario |
| distributed systems | retry ownership, logical-operation conflict and failure uncertainty |
| modeling | distinguish natural key suitability and actual constraint scope |
| concurrency | distinguish data race from logical invariant failure |
| performance | saturation, sampling and success/quality parity; remove stale book-edition assertion |
| LLM | distinguish task-dependent structures, critical slices; correct fixed eval size and broad legal generalization |
| PostgreSQL | correct major version header to 19 release; index zero-scan is investigation, not automatic deletion |

Nine observed partial source texts; AWS redirected mediated excerpt, not full original. Source registry records exact observed scope. Actual local Python 3.13.5 / SQLite 3.46.1 fixture run returned 17/17, exit 0; includes real threads and SQLite operations, plus synthetic arithmetic/reducer/metric checks. SQLite has no implication for PostgreSQL-specific isolation or plan behavior. No installed PG service, distributed deployment, workload benchmark, actual LLM evaluation, independent A/B/C, or acceptance. Earlier W5/W6 retrieval status separately corrected because retained evidence does not substantiate the previous claims. No production transactions or external system test.
