# W5 — STOCK 22 initial expansions (2026-12-29 KST)

Baseline: fe0144ffe1e2fa4cc6df8c3d97c7d1a917e5b88b. W2 chief strategist included. All 22 entry files fetched; identity, rules and relevant text inspected. Each receives contextual judgment and domain-specific synthetic counterexample. Entry frontmatter and existing reference/scripts preserved; selected overstatements corrected (VaR, significance, stop fill, behavioral causality, growth price, long avoidance vs short, guaranteed net profit). Full existing reference audit, source/claim ledgers, real data and independent A/B/C remain pending. No actual trades, no installation changes, no harness changes. Existing contradictory text may still require cleanup.

## Research scope
- Investor.gov Types of Orders and order bulletin — market prices and limit execution uncertainty.
- Kenneth French 5-factor definitions — construction and universe.
- Damodaran Fundamental Determinants of Growth — reinvestment, returns and EPS dilution.
- ALFRED help — vintage and revisions.
- BIS 2016 market risk framework announcement — ES and liquidity horizon, banking regulatory context only.
Correction: the earlier implementation did not retrieve these sources. During the later W7 sub/imported pass on 2026-12-29 KST, search excerpts were actually retrieved for Investor.gov Types of Orders/bulletin, French Data Library (archives and methodology changes; exact factor-definition page not yet checked), Damodaran growth, ALFRED help and BIS 2016 announcement. READ_PARTIAL applies only to the retrieved passages, not the original implementation or complete references. See W7-20261229-source-status-correction.md. Other guidance and examples are original synthesis. No actual financial performance claims.

## Synthetic arithmetic and logic
13 equivalent expressions executed in available JS environment, all pass. The repository JS fixture groups them into 11 test cases. Node CLI itself not executed; no production scripts or independent model benchmark executed.

```json
[
  {
    "name": "asset_recovery",
    "value": 1,
    "expected": 1,
    "pass": true
  },
  {
    "name": "dividend_cash_gap",
    "value": -1,
    "expected": -1,
    "pass": true
  },
  {
    "name": "implementation_shortfall",
    "value": 182,
    "expected": 182,
    "pass": true
  },
  {
    "name": "eps_dilution_denominator",
    "value": 0.25,
    "expected": 0.25,
    "pass": true
  },
  {
    "name": "correlation_stress",
    "value": 0.2,
    "expected": 0.2,
    "pass": true
  },
  {
    "name": "merger_break_even",
    "value": 0.8333333333333334,
    "expected": 0.8333333333333334,
    "pass": true
  },
  {
    "name": "merger_expected_value",
    "value": 94,
    "expected": 94,
    "pass": true
  },
  {
    "name": "option_payoff",
    "value": 18,
    "expected": 18,
    "pass": true
  },
  {
    "name": "option_expiry_loss",
    "value": -2,
    "expected": -2,
    "pass": true
  },
  {
    "name": "sector_concentration",
    "value": 0.07,
    "expected": 0.07,
    "pass": true
  },
  {
    "name": "brier",
    "value": 0.4000000000000001,
    "expected": 0.4,
    "pass": true
  },
  {
    "name": "point_in_time",
    "value": 0,
    "expected": 0,
    "pass": true
  },
  {
    "name": "ambiguous_bar",
    "value": 1,
    "expected": 1,
    "pass": true
  }
]
```

## Cumulative
170 existing initial implementations + 12 staged candidates = 182/266 initial, 84 untouched, 0 accepted. Prior evidence reports 148 existing plus 12 staged at baseline. This is implementation coverage, not completion. Status ledger appended 22 unique rows. Next LIFE, global, workflow, sub and imported, then deep verification.
