# W5-D2 / W5-D3 backend and data judgment
2027-01-02 KST · base 6e5f905992bc5cda0368974f6b382d958fac3f22
Fourteen SKILL files and v2 specialist references examined for targeted contradictory guidance. The full legacy evidence/scripts, all v2 workpack research questions and cross-document reconciliation are still pending. Existing loader paths and frontmatter preserved. Corrected specific unsafe generalizations in main text and integrated decision conditions, failure windows and near-misses into existing references.
## D2
- Django: QuerySet cache/extra query, on_commit vs durable delivery. Official Django 5.2 transactions body consulted.
- NestJS: request scope, guard/pipe boundaries, singleton state and event substitution. Official scopes/module reference search excerpts consulted; direct scopes body unavailable.
- Clean architecture: semantic port and real adapter invariant, layered vs direct implementation. Design patterns: composition order/scope; full original GoF/Cockburn/Martin work not revisited this pass.
- MSA: single writer migration and compensation; Fowler Monolith First and AWS Strangler fig pages consulted.
- REST: conditional write, strong If-Match, API evolution; RFC 9110 body section 13.1.1 consulted.
- Integration: durable webhook acceptance, unknown outcomes and retry scope; no provider connection.
- Event driven: outbox/inbox transaction boundaries and payload identity; AWS official outbox body consulted.
## D3
- Data engineering: mature expected coverage, revisions and authority; Beam guide opened (relevant prior v2 anchors retained; complete source review pending).
- Database modeling: grain, surrogate vs natural key, NULL/CHECK and temporal contracts.
- MongoDB: document atomicity vs lost update; official atomicity body consulted.
- Redis: role-specific retention/eviction, stale fill; official eviction page opened.
- Search: analyzer alternatives, alias action partial failure and must_exist, projection parity; Elastic aliases body consulted.
- Queue: publisher confirmation distinct from consumer acknowledgement; RabbitMQ official confirms body consulted.
## Executed
Python unittest (SQLite 3.46.1 in-memory and pure Python), 8 tests passed, 0.018s in this environment. Local source SHA-256 06bac5f7053c807f3434bc410ff8883dfd280e35c5547f55798a461f8120415e. See [fixture](../pilots/w5-backend-data-contracts/README.md). Conditional update was sequential stale-writer simulation, not simultaneous connections. Cache and coverage are state models, not target-service runs.
## Not run
Actual Django/Nest HTTP, provider, MSA deployment, PostgreSQL, MongoDB, Redis, Elastic, Beam and broker runtimes, target workload and migrations, full workpack/source audit, actual installation, independent A/B/C or holdout. No claim of target runtime or model effect. All 14 rows remain AUDIT_IN_PROGRESS. No changes to harness, routing metadata or candidate install.
