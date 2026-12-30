# Defensive allocation by stock–bond correlation and yield changes

Compare defensive assets under different stock–bond correlations and nominal rate trends. Here is one fully specified allocation rule. Use the last 63 synchronized, completed sessions of equity and long-bond returns for correlation. Compare the latest published two-year yield with the value available 63 sessions earlier. Require the gold fund’s most recent completed close and its 200-session moving average. Trade at the next eligible open.

| Correlation and yield change | Target before risk scaling |
|---|---|
| Negative correlation and falling yield | Half gold and half long bonds |
| Nonnegative correlation and rising yield | Half dollar fund. Put the other half in gold only when above its average, otherwise cash. |
| Other combinations, including unchanged yield | Cash |
| Missing or stale input | Defer the rebalance and flag missing coverage |

For this illustration, scale risky weights by the smaller of one and 8% divided by estimated annual portfolio volatility. Use the covariance matrix on the same trailing window, annualized by 252. Defer on invalid estimates. Put the unused share in cash.

Imagine correlation of +0.25, a two-year yield rising from 3.0% to 3.4% and gold above its trailing average. Assign 50% each to dollar and gold funds. Suppose annualized volatilities are 10% and 20%. Ignoring covariance gives a portfolio estimate of √(0.05² + 0.10²) or 11.18%. An 8% target scales each weight to 35.78%, leaving roughly 28.44% idle. If the funds actually move together, this estimate understates the risk.

Compare with an equal basket, the same rule shifted back a year and a version that swaps the two main states. Apply the same risk estimates and report the allocation actually held on the worst equity days. Check every state transition around a zero correlation crossing.

## Research value

1 + 1 + 0 + 1 — The decision table depends on a specific defensive basket and rate inputs.

## Method reference

- [Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold](https://ideas.repec.org/a/bla/finrev/v45y2010i2p217-229.html)
- [The Golden Dilemma](https://ideas.repec.org/p/nbr/nberwo/18706.html)

## Project evidence

- [Defensive allocation by stock–bond correlation and yield changes](../../cases/study-defensive-asset-routing.md)

## Related techniques

- [Preserving unused allocation when a signal turns off](../portfolio/inactive-budget.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
