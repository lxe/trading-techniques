# Separating replacement value from reducing incumbent exposure

Separate the value of a replacement strategy from the effect of reducing the original allocation. Replay three portfolios with identical starting capital, limits, rounding and execution.

| Portfolio | Incumbent | Remaining capital |
|---|---|---|
| Original | Full | None |
| Reduced | Fixed fraction | Cash substitute |
| Replacement | Same fixed fraction | Proposed strategy |

Subtract daily log returns on identical dates, then annualize each mean difference by the same factor. The difference against the reduced control measures the use of freed funds. The difference against the original measures whether it was worth freeing those funds.

## Two answers from one historical comparison

Start with a 100% incumbent and reserve 15% for another rule. One comparison holds 85% of the incumbent and 15% in Treasury bills. At one simulated balance, the replacement added 2.22 annual log-growth percentage points relative to that reduced control. Against the full incumbent the same replacement lost 1.32 points. The two statements are compatible because shrinking the incumbent gave up about 3.54 points.

The cash-substitute comparison answers whether the idle allocation had a better use. The full portfolio comparison answers whether to create that allocation by displacing the incumbent.

Calling two arms risk matched solely because both allocate 85% to the same strategy ignores the risk and covariance of the other 15%. Rescaling by realized test volatility also uses future information.

Save actual exposures, binding caps and the return on idle funds. Reconstruct both contrasts with shared resampled dates. Report loss magnitude, turnover and growth against both controls. Use a risk scale fixed on earlier observations for an executable comparison.

## Research value

2 + 2 + 1 + 1 — Comparing against both a reduced and full allocation can reverse a replacement decision.

## Project evidence

- [Separating replacement value from reducing incumbent exposure](../../cases/study-scaled-incumbent.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
