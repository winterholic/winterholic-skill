# Wave 9 executable development fixture
Run: python docs/refactoring-plan-v2/fixtures/wave9/check.py
Python 3 standard library only; isolated in-memory SQLite. Observed 2026-12-31: Python 3.13.5 / SQLite 3.46.1; five unittest methods passed in 0.006s. Executed source git blob: 70faddfed944c1819199961f28f437c8550d939d.
- Atomic order + outbox rollback and retry.
- Repeated reservation and quantity limit.
- Consumer marker + effect rollback, retry and duplicate suppression.
- CHECK and FK violations.
- Missing expected day despite latest watermark, backfill, stale revision rejection, equal revision duplicate/conflict.

Scope: sequential single-connection fixture, fixed payload for reservations and event IDs. Does not implement production HTTP idempotency, payload hashing, concurrent multiwriter coordination, actual broker ack/publish, external side effects, PostgreSQL isolation, MongoDB/Redis/Elastic runtime, actual Beam pipeline, distributed consensus or failover. Conflict check in ingest is sequential, not a concurrent-write solution. No latency/throughput measurements, independent A/B/C or holdout. The fixture uses original synthetic records only.
