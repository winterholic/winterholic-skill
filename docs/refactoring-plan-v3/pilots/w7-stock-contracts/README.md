# W7 STOCK — selected statistical and valuation regression
From the repository root, with numpy, statsmodels and scikit-learn installed:
```bash
PYTHONPATH="stock-experts-skills/stock-scorecard/scripts:stock-experts-skills/stock-statarb/scripts:stock-experts-skills/stock-quality/scripts" python -B docs/refactoring-plan-v3/pilots/w7-stock-contracts/test_w7_stock.py -v
```
The six local tests were executed using identical module/test files in one temporary directory. Synthetic seeded series and assumed capital structure only. Not an out-of-sample market backtest, proof of I(1), model effect evaluation or investment recommendation. Near-perfect collinearity is rejected by a numerical guard, not an economic test. The optional cointegration diagnostic requires numpy/statsmodels; existing pair_stats remains dependency-free. Legacy hit_rate_by function name remains as event_rate_by alias; misleading output keys are intentionally replaced with 사건발생률 and 실제사건발생률. Consumers must migrate key names. Classification accuracy requires an explicit threshold and is not trading performance. All thresholds in tests are development-only synthetic expectations, not independent holdout.
