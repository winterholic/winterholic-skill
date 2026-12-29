# W2/W4 — data, distributed systems and repeatable structural verification

2026-12-29 KST · parent a4da5c691483293c62ec3da3d83e7c1874aa1dea. Initial implementation of twelve existing DEV skills; no new registered skill, no harness changes. Status VERIFICATION_PENDING, not accepted. No full reference/script audit, local install check or independent model evaluation.

## Changes
Existing entry files fetched and inspected for identity, headings, creed and reference routes. Prior references/scripts inventoried, not exhaustively reviewed. Frontmatter preserved; advanced reference and route added to each.
| Skill | Knowledge added |
|---|---|
| data-engineering | Expected vs observed coverage, revision/as-of, checkpoint vs completeness, backfill and destination receipts |
| distributed-systems | Failure models, linearizability vs serializability, quorum scope, external side effects |
| postgres | Isolation, plans/statistics, MVCC, schema and WAL |
| redis | Cache vs durable state, eviction, stale-fill races, replication/persistence |
| mongodb | Aggregate boundary, bounded growth, single-document vs multi-document atomicity, read/write concern |
| messaging-queue | Arrival/service rates, lag age, delivery scope, replay and poison policy |
| sql | Grain/aggregation, NULL, stable ordering and conditional indexes |
| msa | Boundary economics, monolith vs extraction, data ownership, rollout |
| backup-dr | Actual restore evidence, RPO/RTO and independent failure domains |
| storage-nas | Workload, capacity and independent backup/replication |
| search | Query intent, exact/lexical/vector/hybrid, ranking labels and freshness |
| load-testing | Open/closed models, generator limits, dropped work and saturation |
Some existing categorical rules were softened. Old references may still contain conflicting claims; full cross-audit remains.

## Initial source observations
Official and author search excerpts inspected 2026-12-29. Not comprehensive full-text review or evidence of this skill's effectiveness. No third-party artifacts copied.
- Apache Beam [model](https://beam.apache.org/documentation/basics/) and [programming guide](https://beam.apache.org/documentation/programming-guide/): event time vs processing time, watermarks, late data.
- [Kafka design](https://kafka.apache.org/design/): offset, transactional topic-to-topic scope and external destination boundary.
- PostgreSQL [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [WAL](https://www.postgresql.org/docs/current/wal-intro.html): serialization failures and recovery; current documentation version must be matched to target engine.
- Redis [eviction](https://redis.io/docs/latest/develop/reference/eviction/), [persistence](https://redis.io/docs/latest/management/persistence/), [replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/): eviction scope, recovery choices, replication.
- MongoDB [atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/), [transactions](https://www.mongodb.com/docs/manual/core/transactions/): document-level vs multi-document, cost and concern settings.
- Fowler [monolith first](https://martinfowler.com/bliki/MonolithFirst.html), [trade-offs](https://martinfowler.com/articles/microservice-trade-offs.html), and [opposing position](https://martinfowler.com/articles/dont-start-monolith.html): costs and competing considerations, not universal prescriptions.
- OpenZFS [snapshots](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Datasets/Snapshots%20and%20Clones.html) and [send/receive](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Operations/Send%20and%20Receive.html): snapshot dependencies and replication.
- Elastic [RRF](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion), [ranking evaluation](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval): rank fusion and query-based relevance metrics.
- k6 [open vs closed](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/): arrival rate and coordinated omission.
Detailed claim/rights/version ledgers and independent comparative artifacts still pending.

## Actual data fixture
Local Python stdlib SQLite, original synthetic data, no credentials or production changes. File staging/examples/data_contract_fixtures.py blob d82aff2c6e04842fcf33c71be45f0caa5303513b, matched local git hash-object. 
```
test_coverage_revision_replay ... ok
test_join_grain_and_null ... ok
test_restore_independent_snapshot ... ok
Ran 3 tests in 0.007s
OK
```
Coverage, duplicate/conflict/late revision and gap fill; join overcount and NULL anti-join; actual SQLite backup/reopen and independent snapshot. Single-writer toy fixture, not concurrent ingestion safety, distributed fault injection, PostgreSQL execution plan, Redis/MongoDB/Kafka behavior, real NAS recovery or performance. Those are NOT_RUN.

## W2 scope
The structural validator and evaluation receipt validator are added in this batch; their own synthetic positive/negative tests and structural repository observations will be recorded separately. They do not invoke models, prove the truth of evidence or make approval decisions. The baseline queue stays immutable; status-w1.tsv is the overlay. No automatic active registration, no new CI trigger or environment changes. All 12 new skills remain staged.

Cumulative planned: 50 existing initial implementations + 12 staged new = 62 of 266. Accepted 0. Continue W2 actual evaluation runner integration and deeper research; parallelizable existing BIZ/DEV batches.

## Fresh post-commit verification
- Parent implementation commit dfb5d249d15833b0e5253e2061aacd1c3817cf83: 30 changed files, 16 added, 14 modified, 0 deleted. 12 existing entries changed, 12 new references. Harness unchanged. Main still 372dc01b75009622a24e935e2f4ea00887787029.
- Repository tree and overlay: 267 unique queue IDs, 62 unique status paths, zero missing existing entries, plans, evidence files or staged candidates. 255 active SKILL.md files (unchanged), 12 staged drafts, 0 accepted. 204 planned work items untouched excluding harness.
- Executed the exact pure validator functions used to generate tools/validate.mjs in Code Mode: 8 structural and 10 receipt assertions passed. Node checkout CLI invocation itself has not been tested. These are synthetic tests, not model runs.
- Fetched all 62 tracked entry bodies in batches and checked frontmatter delimiters and 248 literal references/*.md occurrences. One ambiguous local path in skill-creator actually referred to skills-estimate's reference. This follow-up corrects it to an explicit relative link. External links, dynamic references, nested reference documents, installation and actual effect evaluations are not covered by this scan.
