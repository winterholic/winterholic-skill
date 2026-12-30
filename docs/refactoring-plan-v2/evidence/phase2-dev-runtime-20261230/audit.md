# Phase 2 — DEV runtime, durability and data contracts
Baseline 51d4ce60fa9e471e1b38a18d80c9612ec45870da. Reconstructed four existing scripts locally; Git blob of each matched the remote tree exactly. All four commands exited 0; 32 named checks reported PASS. New disposable SQLite lab executed separately; 18 named checks PASS. See [observations, original stdout and raw timing samples](result.json). Counts are checks, not independently accepted skills.

| Area | Actual observation | Interpretation boundary |
|---|---|---|
| Relational grain | join fanout 300, distinct amount 100, semijoin 200; NULL anti-join counterexample; missing day 3 | local SQLite behavior, not a production dataset |
| Vintage/backup | as-of 20 vs current revision 22; independent restore total 200 vs modified source 0 | single local snapshot, not DR/RTO/RPO |
| Async/API | asyncio cancellation cleanup; FastAPI TestClient request/function yield-scope order; HTTPX configured defaults | pinned local versions; no network/load, Spring, Hibernate or disconnect simulation |
| Git | revert removes tree change but retains ancestry; repeated merge does not restore; revert of revert restores | disposable repo, never touched actual feature history |
| Crash/replay | subprocess exit before commit leaves neither receipt nor effect; after commit retry duplicates, changed payload conflicts | local process crash only; no power-loss/disk corruption or external side effect |
| Concurrent writers | two separate connections, duplicate vs stored; conditional stock update row counts 0 and 1, remaining 0 | SQLite serialized writers; no multi-node or PostgreSQL isolation conclusion |
| Query plans | 100k rows, 10 queries per batch, 20 batches per variant, alternating order; equal independent-oracle results; forced scan vs index | warm memory experiment; no write cost/selectivity sweep, network, production performance |

Read benchmark medians: 40.834612ms scan and 0.3948405ms index per 10-query batch in this run. Do not generalize ratio: deliberately selective synthetic workload and forced plans. Raw samples retained including slow outliers. Existing operational receipt-only examples can silently treat different content for an identical ID as duplicate; the new amount-bound fixture makes conflict explicit, not a claim to have fixed a live service. Payload canonicalization/versioning, broker acknowledgment and remote effects still require additional actual tests.

## Reproduce
Run original scripts `python data_runtime_contracts.py`, `python task_group_contract.py`, `python runtime_contracts.py`, `bash git_merge_revert_fixture.sh` and new [durable_data_lab.py](../../staging/examples/durable_data_lab.py) from a disposable directory with the observed dependencies. The lab creates only local temporary databases; the parent process intentionally terminates child execution at two transaction boundaries using exit codes 71 and 72. Original scripts not modified. Tests do not certify independent evaluation or actual provider behavior. Preserve existing source-provenance policy, all entrypoints, staging and acceptance status.
