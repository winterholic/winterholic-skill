# W4-B trading contracts — public development fixture
2027-01-01. Synthetic arithmetic and negative controls only, not historical prices, investment recommendations, or broker orders.
Run from repository root with POSIX shell:
```sh
PYTHONPATH="stock-experts-skills/stock-execution/scripts:stock-experts-skills/stock-intraday/scripts:stock-experts-skills/stock-momentum-runner/scripts:stock-experts-skills/stock-pattern-theory/scripts:stock-experts-skills/stock-swing/scripts:stock-experts-skills/stock-trend/scripts" python docs/refactoring-plan-v3/pilots/trading-contracts/test_contracts.py
```
Actual Python 3.13.5 local flat directory tests 9/9 PASS. Identical source hashes confirmed. Repo-layout command not separately run.
- Buy target 100 shares at decision 10, fill 60 at 10.2, mark 40 at 11, fee 1: 53/1000=530bp. Sell counterpart -510bp with same positive fee. Zero-filled/fully-filled missing irrelevant price supported. Invalid side/fraction and impossible assumed daily capacity rejected.
- Binary expectancy 0.55*8−0.45*4−0.8=1.8, break-even .4. Break-even above 1 means no feasible probability under this model, not a percentage to clip.
- Equal OHLC (100,108,94,104) can contain high before low or low before high; different first barrier outcomes. Synthetic gap 100→85 loses 15 despite planned stop 92. Signal at close 110, next eligible open 140; no same-close assumption. No full simulator, market path or actual fill.
- Low-price Fibonacci 0.01→0.02 yields 0.015 at 50%; no pre-rounding. Swing missing input None, fractional price and configurable stop distance retained. Trend mismatched lengths rejected, zero prior volume unknown. Length alignment alone does not prove same calendar timestamps; caller checks.
- Runner missing dilution data yields unknown rather than low score; long stop direction, Decimal sizing with unlevered cash cap, negative volumes guarded. Fixed scoring weights and ADR comparisons uncalibrated. Sizing assumes full account cash available, no existing exposures/fees/borrow; actual fill and losses not bounded.
Compatibility: old stage '돌파유효(거래량>1.4x)' replaced with volume-only key; legacy '30주MA' and '손절(-7.5%)' labels retained (actual custom window/stop value may differ; use caller parameter/actual stop_pct). Several output labels, no-data and invalid-input behaviors changed; downstream consumers not audited. No complete validation of type/overflow/precision/ticks or external consumers. No actual market replay, historical universe/costs, live execution, alpha or independent evaluation.
