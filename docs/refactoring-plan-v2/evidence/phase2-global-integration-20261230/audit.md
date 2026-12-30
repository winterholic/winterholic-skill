# Phase 2 — global, workflow and imported knowledge integration
Baseline 09c82762daed9f3abfcd76156d92d348008d91cc. All 51 tracked targets matched to status and Git tree. In this pass 49 entrypoint bodies were inspected for the literal companion path; the two embedded upstream snapshots were checked for file existence and recorded blobs, not read again. This is a literal-path discovery audit, not proof of actual resolver behavior or completeness of every Markdown link.

| Kind | Count | Interpretation |
|---|---:|---|
| Existing entrypoint direct reference | 26 | source text includes companion path; installation/actual reading unverified |
| Staged direct reference | 1 | product-release-audit draft, do not register |
| Protected original companion-only | 22 | entrypoint has no direct path to new companion; manually discoverable via index |
| Embedded upstream snapshot | 2 | local audit file outside protected upstream tree, not executable guidance |

[Repository-relative discovery index](discovery-index.tsv) records all paths and baseline blob IDs. It is a review/navigation aid for this refactor, not a new registry or runtime rule. Do not install/register from it. In a local checkout locate the selected original according to existing project and user rules, and only then choose a relevant companion. External originals remain unchanged.

## Boundaries worth preserving
| Family | Lead and supporting role | Avoid |
|---|---|---|
| Review | pr-review for peer PR, self-review for author's pre-submit, senior-review for requested deep analysis, senior-detail-reviewer for finding adjudication only, senior-loop-developer for authorized correction of existing findings | treating every review as five consecutive workflows; editing under read-only review; treating same-author review as independent |
| Evidence and release | verification-before-completion for scope-matched fresh evidence; product-release-audit is an unregistered whole-product release candidate, not a deployer | using unit tests or document counts as release readiness; invoking staged draft as active |
| UI | rendered screen measurement via ui-refine-loop; accessibility/code guidelines as scoped supporting review; new product design via biz/product design or frontend-design | confusing guideline compliance with product design quality; default continuous loops |
| Next | choose the already selected applicable Next.js knowledge owner (dev-nextjs, next-best-practices or imported nextjs); cache specialist for cache-specific questions; Turbopack for bundler issues | double loading duplicate snapshots as independent evidence; applying latest behavior without installed version |
| Documents | DOCX/PDF/PPTX/XLSX according to actual editable format; report/diagram skills for narrative and visual reasoning | interpreting file generation as editing preservation or native application compatibility |
| Brainstorming | original imported skill explicitly requires approval before every implementation and sequential questions. Repository README recommends selecting components and loading on demand. Conflict is unresolved if installed together; preserve original and do not automatically enforce its hard-gate on unrelated authorized edits | silently replacing user preferences or rewriting imported original; claiming compatibility without runtime test |
| Session distill | repeated-session proposal only, creator/estimator for authorized skill work | automatic memory, harness, hook or scheduler changes |
| Search | find-skills for discovery, web-browse for source acquisition, lite-research for explicitly scoped research workflow | installation without scope authorization; treating repeated citations as independent sources |

The selected boundaries are grounded in inspected entrypoint text and README. They are proposed interpretation notes, not changes to frontmatter, harness, trigger or authority.

## Actual narrow counterexamples
Re-executed 51 original named checks (10+14+16+11) in V8; all passed. However, original toy models accepted empty critical/check arrays via every(), used upper middle instead of averaging an even-sized median, and permitted a known label with no evidence IDs. New [contract examples](../../staging/examples/global_integration_contracts.cjs) executed 23 checks. They retain these as explicit counterexamples and illustrate bounded alternatives. The alternatives are not production routing, authorization or model-grounding validators: valid evidence ID is not proof of semantic support, required gate sets must be defined independently, and review candidate is not acceptance. No originals changed. [Execution results](result.json).

## Next integration gate
Use an authorized local checkout and actual installed-path mapping. Verify companion selection under real tasks, protected original/license hashes, precedence conflicts, duplicate names, conditional tool availability, and no unapproved registration; evaluate actual A/B/C outputs with fresh independent contexts. No harness installation, model calls, external service calls, deployment, or acceptance in this batch. Historical source claims remain subject to existing source-provenance policy; no external source re-verification here.
