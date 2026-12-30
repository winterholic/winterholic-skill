# P-A — purpose-specific composition, actual static render pilot

Baseline 25af5e64e25593f04dc36bdab0715347dab5a99c. [Generator](../../staging/examples/pilot-a-design/render_design.py) creates 8 SVG/PNG pairs in a caller-selected directory. Two actual iterations ran with CairoSVG 2.8.2 / Pillow 12.3.0 and local fontconfig. No fonts or binary artifacts committed. Exact final script blob and rendered file hashes are in [result.json](result.json). This is a static visual specimen, not a working site.

## Brief and decisions
- **FIELDWORK / OPERATIONS:** repeated comparison across 20 invented transaction records, two explicit status classes requiring attention, one missing amount and one known zero. The known total is 1,450,149 KRW, 12 cleared / 4 review / 4 failed. Desktop gives each attribute a stable reading column and right-anchors amounts. Below 600 px each record becomes a two-line reading group, retaining ID/date/state/value. Flat row separators mark data units rather than decorative panels. Missing amount is labelled, never converted to zero. Korean record labels are retained; English interface is intentional for this synthetic study, not full localization.
- **SOLSTICE / NOTES:** fictional, deliberately separate emotional product brief. Editorial serif display, warmer paper, restrained vector illustration of a keepsake and a single high-salience action. Desktop uses an asymmetric two-column composition; narrow layouts put the artifact first and move the promise/action below. Three concrete steps clarify the action and explicit privacy intent. The text is a design proposition, not a deployed privacy policy or verified feature.
- The two briefs intentionally differ. Do not compare their metric outcomes or claim a controlled A/B test. Use the ledger's same data across four widths to study adaptation. Existing table/card interaction lab remains a separate unexecuted browser task.

## Actual render results
| Width | Ledger | Story |
|---:|---|---|
| 320 | 320 × 1855, 20 records | 320 × 875 |
| 390 | 390 × 1855, 20 records | 390 × 875 |
| 768 | 768 × 1120, 20 records | 768 × 940 |
| 1440 | 1440 × 1120, 20 records | 1440 × 810 |
- 9 explicitly selected foreground/background pairs have calculated contrast ratios >= 4.5 (lowest 5.604). Not whole-screen accessibility or WCAG conformance.
- 488 approximate text-width/baseline checks ran during final render (92+92+116+116 ledger, 18×4 story); declared row-ID sequences match the 20 source records at each ledger width. These checks are not exhaustive collision or clipping detection.
- Two final contact sheets inspected (desktop downscaled, mobile ledger excerpts, both intermediate widths); no full-resolution every-pixel inspection or independent critique.

## Iteration and critique
Initial output used an excessively wide desktop comparison span, the ambiguous label “Needs review” for both review and failed records, and a mobile editorial composition with excessive unused lower space. Second iteration constrains desktop content width, shifts the date column, labels attention with explicit status breakdown, gives each story step concrete explanatory copy, and reduces unproductive lower height. This is author's visual critique, not observed user preference or measured task improvement. 
Residual limitations: desktop ledger remains intentionally low ornament and lacks functional filters, sorting and selection; the story illustration is stylized/simple, not premium final artwork. Mobile ledger is long (1,855px) and a real product must test prioritization/search and repeated comparison. Story's 320px footer is close to the final step; verify wrapping, long translated text, browser zoom and actual type weights before production. Hardcoded summary labels in this fixed fixture must become derived counts in a real app. Static palettes are implementation examples, not a validated exchange format or a runtime token system.

## Transfer to real product
Do not implement a universal rule “remove cards” or “always use editorial serif”. A comparison task benefits from common baselines; independent decision objects may need bounded surfaces. A narrative screen earns negative space through pacing and an observable product promise; if the result is abstract, users still need concrete product examples. Use semantic tokens for roles, not a fixed number of main/support colors. Assess visual hierarchy and actual interaction independently. Check equal information, read/compare tasks, focus order, text enlargement, translated content, state recovery and click targets in a real browser next. Independently blinded A/B/C, user testing, actual dynamic responsive behavior, semantic HTML and release readiness are NOT_RUN. No change to trigger, routing, registration or acceptance.
