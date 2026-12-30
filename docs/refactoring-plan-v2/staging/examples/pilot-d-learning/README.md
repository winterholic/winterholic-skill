# P-D spreadsheet learning study
Run `python learning.py ./out` with artifact_tool available. It generates a separate three-sheet practice workbook (no embedded solution formulas) and six-sheet solution workbook, preview and result JSON. See [observed evidence](../../../evidence/phase3-pilot-d-learning-20261230/audit.md). These are educational synthetic records, not an official exam or native Excel compatibility test.
## Teaching and feedback
**Objective:** distinguish observed numeric zero from missing, aggregate only the known amounts, and explain denominator and conditional-group semantics. Prerequisite: select cells, enter formulas, read blank cells and group labels.
- Beginner: use a worked demonstration on one cell (COUNT of a numeric cell gives 1, an empty cell gives 0). Complete remaining flags and tasks 1–4. Compare totals and observation counts separately. Hint: do not count all record IDs as known numbers.
- Advanced: attempt tasks 5–7 first if fundamentals are secure. Compare SUMIF with per-row conditional additions, hold the selected group reference constant, then change it to East. No observed numbers is not an observed mean of zero. Fixed fixture ranges do not automatically expand on added rows.
- Transfer: use the different seven-record sheet and Field/Studio/Reserve groups. Explain the new range and denominator before running. This is a near-transfer exercise, not an independent holdout or delayed-learning experiment.
## Scoring and corrective prompts
One point per answer, 7 per scenario; numeric tolerance 1e-7 in this toy dataset, explicit text for no observations. Score separately for original, changed-input and transfer cases. Fixed value once is not formula proficiency. Check the source formula separately if a method is a required learning objective. Feedback by observed error (not a diagnosis):
| Observed answer | Feedback and next attempt |
|---|---|
| Counts all six records as known | Look at the two missing amounts. What does a numeric COUNT measure? Try a new group with one blank. |
| Counts empty as zero | Compare A03 and A04; only A04 has a recorded zero. Re-run with one blank replaced by a real zero. |
| Divides group sum by all group records | Count the group's numeric amounts, then explain the denominator. Try East with no numeric values. |
| Hardcoded original answer | Change A03 to 250; trace what inputs each formula references and re-run. |
| Formula error | Inspect whether a blank branch is returned and then added; make numeric contribution explicit without changing the observation count. |
| Missing submission or engine failure | Mark not assessed and restore the environment; do not assign a learner misconception or failing score from infrastructure failure. |
This script demonstrates an internal value scorer on known generated answer arrays; it does not ingest arbitrary learner workbooks or validate learning gains. Record hint use and independent/delayed transfer separately in a real study. Do not claim an alternate answer is wrong solely because its formula differs.
