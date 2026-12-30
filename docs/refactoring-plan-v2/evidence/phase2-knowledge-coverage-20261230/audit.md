# Phase 2 — 266-skill knowledge coverage and quality-gap audit

Baseline d370ff03d65c59b8cb69bcdcb0287cd604e3d708; full Git tree returned without truncation. [Coverage ledger](coverage.tsv), [summary](summary.json), [new source observations](source-recheck.tsv). All 266 target entrypoints and companion documents exist, 12 are staged, 0 accepted. No harness or runtime changed.

## Coverage and current state
| Group | Targets | Companion updated after phase2 integrity baseline | Staged | Content sample in this pass |
|---|---:|---:|---:|---:|
| biz-experts-skills | 57 | 22 | 5 | 4 |
| dev-experts-skills | 98 | 22 | 6 | 5 |
| life-experts-skills | 38 | 18 | 0 | 2 |
| skills | 20 | 0 | 0 | 0 |
| workflows-skills | 6 | 0 | 1 | 0 |
| stock-experts-skills | 22 | 12 | 0 | 1 |
| sub-skills | 11 | 0 | 0 | 0 |
| imported-sub-skills | 14 | 0 | 0 | 0 |
| Total | 266 | 74 | 12 | 12 |

The earlier 21-skill-work-queue.tsv is a historical planning index (254 NOT_AUDITED, 12 PLANNED, 1 EXCLUDED), while status-w1.tsv holds 266 VERIFICATION_PENDING targets. Do not confuse either ledger with evidence of acceptance. This audit overlays both and records exact paths and Git blob IDs. No status promotion; retain historical queue to avoid rewriting the original plan. The changed-companion count comes from comparing 10 commits after 607da630; it does not measure how many skills actually improved. All 266 rows have no assigned L level; 12 sampled companions are not a representative or full semantic audit.

## Qualitative sample and gaps
- **biz-ui-designer** — P-A: compare real table/card rendering, Korean typography, keyboard and task time; actual design quality not evaluated.
- **biz-design-system** — P-A: real token resolution/semantic roles, multi-theme composition and consumer migration; fixture is not full format validation.
- **biz-product-designer** — P-A: risk-driven fidelity, prototype mechanism and independent user task; no actual evidence of preference or adoption.
- **dev-data-viz** — actual visual and quantitative chart audit, label/density/accessibility and correct values; PNG signature alone insufficient.
- **dev-media-ffmpeg** — actual timing, audio, color, metadata, decode and container compatibility; small synthetic streamcopy alone insufficient.
- **life-korean-usage** — current official rule and exception, genre-sensitive correction, preserved semantic meaning; no independent linguistic evaluation.
- **life-travel** — real date-specific route/reservation constraints and realistic time budget; synthetic arithmetic only.
- **stock-factor-quant** — licensed point-in-time universe, real factor definitions, reproducible out-of-sample analysis and costs; synthetic ledger only.
- **dev-on-device-ai** — P-E: actual model/device, quality, TTFT, memory, thermal, embedding compatibility; no real inference in fixture.
- **dev-sdk-design** — P-E: package install/upgrade and two external consumers, default/error/serialization behavior; no real package or consumer.
- **biz-game-designer** — P-B: playable loop, navigation, distinct regions, feedback, observed player experience; graph only.
- **dev-realtime-graphics** — P-B: actual scene lifecycle/context loss, device profiler and quality-preserving optimization; abstract ownership only.

The sample exhibits some applied conditions, contrasting cases and concrete test proposals (L2/L3-shaped content), but not demonstrated L3/L4 transfer or comparative improvement. An isolated short companion may link a richer existing corpus; byte counts are navigation signals only. Do not rank expertise by file length, number of checks or number of citations. All actual domain knowledge claims need their scope and supporting evidence inspected.

## Evidence provenance
Four actual official page sections were returned and read in this pass: CDC, W3C, Next.js and FSC. The Bokjiro URL was inaccessible. Only bounded claims in the new ledger may be described as directly rechecked in this pass. Earlier dates, version claims, excerpts and access labels across all source registries and companions are historical and not evidence of verification unless independently matched to returned original text. Prior source-access assertions are not independently authenticated by repository text itself. In particular old precise legal locators, shadcn changelog claims and Gemini status/version claims remain candidates until actual source retrieval and applicability verification; do not reuse them as confirmed facts. No legal, clinical, product or financial certification. Maintain original records for auditability.

## Next work: quality over volume
1. P0 safety/source: inspect current official text and effective scope/exception for high-consequence LIFE and DEV topics; use independent specialist review where needed. No actual system intrusion, real patient evaluation or real trading.
2. P0 vertical pilots: P-A actual distinct UI compositions and task/accessibility results; P-B playable graphics slice and human/independent experience assessment; P-C meaningful moving images, actual sound and visual/audio review; P-D real learner artifacts and grader; P-E SDK package and consumer plus actual native/model environment; P-F release judgments on real evidence. Start with executable artifacts in available environment, mark actual hardware/device blockers.
3. P1 source/discovery: reconstruct protected source provenance and installed companion mapping without editing imported originals or registering staged drafts. Reconcile cross-skill overlap with task-specific owner; do not collapse distinct expert judgment.
4. P1 investment: acquire licensed vintage data and test genuine out-of-sample methods, with uncertainty and costs; no live trades. P2 systematically deepen remaining knowledge packets by domain-specific knowledge map, original sources, near-miss examples and artifact comparison rather than word count.

Priority classes are proposed work sequencing, not acceptance or severity scores. Preserve original P0 priority alongside safety decisions; work on shared evidence can serve many skills only when task-specific relevance is shown. A/B/C must use independently produced outputs, matched conditions and blinded judgments as specified in 19-evaluation-framework.md; if unavailable, remain NOT_RUN. Never present previous synthetic model checks as independent evaluations. Main and original protected paths unchanged.
