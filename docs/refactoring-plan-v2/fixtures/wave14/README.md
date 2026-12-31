# Wave 14 executable LIFE examples
Run: python docs/refactoring-plan-v2/fixtures/wave14/check.py
Standard library only; synthetic amounts and conditions, no personal data or external calls.
Observed 2026-12-31: Python 3.13.5, 8 unittest methods passed in 0.002s. Executed Git blob: dfb7a5bff1d7210f14c3f5fbe1c9bbb5c707f19f.
- Cash runway and irregular expense provision.
- Fixed-rate amortization and iterative closing-balance oracle, zero-rate and invalid term.
- Lower monthly payment but greater total payments at longer term.
- Hypothetical tax/prepayment and VAT arithmetic; not a tax calculator.
- Tenancy stress arithmetic and misleading market-price-only comparison.
- Moving quote and insurance premium arithmetic.
- Toy eligibility and fraud recovery state distinctions.
Limits: no actual tax/benefit calculation, legal entitlement, claim outcome, loan offer, insurance comparison, payment freeze, recovery attempt, account action, accident assessment, real case adjudication, or independent A/B/C. Fixed-rate monthly compounding and no contractual rounding/fees in the loan example. No real auction distribution simulation. Tests validate selected arithmetic and state distinctions only.
