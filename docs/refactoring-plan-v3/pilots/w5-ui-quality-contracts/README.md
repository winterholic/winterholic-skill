# W5-D4 / D5 shared UI and quality probes
Run from the repository root:
`python -B -m unittest discover -s docs/refactoring-plan-v3/pilots/w5-ui-quality-contracts -v`
Requires Python, Playwright, pyproj, and Chromium at /usr/bin/chromium (adjust the fixture executable path for other hosts). Browser runs against locally authored in-memory HTML/JS, no external sites, secrets or production data. The --no-sandbox flag is for this isolated fixture environment, not production or untrusted pages.
Tests: real CSS flex/grid overflow counterexamples, deterministic browser JS async result ownership, CRS roundtrip and dateline distance, weighted ratios, arrival accounting, boundary mutant rejection, synthetic log allowlist. Browser tests do not exercise Vue, Tailwind compilation, Electron, MV3, Flutter or RN. Arithmetic and state-model tests do not prove product performance, security, or framework integration.
