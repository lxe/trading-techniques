# Testing a new strategy in a shared account

Measure incremental value as the difference between the combined and incumbent accounts on identical dates with identical initial capital. Run the candidate separately to explain its standalone trades. The combined run must share one order sequence, one fee schedule and one available cash balance across components.

## A profitable order that displaces another

Suppose a portfolio has 100,000 units of capital and no borrowing. On one morning an existing rule requests 80,000 of a security that subsequently earns 2%. A candidate requests 40,000 of another security that earns 1%. Tested separately, their gross gains are 1,600 and 400. When the candidate receives priority, the incumbent can invest only 60,000. The combined gain is 1,200 plus 400, exactly equal to the incumbent alone before incremental trading costs.

Replay the same signals with the incumbent first. The candidate now gets 20,000 and contributes 200 before fees. Attribute the difference between runs to order priority by storing requested, executable and displaced quantities at the decision time. Across a longer sample, sum the gains on incremental positions and subtract the gains forgone on displaced positions. Break this calculation out for days when both rules request funds so that uneventful days cannot dilute the evidence of competition.

For each decision record the requested quantity, accepted quantity, available funds before acceptance and which order consumed the limiting resource. Reconcile the difference in ending equity with candidate gains, displaced incumbent profits, additional costs and changes in interest. An unexplained remainder can indicate that one order changed a later position or a margin constraint.

## Research value

2 + 3 + 1 + 1 — Combining standalone returns ignores displaced orders when several strategies spend the same cash.

## Project evidence

- [Two intraday strategies competing for capital](../../cases/capacity.md)
- [Equity drift before scheduled announcements](../../cases/event.md)
- [Tail risk overlay with conflicting objectives](../../cases/insurance.md)

## Related techniques

- [Isolating the value of liquid reserves](../portfolio/cash-funding.md)
- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
- [Separating replacement value from reducing incumbent exposure](../portfolio/scaled-incumbent.md)
- [Estimating rebalancing pressure from portfolio drift](../signals/allocation-drift.md)
- [Reversal of credit losses after hedging rate exposure](../signals/credit-residual-reversal.md)
- [Ranking and neutralizing each component’s best days](../validation/best-day-deletion.md)
- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
