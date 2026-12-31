# Wave 13 executable development fixtures
Run: python docs/refactoring-plan-v2/fixtures/wave13/check.py (requires cryptography).
Observed 2026-12-31: Python 3.13.5 / SQLite 3.46.1 / cryptography 46.0.4, 8 unittest methods passed in 0.005s. Executed git blob 77798aec3f40d65002d09800ba3242c0b1bebf08.
- Real SQLite transaction and constraints: duplicate/conflicting receipt, excessive/negative refund rejection, consistent remaining amount and receipt count.
- Synthetic notification consent/duplicate, access/session policy, retention, realtime sequence and inventory/URL mapping.
- Real cryptography Fernet library roundtrip, malformed token and wrong-key rejection with generated ephemeral test keys.
- Real Python HTMLParser on local synthetic markup, missing or duplicate record rejection.
Routing: node routing-check.mjs; same function and data executed in JS isolate, 5/5 normal and 5/5 negative-control detections. Saved Node script itself NOT_RUN. Twelve expected-primary cases, 91 active experts, 12 excluded candidates. This is structural integrity, not a model routing benchmark.
Limits: single-connection single-payment sequential ledger fixture, not PG integration/production financial correctness. Consent/authorization/retention are toy predicates, not complete implementations or legal conclusions. No external site, actual payment, outbound notification, provider authentication, KMS, independent security audit, real dependency scanner, bot, SEO indexing, network SSE/WS or IoT device test. Realtime fixture needs event retransmission after gap and does not implement automatic replay/snapshot. No deployment, installation verification, independent A/B/C or holdout.
