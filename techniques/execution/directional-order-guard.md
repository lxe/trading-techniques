# Separating directional restrictions from gross exposure limits

A strategy can buy a fund that tracks an index or a fund designed to move against it. Both instructions have positive share quantities. A rule that cancels every pending buy during a decline can therefore remove a hedge. Evaluate the direction of the exposure and the gross value committed to it as separate constraints.

## Classifying orders before cancellation

Assign each instrument a risk factor and a signed exposure per unit of market value under the model. Record which strategy owns each position. Split a reversal into the part that closes an existing position and the part that opens a new one. For a rule forbidding new positive index exposure, inspect each opening remainder using the instrument’s signed exposure. Preserve permitted reductions and hedges. An unknown instrument mapping should block new exposure pending review.

Calculate account gross from absolute position values divided by equity. Check pending increases under plausible fill sequences as well. Exclude the separately managed positions from a core-only calculation, but include them once in account gross. If total gross breaches a hard ceiling, apply the specified reduction priority even when the position being reduced is protective.

## Two independent tests

In a simplified model with $100,000 equity, a $20,000 core position and a pending purchase of 500 inverse units at $35, the projected gross is 37.5%. A directional restriction alone should leave the inverse order working. Add a pending purchase of a positively exposed instrument within the same gross budget. Cancel the positive entry and verify the inverse order survives every retry and subsequent callback.

Now hold $70,000 in the inverse instrument and $28,200 in the core. Account gross is 98.2%, above an illustrative 98% ceiling. Core gross is only 28.2%. Test the chosen gross-reduction policy separately. Carry the reason and affected instruments into downstream liquidation routines so a shared close-all flag cannot undo the directional filter.

## Research value

2 + 3 + 1 + 1 — A positive share order may reduce directional risk while increasing gross exposure, requiring two independent checks.

## Project evidence

- [Opposite economic effects of two buy orders](../../cases/study-directional-order-guard.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
