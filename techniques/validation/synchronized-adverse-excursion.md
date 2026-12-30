# Measuring simultaneous intraday losses across open positions

Measure how much the account lost at one observable instant. A sum of individual positions’ worst losses can describe a combination of prices that never occurred together.

## Keep two loss measures

For a filled lot with signed quantity q, multiplier m, entry price p and eligible mark P, gross open profit in quote currency is `q × m × (P − p)`. The lot’s maximum adverse excursion in dollars is the positive magnitude of its most negative open profit, floored at zero. Track fills as separate lots, splitting quantities at partial exits under a declared matching rule. Once closed, a lot contributes realized cash and no further open exposure.

For the account, sort fills, costs, distributions and marks by timestamp and deterministic event order. At each completed valuation event, use only marks available then. Record mark age and the pricing convention for each instrument. Convert to one account currency. For a funded securities portfolio, equity equals cash plus signed marked holdings plus net accrued balances. For margined derivatives, reconcile variation margin and remaining unrealized gains without adding the contract notional to equity.

Start the running peak at initial equity. With no external flows, track the largest `peak − equity` and largest `1 − equity / peak` separately. Save the peak and trough times and each component’s change between them. For external flows use a flow-adjusted wealth series.

## Asynchronous losses

Suppose two positions show −$900 and +$200 at 10:15, then +$100 and −$800 at 11:30. Each synchronized loss is $700. The individual minima sum to $1,700. If the account reached a $500 gain in between, the second decline from peak is $1,200.

Repeat with a partial exit and a stale hedge quote. Require cash and holdings to reconcile after each fill. Flag uncovered intervals beyond the mark-age limit. Label a simultaneous worst-bar-price calculation as a separate stress scenario.

## Research value

2 + 2 + 1 + 0 — Combining intraday lows from different times can invent a loss that never occurred.

## Method reference

- [Critiquing ten intraday strategy backtests, 2012–2026](https://www.reddit.com/r/algotrading/comments/1ytftrt/)

## Project evidence

- [Measuring simultaneous intraday losses across open positions](../../cases/study-synchronized-adverse-excursion.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Computing funding trims on planned positions](../execution/projected-holdings.md)
