# W4-A real filings and financial arithmetic — public development case
2027-01-01. Historical fixed fiscal year FY2025, NOT current valuation. No stock price, buy/sell signal, trading simulation or investment advice. Real issuer consolidated financial statements manually transcribed; synthetic tests are explicitly separate. Microsoft FY2025 annual report https://www.microsoft.com/investor/reports/ar25/index.html income/balance/cash flow/equity statements. All amounts USD millions except per-share:
| Metric | FY2024 | FY2025 |
|---|---:|---:|
| Revenue | 245122 | 281724 |
| Operating income | 109433 | 128528 |
| Net income | 88136 | 101832 |
| CFO | 118548 | 136162 |
| Cash additions to PP&E | 44477 | 64551 |
| Common dividends paid | 21771 | 24082 |
| Diluted EPS USD | 11.80 | 13.64 |
| Declared dividend/share USD | 3.00 | 3.32 |
| Current assets | 159734 | 191131 |
| Total liabilities | 243686 | 275524 |
FY2023 diluted EPS 9.68. Real computation: FY23–25 EPS CAGR 18.705135%; FY25 EPS growth 15.593%, cash FCF proxy CFO minus cash additions to PP&E 71611 vs 74071 (−3.321%); FY25 dividends paid/NI 23.6488%, FCF proxy/paid dividends 2.97363x. Declared DPS/diluted EPS 24.3402% is a different ratio. NCAV proxy −84393, not liquidation estimate or valuation verdict. CFO minus cash PP&E excludes noncash leases/acquisitions and is not FCFE/FCFF or maintenance-only owner earnings automatically. Do not infer actual ROIC without matched NOPAT and consistent invested capital or use zero net debt/interest placeholders as factual: test uses 0 ONLY to exercise coverage API, no actual interest/net debt assessment.
Adobe–Figma: September 15, 2022 announced; December 17, 2023 termination agreement, publicly announced December 18; Adobe 2023 10-K https://www.sec.gov/Archives/edgar/data/796343/000079634324000006/adbe-20231201.htm records December 20 payment of USD1bn termination fee, FY2024 Q1 operating expense. https://news.adobe.com/news/news-details/2023/adobe-and-figma-mutually-agree-to-terminate-merger-agreement — regulatory path uncertainty. Figma then private; not a listed-target spread backtest or pre-event probability estimate. No hindsight use for simulated trade.
## Reproduce
From repo root (POSIX shell):
```sh
PYTHONPATH="stock-experts-skills/stock-garp/scripts:stock-experts-skills/stock-growth/scripts:stock-experts-skills/stock-quality/scripts:stock-experts-skills/stock-dividend/scripts:stock-experts-skills/stock-special-situations/scripts" python docs/refactoring-plan-v3/pilots/investment-contracts/test_contracts.py
```
Actual Python local 8/8 tests on identical five script blobs plus test source (flat local fixture, repo layout invocation not separately executed). First EPS expected constant inaccurate by .000199pp, corrected to 18.705135 after recomputation and all tests passed. Invalid PEG/negative or zero denominators, missing reverse DCF bracket, overlapping yield bands, no dividend, rank ties/duplicate identifier and mutation, event probability/term guards, actual filing arithmetic. API positional names retained; output labels and invalid behavior changed, PEGY now needs positive growth, smoothed EPS excludes any nonpositive year, rank uses competition ties and unranked rows, legacy dps_total is total payout. Consumers not audited. Numeric type/overflow and missing None handling across all interfaces not exhaustive. No historical price/data vintages, automated extraction, survivorship/costs/PIT backtest or independent evaluation. Existing deepvalue calculator unchanged; NCAV arithmetic here independent test, not imported deepvalue test.

## Follow-up regression
Competition ranking uses two sorted rank maps (O(n log n), rather than pairwise counting O(n²)), ties share rank and subsequent positions skip tied counts. Added 2/2/6/unranked assertion; actual 8/8 suite rerun PASS. Latest magic_formula.py and test_contracts.py Git hashes bd0ad9b1ac55d1ff2b32620a0d94e77174e54fec / bdb7eea40d4a016cf3ffdde7ca84d0a0edb61970. No measured large-universe performance benchmark.
