# W4 — architecture, code quality and infrastructure, 2026-12-29 KST

Parent a7c11fb0b67e5afdf541a55877051158ba649892. Sixteen existing DEV skills: initial implementation, VERIFICATION_PENDING. No new active skill, harness edits, runtime registration, production operation, independent evaluator or effect study. Existing frontmatter and prior references/scripts retained. Entry bodies were fetched and opening principles, headings, reference paths and selected categorical claims inspected. Full source/reference/script audit is pending.

| Skill | Advanced knowledge |
|---|---|
| Chief Architect | decision-centered routing, context/authority, conflict reconciliation and selective reading |
| Clean Architecture | application boundary by purpose, actual change axes and abstraction cost |
| DDD | domain meaning, aggregate invariants and time/ownership |
| Design Patterns | variation axes, concrete alternatives and lifetime costs |
| Refactoring | observable parity, mutation detection, migration and batch size vs internal verification |
| Legacy Code | characterization vs intended contract, seams, transition and retirement |
| Code Review | risk-based finding quality, independent evidence and false positives |
| TDD | feedback loop, test oracles, context-dependent methods |
| Docker | build/runtime identity, signals, durable state and restore |
| Kubernetes | probe roles, capacity, rolling update and actual service readiness |
| AWS | workload economics, failure domains, RTO/RPO and evidence |
| IaC | drift/state/plan semantics, data-bearing replacement and sensitive artifacts |
| Linux Ops | actual readiness, resource pressure, safe mitigation and reconciliation |
| Networking | user-visible connection stages, deadline and observation boundaries |
| Nginx | idle vs total timeout, buffering/streaming and proxy contract |
| Virtualization | shared failure domains, resource pressure and application-consistent restore |

Selected original categorical rules corrected; existing references may still contain contradictory claims. Chief Architect's existing routing matrix remains unchanged; no candidate is activated. Its new decision guidance does not authorize launching subagents without user permission or overriding safety.

## Source research receipts
Official/author search results and relevant passages inspected 2026-12-29. This is partial reading, not a full literature or artifact study. No third-party assets copied.
- [Cockburn Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture): ports/adapters by purpose and independent use-case execution.
- [Fowler preparatory refactoring](https://martinfowler.com/articles/preparatory-refactoring-example.html), [Workflows of Refactoring](https://martinfowler.com/articles/workflowsOfRefactoring/fallback.html): behavior-preserving changes, separate feature work and longer-term abstraction.
- [Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html): incremental modernization and transition architecture.
- [Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): layered testing and contract tests.
- [Google review standard](https://google.github.io/eng-practices/review/reviewer/standard.html): code health and distinction between mandatory and optional feedback.
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/): base digest pinning and update tradeoffs.
- [Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/): startup/readiness/liveness, unnecessary restart risk.
- [AWS availability and recovery](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-availability-and-recovery-objectives.html), [REL13-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html): workload recovery targets and failure impact.
- [Terraform drift](https://developer.hashicorp.com/terraform/tutorials/state/resource-drift), [plan](https://developer.hashicorp.com/terraform/cli/commands/plan), [sensitive data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data): state vs configuration vs actual resources, refresh-only, sensitive plan/state.
- [systemd.service 257](https://www.freedesktop.org/software/systemd/man/257/systemd.service.html): simple vs notify readiness and restart behavior; match installed version.
- [nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html): buffering and timeout between reads rather than total response.
Further DDD, language-specific patterns, hypervisor/platform and independent real-system comparison sources remain to be investigated. No current vendor price or SLA claims.

## Actual execution
Python 3.13.5, local container. Original synthetic fixture staging/examples/architecture_contracts.py. git hash-object matched uploaded blob 1b5f0dc04703a3ba450b3398efd9e4ce4700f126.
Command: python architecture_contracts.py
```
test_independent_oracle_detects_rounding_mutant ... ok
test_plan_review ... ok
test_probe_dependency_vs_process_failure ... ok
test_probe_startup ... ok
test_refactoring_parity ... ok
test_two_adapters_and_snapshot ... ok
Ran 6 tests in 0.001s
OK
```
60 synthetic inputs compare old/new outcomes (including errors); independent rounding oracle detects one deliberately changed rounding rule; two in-memory adapters and order price snapshot; illustrative probe state policy; conservative synthetic infrastructure-change classification. No actual architecture improvement, DB concurrency, Docker build, Kubernetes kubelet, Terraform provider/plan/apply, AWS resource, systemd, nginx, network path, hypervisor, security assessment or recovery measured. Fixture does not authorize or execute deployment. Those actual platform validations remain NOT_RUN.

Cumulative: 82 existing initial implementations + 12 staged candidates = 94 of 266; 172 untouched, 0 accepted. Next: remaining 30 DEV entries, BIZ and other groups; deep source/artifact audit and actual independent effects. W2 actual model execution and installation/CLI integration still pending.
