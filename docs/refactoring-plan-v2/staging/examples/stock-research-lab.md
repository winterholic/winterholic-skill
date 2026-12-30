# Stock research lab — synthetic and point-in-time design
All quantities in the two fixtures are invented. Run stock_fundamental_contracts.cjs and stock_quant_market_contracts.cjs with Node. The executed JS assertions validate narrow arithmetic/explicit inputs, not alpha or strategy performance.

## Required real research packet
- Data: source, license, symbol history, corporate actions, delisting, venue/session, timezone, currency, event time, publication time, actual availability, revision, missingness.
- Method: fixed hypotheses, intended horizon, decision timestamp, eligible universe at that point, baseline, sample selection, model/label definitions, all attempted configurations, holdout.
- Economics: realistic fill limitations, costs, spreads, taxes and FX if applicable, borrow and liquidity, turnover, unfilled quantity, gap/halt, mark-to-market and drawdown.
- Validation: replay time ordering; compare gross/net, complete/ambiguous/unfilled; assess independent periods and regimes with appropriate uncertainty. Never use present-day membership or latest revisions to reconstruct historical decisions without justification.
- Review: independent A/B/C with same data and instructions, blinded scores of correctness, uncertainty, counterexamples, missing data, evidence and role boundaries. Averages cannot erase critical future leakage or unsupported fill assumptions.
- No live order submission, actual customer positions, market manipulation, or claims of real performance. Real source data, full originals and domain expert review remain pending.

## Counterexamples to require
Fundamentals: cheap but unrecoverable asset, high yield with negative residual cash, EPS growth from reduced shares, low incremental ROIC, stale macro revisions, concentration masked by index, failed corporate event, rising correlations.
Quant/market: partial fill, same OHLC opposite intrabar paths, future feature and overlapping label, registration versus actual issue, unconfirmed pivot, unscored forecast, nonstationary spread, gap loss, hedge expiry costs, close signal and next fill difference.

## Phase 2 execution follow-up
The two original functions were rerun, and `stock_replay_lab.cjs` adds an actual synthetic point-in-time / event-accounting replay, not a market strategy. See [audit](../../evidence/phase2-stock-replay-20261230/audit.md) and raw result. Original source verification and real market data remain pending.
