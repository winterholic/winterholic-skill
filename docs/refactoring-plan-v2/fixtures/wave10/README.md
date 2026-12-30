# Wave 10 executable development fixture
Run: python docs/refactoring-plan-v2/fixtures/wave10/check.py
Requires Python, Playwright and Chromium; CHROMIUM_PATH overrides /usr/bin/chromium. Isolated local static HTML only; no network or real user data.
Observed 2026-12-31: Python 3.13.5, Playwright 1.57.0, Chromium 144.0.7559.96; 6 unittest methods passed in 3.424s. Executed source git blob: 964abea09288aa433a4aa3ef6ab5be84a11810a6.
- 390/768/1440 viewport layout + three forced overflow negative controls.
- Record identity and status after editing/reordering/removing.
- Keyboard tab, visible outline and Enter activation.
- Independent ordering + multiset oracle rejects a duplicate-dropping implementation.
- Started vs target load accounting and safe structured log allowlist.
Scope: plain HTML/CSS/JS, not React/Vue/Next/Tailwind runtime or compiler, no device/extension/Electron test. Keyboard checks are partial; focus restoration after removing a row, zoom, assistive technology, visual design quality and full accessibility conformance are NOT_RUN. No real load/performance measurement, mutation framework, distributed logging, real project code review, independent skill A/B/C or holdout. Fixture uses synthetic data.
