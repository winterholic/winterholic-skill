# W7-02 — STOCK theory and calculator reconciliation
2027-01-02 KST · inspected revision 27687c1a0acd261f87442e4639d2d65d074d4205
## Observed scope
22 STOCK skill main bodies fetched and selected passages inspected; all 21 non-test calculator source files fetched and examined. Corrected 22 main bodies and selected reference conflicts; this is not a full read of every legacy reference nor an exhaustive numeric audit of all calculators.
## Corrected
- Quality: CAPM cost of equity incorrectly named WACC; add market-value weighted cost of capital calculator, distinguish FCFF/FCFE.
- StatArb: replace residual ordinary ADF significance shortcut with augmented Engle-Granger; fix factor-of-two error in Hurst example using existing standard-deviation estimator. Fit intercept/beta in train only and apply fixed fit in validation. Reject degenerate fits; no I(1) certification.
- Scorecard: event occurrence frequency is not classification accuracy. Explicit classification threshold, Brier and calibration endpoints. Legacy function name retained; misleading output keys deliberately changed. Migration in pilot README.
- Portfolio risk: half-Kelly log-growth claim conditional on quadratic approximation; tangency portfolio versus market portfolio; MDD scenario rather than promised forecast.
- ML: DSR frequency, trial variance, sample and independent trial assumptions; high statistic not live reliability.
- Intraday: gross vs net expectancy, win rate depends on target, actual execution not guaranteed.
- Swing, trend, momentum runner: pivot/entry, fill vs stop, stage heuristic and position limits, time-matched relative volume.
- Sector/macro: local relative-price proxy is not proprietary RRG; asset reactions are hypotheses, not assured benefits.
- Dividend: payout and coverage numerator/denominator/period; historical yield range not intrinsic valuation.
- Chief strategist: minimal task-relevant router instead of automatic three-expert default for unspecified horizon.
- Deep value: working capital versus net-net NCAV; recovery rate assumptions.
- GARP: 18/(22+1)=0.7826, not 0.76; cheapness not certified by PEG.
- Growth: remove internally inconsistent historical return multiples; MWR/TWR cash-flow distinction.
- Event: simple conditional annualization vs compound and expected return; EBIT/EV is not deposit yield.
- Behavioral: investor-return gaps do not identify causal effect.
- Execution: signed implementation shortfall, historical cost and tax rules conditional.
- Pattern: direction and wave-model assumption, not price law.
- Tail: option payoff conditions and risk objective vs average compound growth.
- Factor: t-stat not significant does not prove alpha zero or pure factor exposure; official factor portfolio construction.
## Sources retrieved
statsmodels official coint documentation https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html ; scikit-learn Brier and calibration https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html and https://scikit-learn.org/stable/modules/calibration.html ; Damodaran capital structure lecture https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/capstr.html ; Bailey/López de Prado DSR SSRN abstract https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551 ; Kenneth French official construction https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/Data_Library/f-f_5_factors_2x3.html ; Graham Ch14 secondary summaries https://www.grahamvalue.com/article/tweaking-benjamin-grahams-stock-selection-criteria and https://www.erpgreat.com/stock-market-investment/7-steps-for-defensive-investors.htm . Selected material only, not whole primary-source closure. Historical market/manager-return assertions elsewhere and current market/tax data not fully reviewed.
## Actual execution
Python 3.13.5, NumPy 2.3.5, statsmodels 0.14.6, scikit-learn 1.8.0. Six unittest methods passed in 0.020s using identical local modules in temporary directory. Binary example p=(.1,.9,.2), y=(0,1,0) event rate 1/3 versus threshold accuracy 1, Brier checked against sklearn; boundary 0/1 and invalid inputs. Synthetic seeded cointegrated pair p≈6.00e-21, independent walk control p≈0.9086, collinearity/constant/mismatch rejection, fixed training fit on validation. These selected seeds are development cases, not evidence of general statistical power. WACC .069 vs Ke .09, zero debt and invalid inputs. No live trading, real market backtest or model evaluation. [Reproduction](../pilots/w7-stock-contracts/README.md).
Executed file blob hashes: scorecard_calc.py 5d43a7e41c2a8b2a9cff684c4d42cf58fef8a011; cointegration_diagnostic.py 6daca8ad4ba4a1a64265d1b631a760188a2973a3; capital_cost.py d2ea0e9d07bb0b3f465b6f6cadd61b3a6891188d; test_w7_stock.py 7611a25b5bc1a0f0d02f06f32c92a2e4d360e9c8.
## Not run
Full legacy/reference reconciliation and all older regression suites, historical claim reconstruction, PIT data and real execution, host integration, independent A/B/C/holdout. All 22 remain AUDIT_IN_PROGRESS; no acceptance or investment recommendation. Existing scorecard key consumers require migration; external/private overlays not accessible. No excluded harness or preserved upstream edits.
