# Product decision lab — synthetic brief, not customer evidence
A small team has a tool for producing editable recurring work reports. Goal: get a valid first result and allow review without exposing private work. Budget 10 person-days. No actual customer, market, legal or telemetry data are provided.

## Compare real mechanism alternatives
A auto-draft: quick result, uncertain quality and cost; B guided authoring: control, time/learning burden; C reuse existing report: migration/format constraints, predictable repeat work. No all-in-one default. Observation hypotheses: one user stopped to gather missing materials; one feared inaccuracies; one needed colleague approval. These are invented prompts, not interviews. Strategy alternatives are speed, quality, or organization integration; evaluate the tradeoff without confusing them with product features.

## Trace and service contract
| ID | Requirement | State/policy | Acceptance evidence |
|---|---|---|---|
| P1 | Save privately | READY + PRIVATE | owner can reopen; outsider cannot see it until authorized |
| P2 | Recover after notification failure | work READY, notification FAILED | result remains; no duplicate work |
| P3 | Revoke sharing | permissions rechecked before retrieval | revoked recipient denied; prior downloaded copies cannot be recalled |
| R1 | Complete first result | eligible new user, completed save | independent task completion; assistance separate |
| R2 | Experience quality | editability, clear result status | compare actual outputs, record user comprehension |
| R3 | AI quality | critical error gate + useful output | blind review by risk segment, cost/latency |
Planning: mandatory fix 2 days, discovery 1, A 7, B 4, approval extension 5; budget cannot fit all. Commit only after dangerous assumptions are clarified. Service blueprint: submit → durable work → delivery → review; frontstage shows actual state, backstage owner handles failed delivery, support confirms authorization. Capacity example: 60 incoming cases/hr vs 40 handled/hr yields 20/hr backlog under constant-rate assumptions.

## Metrics and business cases
Activation = eligible new users with confirmed first save in declared period / eligible new users. Count once per user; consent, censoring, delayed events and user mix are separate issues. A/B risk: 90/100 correct with two critical errors vs 85/100 with zero observed critical errors (no real safety proof). NRR/GRR sample and pricing volume bands are in the executable fixture. Growth loop: 100 active × .4 sharers × 3 valid visits × .25 new activated = 30 next generation, assuming no duplicate attribution. Voluntary sharing only.

## Evaluation assignments
- Discovery: draft contrasting neutral tasks and test riskiest assumption of each alternative, no fabricated interviews.
- UX research: sample users across experience and accessibility needs; independent success vs assisted vs failure, no population inference from tiny sample.
- PRD: link P/R IDs to concrete evidence, compare real artifacts before claiming experience quality.
- Service planner and designer: distinguish authoritative state, touchpoints, delivery and recovery; run authorization and concurrency tests in own implementation.
- AI PM: blinded eval with real model and independent data, guardrails, manual fallback and actual work receipt.
- B2B PM/pricing/growth/analytics: actual cohort/contract/price consent/cost evidence before making business claims.
This is an exercise brief, not an actual artifact or A/B/C result. Numerical checks only verify the stated assumptions and arithmetic.

## Phase 2 follow-up
The original function was rerun. A new synthetic event, cohort, experiment, cash and quality-gate replay is available in `biz_decision_replay.cjs`. See [observations and limits](../../evidence/phase2-biz-decisions-20261230/audit.md). Actual customer and independent skill evaluations remain pending.
