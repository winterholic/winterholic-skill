# Phase 2 — actual Office/PDF fixture execution
Baseline 607da630a00665dfe7a10cfb7624120e7cb16cee. Ran the exact Git-blob-matched original lab generator (cc289c1e5eccd8608e27ca443d28dd5cf5efd4c6) in an isolated directory. Four actual files produced. Read [result.json](result.json) for observed outputs, environment and SHA-256s (not a promise of deterministic file bytes). The files themselves and render PNGs are not committed.

| Artifact | Actual result | Remaining limitation |
|---|---|---|
| DOCX | Readable 2 heading styles, table value 100, header preserved in file; 2 pages rendered | Native Word, editing/relationship preservation and full-resolution independent review pending |
| PPTX | 3 slides, table value 100; all 3 rendered | Native PowerPoint, complex masters/notes/animation and independent presentation evaluation pending |
| PDF | 1 page rendered and required text present; raw extraction interleaves left/right columns | Reading-order reconstruction needs layout-aware inspection; OCR/forms/redaction not tested |
| XLSX | Original formula XML present; original caches blank; imported values null; same formulas re-entered in-memory yield 10 and 5 in artifact_tool | Native Excel recalculation/compatibility, final cached-file output and visual sheet review pending |

Rendered DOCX/PPTX/PDF montage inspected: no obvious clipping or overlapping text at montage scale. These are deliberately simple fixtures, not examples of professional visual quality. Do not label this a full-resolution visual acceptance check. Spreadsheet render produced but not visually reviewed. No production or user files touched. Original generator is preserved.

## Reproduce
In a disposable directory run the existing generator. Run `python /path/to/verify_office_examples.py generated --reevaluate` with the documented dependencies. The packaged verifier reproduces the observed inline verification logic; the exact newly packaged file has not itself been rerun yet. Render DOCX/PPTX and PDF separately using authorized local renderers. For the PDF compare raw extraction with the visible left/right columns. The blank formula cache is an observed property of the original output, not a formula syntax failure.

## Follow-up
Maintain distinction between package validity, actual execution, semantic correctness, visual review, target-application compatibility and independent skill effect. Extend fixtures with edits to existing documents, complex layout/relationships, recalculated workbook and PDF layout reconstruction. Companion activation and all A/B/C evaluations remain pending. No status promotion or main merge.
