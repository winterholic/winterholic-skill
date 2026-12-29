# W4 — remaining DEV specialties, 2026-12-29 KST

Parent 89416843376f73dbcb4ed15a74ffe9790ffbaa50. 30 existing DEV entries and 30 original advanced references. Initial implementation only: VERIFICATION_PENDING. The full 92 existing DEV entries now have an initial implementation in this branch, subject to post-commit inventory checks. Existing frontmatter and old reference/script files retained. Entry files fetched and identity, core creed, reference routes inspected, not every existing reference or script audited. The new reference is explicitly routed from the creed and reference list. Previous overgeneralizations elsewhere in old bodies or references may persist.

## Changes
| Skill | Added judgment |
|---|---|
| algorithms | operation mix, complexity, independent oracle and edge cases |
| auth | identity vs object permission, session lifecycle and defensive evidence |
| bot building | event ownership, user-visible progress, consent and bounded permissions |
| browser extension | worker lifetime, state recovery and permission boundaries |
| computer vision | task metrics, coordinate transforms, latency and dropped-frame semantics |
| cron scheduling | calendar, expected coverage, duplicate/missed work and recovery |
| cryptography | security properties, vetted libraries and key lifecycle |
| CS fundamentals | OS resource models, durability and observations |
| data analysis | grain, weighted aggregation, missingness and selection |
| data viz | encoding, tasks, density and uncertainty |
| dependency security | inventory, artifact provenance and defensive remediation |
| DNS/domain/email | record changes, sender authentication versus delivery |
| Electron | process lifetime, trust boundaries and packaged app |
| error logging | event semantics, diagnosis, privacy and cost |
| geo/maps | CRS, axis order, distance and uncertainty |
| Git | object/reference semantics, integration and local recovery limits |
| IoT | device requirements, physical safety and offline recovery |
| math/stats | estimand, assumptions, uncertainty and effect size |
| ML | independent splits, leakage, baseline and deployment contract |
| notification | attention, consent, provider receipt and delivery |
| open source license | actual artifact rights and distribution obligations |
| payments | ledger, currency, state, duplicate and reconciliation |
| privacy compliance | purpose, retention, deletion evidence and legal uncertainty |
| realtime | state convergence, snapshot/cursor and reconnect |
| regex | text semantics, bounded matching and safe validation |
| SEO/analytics | crawl/render/index, measurement and attribution limits |
| tech writing | reader intent, four documentation modes and executable examples |
| web scraping | authorized collection and destination quality, no bypass |
| web security | defensive requirements, evidence, owned isolated tests |
| Windows PowerShell | version-specific object, encoding and error semantics |

Security-related additions deliberately cover defensive design/authorized own-system review; no third-party exploitation, scanning, bypass, malicious packages, or attack workflows added. No actual credentials or user data. No live payment, messages, scraping, hardware, or operational changes.

## Initial source observations
Official search excerpts inspected 2026-12-29; not full-text research, rights audit, or version matrix. 
- [Chrome extension service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle/): worker can become dormant; state and version-dependent behavior.
- [Electron security](https://www.electronjs.org/docs/latest/tutorial/security/) and [context isolation](https://www.electronjs.org/docs/latest/tutorial/context-isolation/): trust boundary and isolation.
- [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls) and [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html): preprocessing leakage and independent testing.
- [Git reflog](https://git-scm.com/docs/git-reflog) and [maintenance/recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery.html): local ref history and garbage collection limits.
- [Google JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics): crawl/render/index and canonical consistency.
- [Microsoft PowerShell encoding](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-7): encoding/BOM differences across versions and cmdlets.
- [Raspberry Pi hardware](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) and [getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html): actual board power and storage requirements.
- [RFC 9309 HTML](https://www.rfc-editor.org/rfc/rfc9309.html): crawler rules do not constitute access authorization.
- [SPDX License List](https://spdx.org/licenses/): license identifiers, texts and expressions.
- [Diátaxis](https://diataxis.fr/): four distinct reader needs and documentation forms.
Other references in this batch are original domain synthesis and illustrative contracts, not newly verified original literature. Specific legal obligations, current vendor versions, official payment provider events, security standards and actual device behavior require separate source verification. No external asset copied.

## Executed synthetic fixture
The exact runFixtures function embedded into staging/examples/remaining_dev_contracts.js was executed in the available JavaScript execution environment before committing. Output:
```json
[
  {
    "name": "top_k_matches_sort_oracle",
    "status": "PASS"
  },
  {
    "name": "weighted_aggregation",
    "status": "PASS"
  },
  {
    "name": "letterbox_coordinate_roundtrip",
    "status": "PASS"
  },
  {
    "name": "scheduled_coverage_not_execution_count",
    "status": "PASS"
  },
  {
    "name": "group_split_and_as_of",
    "status": "PASS"
  },
  {
    "name": "synthetic_payment_ledger",
    "status": "PASS"
  },
  {
    "name": "realtime_resume_gap_and_duplicate",
    "status": "PASS"
  },
  {
    "name": "unicode_normalization_contract",
    "status": "PASS"
  }
]
```
Eight groups passed (top-k includes 35 input/k combinations). The tests verify narrow illustrative arithmetic, state and text contracts only. No real ML training, database, scheduler, payment, actual UI/render, network, browser extension, Electron, device, legal or security compliance validation. The Node CLI invocation itself has not been executed. No independent A/B/C model comparison, supervisor, sealed holdout, full reference audit or actual installation.

Cumulative: 112 existing initial implementations + 12 staged candidates = 124/266 planned work items. DEV initial implementation 92/92. 142 untouched, accepted 0. Next: BIZ remaining 36 and other groups; independent evidence and deeper literature/real artifacts remain required. No main merge or activation.
