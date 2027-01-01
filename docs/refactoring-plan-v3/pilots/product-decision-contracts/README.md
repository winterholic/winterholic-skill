# Product decision contracts — development fixture
2027-01-01. Actual Python + SQLite in-memory tests on synthetic rows only. Six unittest cases pass.
Reproduce from root:
`PYTHONPATH=biz-experts-skills/biz-product-analytics/scripts:biz-experts-skills/biz-product-manager/scripts python docs/refactoring-plan-v3/pilots/product-decision-contracts/test_contracts.py`
Local adjacent files used, repo-layout command not independently executed; exact Git blob hashes 20bfae7fb1e6725b1401d532e22d82a929a11df3 / cae3cd8b01e81b3f5d175ecda8266b7d7b19176a / df51a0a58b3bdc07593ce45645862af5b58c6d6f.
- Retention [100,0,0,0,0] is descriptively flat at zero, not healthy; last three deltas now actually checked. Noninteger, out-of-range and nonfinite counts rejected. Caller supplies mature fixed-cohort counts; no timestamps or censoring inference. Stickiness with MAU zero is N/A.
- RICE rejects invalid inputs and score overflow, ties/sensitivity 400/400 and 200. Confidence is a scoring judgment, not a calibrated probability. Mandatory obligations not ranked solely by score.
- Real SQLite query: order amounts 100,100,200; one-to-many item join yields 500; SUM(DISTINCT amount) yields 300; source/EXISTS grain gives 400.
- Assignment 100/100, observed 100/80; approximate Pearson chi-square 2.2222, p=.136037. Known missing observations despite not significant at .05: no-SRM flag is not proof of validity. Fixture is constructed, not randomized experiment, no causal result.
- Starting account revenue 60+40, ending 80+15 and new account 100: NRR .95, GRR .75 using capped per-account end value. No actual billing, FX or reactivation policy.
CLI output changed, old import functions retained; downstream compatibility not audited. No actual user research, independent model evaluation, production data or business outcome.