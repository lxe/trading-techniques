# Trading bands when a single stock exceeds its drift limit

**Lead W114**

One stock drifts far enough from its target weight to trigger a portfolio review. If that review disables trading thresholds for every stock, the simulator also sends orders to correct trivial differences in the other positions.

## Proposed rule

For each holding, compare the gap between actual and target weights with the larger of 0.15 percentage points and 25% of that stock’s target weight. A 4% target gives a one-percentage-point band. If that stock grows to 5.2%, it triggers a review even if every other stock is still inside its band. Compare bypassing trading bands for every member with retaining normal bands on unaffected names. Keep separate exceptions for a forced risk cut or a change in required holdings.

## Comparison

Hold membership and target weights fixed when counting orders caused by the flag. Then examine relative limits of 35% and 50% separately from changing the aggregate weight tolerance from 1.5 to 2.5 percentage points. Report unresolved drift, order count, costs and settlement failures together.

## Recorded result

Retaining the normal trading bands on unaffected stocks eliminated 245–448 small orders and reduced maximum drawdown by 4–11 basis points. At twice the assumed costs, the change in Sharpe ratio ranged from −0.002 to +0.002 in development and from +0.003 to +0.010 in 2008–2014 across four funding models. The team kept the original rule because the reduction in orders did not produce a consistent gain in development.

## Research value

2 + 3 + 2 + 1 — Counting orders reveals a cost of the portfolio-wide override that barely registers in the Sharpe ratio.

Reproducibility 1/2 — The development comparison below subtracts the original portfolio-wide override from the narrower rule at twice the assumed costs. The reported growth changes have opposite signs across funding models. The underlying orders are unavailable.

| Funding model | Change in annualized growth (basis points) | Change in Sharpe |
|---|---:|---:|
| Cash | −4 | −0.002 |
| Limited margin | +1 | +0.002 |
| Unlevered margin | −6 | −0.001 |
| Margin at 1.4× exposure | +2 | +0.001 |

## Related techniques

- [Reconciling quantities and total exposure](../techniques/execution/aggregate-reconciliation.md)

## Related leads

- [Suppressing small position adjustments](suppressing-small-position-adjustments.md)
- [Cash sweep sequencing under a gross limit](cash-sweep-sequencing-under-a-gross-limit.md)
- [Restoring stock exposure after a midmonth crash exit](restoring-stock-exposure-after-a-midmonth-crash-exit.md)
