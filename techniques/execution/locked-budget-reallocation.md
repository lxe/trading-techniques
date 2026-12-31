# Reserving crisis capacity for unsellable shares and working buys

When a portfolio must reduce a group of holdings, first calculate the exposure it cannot remove. Allocate the remaining risk budget among instruments that can actually trade.

## Calculating the exposure floor

Start with confirmed quantities at a consistent broker watermark. For each long position, mark the units that cannot be sold because of settlement, a stale quote, a halt or unresolved records. Take the union of those restrictions. A halted share that also awaits settlement counts once. Separately add the unfilled balance of every working buy that can still execute, including orders awaiting cancellation. Exclude fills already reflected in holdings.

Value the restricted units and possible purchases using the scenario’s conservative price policy. If no usable bound exists, report unknown exposure and block additions. Subtract the sum from the group limit in dollars. Allocate any positive remainder across freely adjustable holdings, with no credit for unfilled sells. If the floor exceeds the limit, record the unavoidable excess and retry when restrictions change.

## Testing two independent commitments

Consider a 25% limit, a halted position worth 10%, an additional working buy worth 10% in the same name and a liquid position worth 20%. Only 5% can remain in the liquid name. Taking the larger of the two commitments leaves 15% liquid and allows 35% total if the buy fills.

Fill half the order into the halted position. The floor should stay at 20%, split into 15% held and 5% pending. Confirm cancellation of the rest and verify that only then does the liquid budget rise to 10%.

## Research value

3 + 3 + 1 + 1 — Restricted inventory and pending additions share a symbol yet consume independent portions of the same risk budget.

Reproducibility 1/2 — Check the residual allocation under both reservation rules against the 25% ceiling.

## Project evidence

- [A halted holding and a second order in the same instrument](../../cases/study-locked-budget-reallocation.md)

## Related techniques

- [Bounding exposure when pending orders fill independently](../execution/pending-exposure.md)
- [Applying exposure limits after all portfolio adjustments](../portfolio/post-blend-risk-cap.md)
- [Restoring unsettled purchase restrictions after a restart](../execution/durable-resale-restrictions.md)
