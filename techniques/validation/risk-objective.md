# Scoring insurance separately from growth

Decide what a hedge must accomplish before evaluating its returns. A mandate to limit losses can accept slower growth. A mandate to increase growth at unchanged risk may reject the same portfolio.

## Compare three feasible portfolios

Replay the original strategy, the strategy with the hedge and the original strategy at reduced exposure. Choose the exposure reduction on earlier data to target the same risk budget. Freeze it for evaluation and report the risk actually realized. Keep starting capital, market shocks, funding terms and execution assumptions common. Charge premiums, trading costs and borrowing, and record peak cash requirements and rejected orders.

Use the same valuation clock and sample dates for all three. One set of reporting conventions is

| Measure | Calculation |
|---|---|
| Annualized growth | For positive equity and no external flows, `(ending / starting)^(sessions_per_year / sessions) − 1`. |
| Maximum drawdown magnitude | Largest `1 − equity / running_peak`, with starting equity included in the peak. |
| Average tail loss | Negative mean of the worst `ceil(0.05 × n)` daily net returns out of n observations. |
| Recovery | Sessions from a pre-loss peak until equity regains that level. Report unresolved episodes and their elapsed length. |

## Apply the mandate

Suppose drawdown falls from 12% to 8% and annual growth falls from 16% to 14%. A strict drawdown limit below 10% and growth floor above 13% are both met. A requirement to increase growth without increasing drawdown fails.

The illustrative tradeoff is two percentage points of annual growth for four points of drawdown reduction, or 0.5 per point. Only compute this ratio for feasible portfolios with positive drawdown improvement. Show the original levels and recovery times alongside it. If reduced exposure clears the same gates, identify what additional loss protection or recovery benefit justifies the hedge’s complexity.

## Research value

1 + 2 + 0 + 1 — Two reasonable risk objectives can yield opposite decisions on the same result.

## Project evidence

- [Tail risk overlay with conflicting objectives](../../cases/insurance.md)
- [Volatility carry during correlation stress](../../cases/crisis.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Testing a boundary winner against removal and excess exposure](../design/endpoint-falsifiers.md)
- [Separating replacement value from reducing incumbent exposure](../portfolio/scaled-incumbent.md)
- [Comparing trailing exits with fixed payoff targets on channel breaks](../signals/channel-chandelier.md)
- [Ranking settings by paired growth and asymmetric risk penalties](../optimization/stress-fitness.md)
- [Ranking a proposal by its weakest account scenario](../optimization/worst-case-ranking.md)
