# N2/N4/W2 — engineering contracts and release audit, 2026-12-29 KST

Parent 6de04cf76560fc20a8cdae3a4e026c1ae88b9e29; branch refactor/skill-v2-w1-design-product. 10 existing DEV skills, 3 global skills, 4 new staged candidates. Status VERIFICATION_PENDING. All 12 planned new candidates now have draft entry and initial knowledge reference; none active or accepted. This is an initial implementation batch, not completion of deep research or actual effect evaluation. W2 partially implemented; no automatic evaluation/registration or independent supervisor.

## Audit and changes

Fetched and inspected the ten existing DEV SKILL.md identity/creed/reference routes and headings, and the three global SKILL.md entry/quality sections. Existing reference/script inventory checked, not full-file audit or existing script execution. Existing frontmatter retained; added new reference and updated broad principles. No harness change.
- Kotlin: structured ownership, cooperative cancellation, Java interop, read-only vs deep immutability.
- Concurrency: invariants, deterministic schedules, cancellation vs external side effects, bounded queues.
- System design: evolutionary boundary/decision trigger rather than fixed growth multiplier.
- REST API: source/wire/behavior compatibility, strict consumer and defaults.
- API integration: deadline budget and expected/observed coverage/reconciliation.
- CI/CD: immutable artifact identity, promotion/rollback vs schema/side effects.
- Monitoring: user success denominators, missing observations, error budget and actionable alerts.
- Incident response: safe mitigation, actual recovery and data reconciliation.
- Event-driven: exact delivery/transaction scope, replay/ordering and side effects.
- Database modeling: grain, invariants, time/revision, migration compatibility.
- skill-creator: knowledge-rich expert types, actual effects beyond trigger, staging gate.
- skills-estimate: preserve 14-item static rubric; add separate S/R/K/O/C evidence and A/B/C assessment.
- verification-before-completion: evidence surface and NOT_RUN is not a completion exemption.

## New staged candidates
Android Native: Android state/OS lifecycle/Compose/platform matrix and Macrobenchmark.
Game Engineering: fixed tick vs rendering/input, NPC/ownership, versioned state and real play.
SDK Design: source/ABI/wire/semantic/package compatibility, external consumer and migration.
Product Release Audit: actual versioned artifact, user journeys, operating evidence and four-way decision. Does not deploy.
Each is a draft with one high-level advanced reference; still insufficient to claim full professional knowledge library. No active SKILL.md or router/installation modification.

## Initial source observations
2026-12-29, official search excerpts inspected. Full texts, license terms, builds, independent effect not fully reviewed.
- Android [architecture recommendations](https://developer.android.com/topic/architecture/recommendations), [Save UI state](https://developer.android.com/develop/ui/compose/state-saving), [SavedStateHandle](https://developer.android.com/topic/libraries/architecture/viewmodel/viewmodel-savedstate), [Macrobenchmark](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview): lifecycle aware UI, saved-state vs data persistence, actual larger app scenarios and device constraints.
- Kotlin [structured cancellation](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html), [coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html), [async](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html): child lifecycle/cancellation and exception scope.
- Godot [fixed timestep interpolation](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html), [CPU optimization](https://docs.godotengine.org/en/latest/tutorials/performance/cpu_optimization.html): tick/frame mismatch, smoothing and input-lag tradeoff. Check actual engine version.
- [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html), [Google AIP-180](https://google.aip.dev/180): public API version policy and compatibility axes; Google rules context-specific.
- [SRE reliable product launches](https://sre.google/sre-book/reliable-product-launches/), [alerting on SLOs](https://sre.google/workbook/alerting-on-slos/), [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations): risk-based launch checks, error budget, artifact provenance not a guarantee of product quality.
No external assets copied. Research question/claim/source registry, real examples, contradictory source review and independent evaluation remain.

## Actual fixture execution
Local Python standard library, original synthetic fixture at staging/examples/contract_fixtures.py; Git blob hash dc432b30ad3eb856e64cb43f97f31757e6e72906 matched local git hash-object. Command: python contract_fixtures.py.
```
test_consumer (__main__.Contracts.test_consumer) ... ok
test_fixed_step (__main__.Contracts.test_fixed_step) ... ok
test_release (__main__.Contracts.test_release) ... ok
test_restore (__main__.Contracts.test_restore) ... ok
Ran 4 tests in 0.001s
OK
```
Four test methods cover fixed-step integer simulation under four frame partitions/edge inputs, state snapshot and data rehydration, old Python consumer and default change, synthetic release gate decisions including missing evidence/NA/conditional. They do not execute Android, real coroutine lifecycle, engine physics/render, package/ABI, actual product launch or independent agent judgment. Release decision function is an illustrative predeclared gate model, not a production auditor or automated approval. No actual product deployment.

## W2 initial infrastructure
Three meta-skills now describe evidence boundaries and deep knowledge/actual effect gates while preserving original static tools and frontmatter. Existing queue remains immutable baseline; status-w1.tsv is the evolving overlay (historical name, includes multiple waves). No actual model-based A/B/C runs, sealed holdout, router fixtures, registry automation or end-to-end install. W2 remains partial. Prior fixture limitations (including WebGL2 unavailable) unchanged.

Cumulative: 38 existing initial implementations of 254 + 12 new staged drafts = 50 of 266; 216 untouched, accepted 0. Next: W2 actual repo-wide validation/route and evaluation runners; parallelizable existing BIZ/DEV expansion and deeper evidence for prior batches. Do not infer accepted count from initial drafts.
