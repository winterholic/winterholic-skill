# Advanced native and SDK deep pass — scoped audit

Baseline 791415c389ef5c9c5dfaaf2455852420d97b2e06. Inspected six staging drafts and six linked references. Existing references already cover the main high-level contracts; expand specific decision knowledge and concrete failure comparisons. No active registration or routing/installation change. Earlier source claims are not revalidated by this pass except the specific entries in this source registry.

| Skill | Scope | Decision |
|---|---|---|
| on-device AI | runtime-selection-and-measurement §§1–4 | add benchmark semantics and end-to-end boundaries, model replacement and concurrent workloads |
| Apple | native-state-lifecycle-and-diagnostics §§1–5 | add logical races and owner gating; correct unsupported atomicity assumptions without compiler claim |
| Android | android-state-and-device-contracts §§1–5 | add state restoration/failure matrix and trace comparison |
| graphics | rendering-quality-and-resource-lifetime §§1–5 | add separate texture/CPU bitmap lifetime, shared owner and memory accounting |
| game | simulation-input-and-world-state §§1–4 | add teleport snapshots and time/edge policies |
| SDK | public-contract-and-consumer-evolution §§1–5 | add consumer default regression examples and contract distinction |

## Evidence
Seven official pages partially read; two source excerpts only (Swift Evolution and Apple task). Swift documentation open returned redirect/minimal text; do not label it full review. No actual model/OS/GPU/engine/package runtime, external consumer, independent evaluation or complete legacy reference audit. All claims limited to observed scope. Original synthetic JS fixture executed in tool isolate, 25/25 checks passed; Node CLI not executed. No release/installation change and no main merge. Stage remains verification pending.
