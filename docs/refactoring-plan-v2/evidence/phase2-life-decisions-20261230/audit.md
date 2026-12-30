# Phase 2 — LIFE decision counterexamples
Baseline 0dde8862f53e9fcc6ef5f8605e1aa0937f5444b1. Existing three function bodies rerun: 36 named assertions. New [life_decision_replay.cjs](../../staging/examples/life_decision_replay.cjs) executed in V8: 35 checks. [Results](result.json). No actual person or live decision was evaluated.

## Observed evidence
- Manually labelled answer audit: compound urgent circumstances retain separate obligations, immediate assistance must be first for the explicit immediate-danger label, missing safety facts cannot support reassurance, actions and outcomes cannot be claimed without evidence. No natural-language risk detection or clinical validation. The answer review does not replace emergency instructions, professional judgment or the existing harness.
- Fictional policy evidence: mismatched jurisdiction/subject, future effective or expired period, unverified exceptions, missing context and search-only excerpts are not accepted as case-specific proof. Complete metadata yields review candidate only.
- Benefit case: all hypothetical conditions met does not mean approved; unknown, known failed and reported official decision remain distinct. No real eligibility rule encoded.
- Loan: same invented principal 12m KRW. 12 months at 6% vs 24 months at 4.5% plus upfront 200k fee: monthly payment 1032797 vs 523774, total paid 12393566 vs 12770570. Longer term reduces monthly amount but increases total under stated assumptions. No actual product quote or recommendation.
- Budget: annualized surplus 70 (10k KRW), but a lump-sum expense creates first-month negative cash under an opening balance of 20. Negative balance represents funding gap, not feasible spending. Compare timing and amount.
- Comparable quote: base 60 vs 75 can become 85 vs 75 for the same declared scope. Unknown exit cost or differing horizon yields null, not zero. Not actual shopping quotes.

## Source verification
[source-recheck.tsv](source-recheck.tsv) records two actual visible search excerpts, checked 2026-12-30. Bokjiro direct open failed; no full-page reading or current benefit rules claimed. FSC visible posting date is 2025-09-29; older notes using 2025-09-26 conflated the attachment filename with the page posting date. A historical guidance document does not establish all current procedures. Existing phase2 integrity provenance policy still applies. All other older sources remain unverified in this round, including precise legal citation applicability, actual medical guidelines and financial rules.

## Reproduction and limits
Run the three existing scripts and node life_decision_replay.cjs; actual run executed functions in V8. Need independently authored scenarios and actual response outputs, blinded professional assessment where appropriate, source applicability and currentness audit, and real-world practical artifacts. No claim of validated medical/legal/financial advice, actual eligibility, diagnostic sensitivity, real repayment, user outcome, or independent skill effect. No status promotion or activation.
