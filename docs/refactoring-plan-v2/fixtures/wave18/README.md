# Wave 18 — executable browser and contract examples
Run: python docs/refactoring-plan-v2/fixtures/wave18/check.py
Python 3.13.5, Playwright 1.57.0, Chromium 144.0.7559.96. CHROMIUM_PATH overrides /usr/bin/chromium. Observed 2026-12-31: 6/6 unittest methods passed in 3.009s; executed Git blob 143b51e9b6eb4da4a874091171a8353842e7e425.
- Local HTML/SVG report fixture: three viewport widths 320/768/1440, local table scroll, SVG accessible name and columnheader, three deliberately broken overflow controls detected.
- Actual asynchronous UI failure then retry, visible state and evidence update only on success.
- Keyboard tab order/outline and print media CSS checks.
- Three synthetic contract tests: revision/surface mismatch, inactive/missing candidate, failed review verification and source-origin deduplication.
Limits: local fixture not the production report/diagram templates or bundled browser scripts. No visual screenshot review, actual print pagination, full WCAG audit, actual network failure or cross-browser test. No live MCP server, agent workflow, installer, task handoff replay, real review, independent A/B/C or holdout. Contract predicates do not enforce actual runtime or installer behavior. No external network or private data.
