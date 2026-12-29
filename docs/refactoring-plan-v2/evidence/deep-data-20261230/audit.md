# Data systems and API deep pass — 2026-12-30 KST

Baseline 45c3e2247b3f83face82c48d106a38a3e162f5a0. Read relevant entrypoint rules and ten contextual references. Added ten source-linked judgment references and updated ten entrypoints. No frontmatter/routing/installer/harness changes intended. No production systems accessed. Full legacy reference corpus not audited.

Evidence: 8 distinct partial primary HTML sources; AWS returned a mediated rewritten summary, not original full text; Kafka design redirected and no delivery-semantics passage was returned. Kafka-specific source claim remains unverified. No source version inferred beyond returned text. Earlier batches' source and execution claims are not independently audited by this pass.

Actual local Python 3.13.5 / SQLite 3.46.1 run: 20/20 assertions, 11 SQLite (SQL grain, null, revision and independent file backup/restore), 9 deterministic synthetic checks (version barrier, receipt conflict, RRF, queue drain and deadline). Code blob 96cd729cf1cb9cb7558a372e0890dcba94255886 must match committed fixture. No Redis/MongoDB/PG server, Kafka, Beam, search engine, ZFS/NAS, HTTP integration, real failover or actual RPO/RTO measurement. No acceptance or independent A/B/C.

Corrections: avoid blind Redis instance reuse, unconditional raw retention, fixed DLQ alert severity and mandatory circuit breaker; distinguish protocol idempotency from response equality; document query grain and as-of semantics; distinguish copy creation from verified restore. Selected entrypoint text revised; conflicting legacy references still pending audit.
