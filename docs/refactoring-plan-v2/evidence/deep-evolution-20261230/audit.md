# Architecture evolution deep pass — scoped audit

Baseline af7348022af686460f899ead859056d36fbae397. Inspected relevant sections of 8 active entrypoints and 8 previous contextual references. Added 8 source-linked deep dives and links from each entrypoint; corrected selected overstatements about fixed rules, including monolith-first, synchronous chain depth, single-implementation interfaces, tiny main merges, outbox atomicity, and coverage percentage. No frontmatter/installer/harness or main changes. Not a complete audit of all legacy references.

## Source scope
9 accessible distinct sources, partial text only. S08 introduction/contents only; S02 redirected tool-provided text. S10 unavailable and explicitly unverified. Source and claim ledgers record scope; no blanket validation of earlier source labels.

## Actual execution
Original architecture_evolution.py ran under local Python 3.13.5 / SQLite 3.46.1, exit 0, 18/18 checks. Includes actual in-memory database transactions, independently specified price oracle, explicit arithmetic mutation counterexample, local adapter/strategy checks and simulated relay failure/retry. Actual process crash, network/broker, PostgreSQL, concurrent consumers, production workload and live migration not tested. Not an independent mutation-testing run or an A/B/C evaluation. Git blob expected 3b99aa7b5554d2989118643c6939972f232e6c98; branch update must check equality.

## Remaining
Complete legacy reference and conflicting-rule audit, actual application and DB/broker tests, consumer migration, independent A/B/C and acceptance. No new skill registration.
