# Following the trend of a Treasury maturity spread

A Treasury spread trend strategy trades the relative performance of two maturities. Define a positive spread position as long the shorter maturity and short the longer. A negative signal reverses both legs. The first step is to create a hypothetical positive spread return series even during periods when the actual strategy holds no position.

## Constructing the return series

At each close, estimate each leg's volatility from the last sixty daily returns. Normalize their inverse volatilities to sum to one, then give the longer leg a negative sign. Apply the signed weights to the next day’s simple returns. Require positive estimates. Reconstruct each futures return on an identifiable contract, including both sides of any roll in the execution ledger.

If annualized volatility is 5% for the shorter maturity and 15% for the longer one, the inverse-volatility split is +75% and −25%. A day with returns of +0.2% and −0.4% contributes +0.25%. A +2% jump introduced when stitching the long contract instead contributes a spurious −0.50 percentage points. The resulting jump can influence the next year of trend estimates as well as today’s return.

## One possible trend specification

At month-end, sum the spread returns over 63, 126 and 252 sessions. For each sum divide by the daily sample standard deviation in that window times the square root of its length. Require all three denominators to be positive. Let s be the mean of the three standardized moves. Multiply the current pair of weights by tanh(s / 1.5), the hyperbolic tangent, to cap gross exposure at one. Trade at the next open. Refresh the hedge daily while retaining this multiplier until the next monthly decision.

A spread intentionally removes much of the outright market move, so small systematic roll artifacts can dominate the residual. Volatility matching also differs from matching dollar sensitivity to a one-basis-point yield change. Describe which hedge the implementation actually uses.

Freeze the signal weights and replay them on an independently constructed return chain. Decompose gains into roll dates and ordinary dates, matching the underlying contracts before computing returns. Compare with total-return fund proxies while recording their duration mismatch. Inspect extreme residual days individually.

## Research value

1 + 2 + 1 + 1 — Incorrect contract weights turn a curve trade into a directional rate bet.

## Method reference

- [Carry](https://ideas.repec.org/a/eee/jfinec/v127y2018i2p197-225.html)

## Project evidence

- [Following the trend of a Treasury maturity spread](../../cases/study-curve-spread-trend.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
