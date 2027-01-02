# W5-D4 / W5-D5 UI and quality decision contracts
2027-01-02 KST · base 9e2f0a971aaf17a3240a2ca35bc5fbb6fdb65e53
Reviewed the primary SKILL.md anti-pattern sections and loaded existing v2 specialist references for 16 skills. Updated body guidance and existing reference paths; no new routing metadata or install changes. Existing legacy evidence/scripts, full v2 workpack questions and cross-document audit remain open.
## D4
- CSS/Tailwind: intrinsic min-size, flex/grid constraints, static class detection and source scope.
- Vue: async error/loading ownership, watcher cleanup and lifecycle.
- Flutter: platform differences in compute, frame costs and state/resource ownership.
- React Native: virtualization/identity and actual memo/measurement trade-offs.
- Electron: IPC sender frame and capability boundaries.
- Browser extension: Chrome 148 Promise listener support with version exceptions, storage/lifetime.
- Data visualization: denominator, missingness, baseline and chart choice.
- Geo/maps: axis order, projected units, antimeridian, provider policy.
## D5
Testing/TDD: behavioral oracle and mutant counterexample, distinguish actual red from setup failures, avoid blanket coverage/iteration gates. Performance/load: denominator, tail distribution and dropped iterations. Review/refactoring/legacy: risk and evidence, behavioral change boundaries, reversible seams. Error logging: field allowlist, context and durable audit separation.
## Sources
Consulted retrieved official documentation excerpts: Tailwind source detection, Vue watchers, Flutter isolates, React Native FlatList configuration, Electron security, Chrome messaging and browser namespace transition, RFC 7946, PostGIS ST_DWithin, Grafana k6 open/closed models and dropped iterations, OpenTelemetry logs data model. Direct source URLs in skill references. This is targeted verification from retrieved excerpts, not a full upstream documentation audit.
## Executed
Python 3.13.5, Chromium 144.0.7559.96 with Playwright, pyproj 3.7.2. Eight tests passed (1.989 s), fixture git blob 0930a0f3a0afa331d233557b66742665e4054a15. Actual browser layout and JS, actual CRS transformation, and deterministic numeric/oracle examples. [Reproduction](../pilots/w5-ui-quality-contracts/README.md).
## Not run
Actual Vue/Tailwind build, Flutter/RN device, Electron/MV3 extension, chart UI/user evaluation, PostGIS/routing, k6 and application load, actual logging exporter, real PR/refactor/legacy migration, full source/workpack audit, installation and independent A/B/C or holdout. All 16 rows remain AUDIT_IN_PROGRESS; no claim of full skill acceptance or measured model uplift.
