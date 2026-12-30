# Testing a futures curve signal through a proxy

A futures curve compares different delivery dates for one underlying. A carry signal tests whether the relative price of those deliveries predicts future returns. A second question is how much of the signal a tradable fund captures when its actual contracts and roll schedule differ from the quoted pair.

## Constructing a comparable slope

At each scheduled observation, select the nearest two distinct eligible contracts for the same underlying. For example, exclude contracts within ten trading sessions of the earlier of first notice and last trade. Require contemporaneous positive prices in the same units. A zero or negative price makes the log slope undefined. Avoid silently replacing a missing quote with a stale value.

    spacing = calendar days between expirations / 365
    annual log slope = ln(near price / deferred price) / spacing

A positive slope means the nearer delivery is more expensive. This quantity describes current relative prices and offers no guarantee of convergence profit.

## Two maturities and a fund

Suppose two contracts on the same commodity trade at 101 and 100, with 91 days between expirations. The annualized log slope using the nearer price in the numerator is ln(101 / 100) × 365 / 91, about 3.99%. A second market has the same price ratio across 182 days, making its annualized slope about 2%. Ranking the raw price ratios would tie markets with meaningfully different maturity spacing.

Now imagine the fund chosen to express the first signal holds the second and third maturities, priced at 100 and 101. Its own curve segment slopes in the opposite direction. Store the signal contracts and actual fund exposures separately, then compare the next holding-period returns of a direct contract simulation and the fund under the same decision clock. Include roll transactions in the direct simulation. A persistent difference concentrated around the fund’s roll dates would warrant checking the proxy before changing the ranking formula.

For an illustrative test, signal after the last monthly settlement is published, use the next opening quotes and hold until the following rebalance. Compare taking the sign for each market with buying the highest-ranked third and shorting the lowest third at equal gross budgets. Charge distinct roll and financing costs in each account. Fund total returns already include fund expenses.

Measure proxy tracking by roll window, inspect long and short sector totals, and compare a static position. Report borrow and trading costs separately even in a run labeled zero slippage.

## Research value

1 + 2 + 1 + 1 — A curve slope and a realizable rolling position can have different returns.

## Project evidence

- [Commodity curve signal traded through funds](../../cases/carry.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
