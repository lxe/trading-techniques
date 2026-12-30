# Balancing market sensitivity across low- and high-beta stocks

To cancel estimated equity-market exposure, size long and short baskets by their market sensitivities. Equal dollar amounts achieve this only if the estimated betas match.

One example estimates beta over 126 completed sessions of aligned daily returns as stock–market covariance divided by market variance. Skip dates with zero market variance. Shrink each estimate halfway to one. In each industry with at least two eligible names, buy the bottom third and short the top third by adjusted beta, rounding group size down with a minimum of one and breaking ties by symbol. Use equal industry budgets and equal names within each industry. Require short availability before ranking.

Let bL and bH be the weighted mean betas of the two baskets. Defer if either is nonpositive or too close to zero for the chosen exposure limits. For gross exposure G use `k = G / (1/bL + 1/bH)`. Allocate `+k/bL` to the low-beta basket and `−k/bH` to the high-beta basket. Both legs then have the same absolute predicted market exposure.

For basket betas 0.75 and 1.50 and a gross budget of 1.50, k is 0.75. The portfolio buys 1.00 and shorts 0.50 per unit of equity. If the long side must remain below 0.96, rescale both sides together to 0.96 and 0.48. Cutting only the long side would leave negative market exposure. Equal dollar positions of 0.75 each would instead produce an estimated beta of −0.5625.

The cancellation is a forecast based on historical betas. Realized beta can become negative in a selloff if sensitivities shift. Unequal leg sizes also require a cash and borrowing model that distinguishes short proceeds from spendable balances. Sparse sectors and near-zero estimated beta can make exposure unstable.

Compare equal-dollar and sensitivity-balanced versions using identical names. Estimate realized market sensitivity on ordinary and stressed days, check short availability, and compare static industry labels with memberships observable on the decision date. Test gross results before varying borrow rates.

## Research value

1 + 2 + 0 + 1 — Equal notional sides can retain market exposure even after sector matching.

## Method reference

- [Betting against beta](https://ideas.repec.org/a/eee/jfinec/v111y2014i1p1-25.html)

## Project evidence

- [Balancing market sensitivity across low- and high-beta stocks](../../cases/study-sector-beta-spread.md)

## Related techniques

- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
