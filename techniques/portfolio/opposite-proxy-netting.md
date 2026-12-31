# Combining opposite index targets before routing the hedge

An index position in one strategy can offset an index hedge in another. Combine the desired exposures before selecting instruments, then calculate funding and gross exposure using the instruments actually selected.

## Two routing policies

For a long-only simulator, assume one fund has daily index exposure of +1 and another has exposure of −1 per dollar. With target weights L and I, subtract the smaller weight d from both and return 2d to the reserve target. A portfolio requesting 14% long and 9% inverse retains 5% long and releases 18% of its target budget. Recheck that the total target weight is unchanged and the modeled daily index exposure remains +5%.

If signed index positions are permitted, combine the direct weight and the hedge in exposure units. A 25% stock basket with estimated index beta 0.85 calls for a 21.25% short hedge under a beta-neutral policy. With a 10% existing index target, the result is a single −11.25% exposure. Convert to contracts only after netting, report the rounding residual and reserve the required collateral.

## Testing the transition

Check exact cancellation, partial cancellation in each direction and a hedge larger than the long position. Keep stock holdings long if only the index can be short. Reconcile working orders before funding new purchases from expected sales.

Daily inverse funds reset their exposure. A long and an inverse fund need not cancel over a multi-day path. Compare daily tracking, financing, trading costs and actual holdings under both routes before attributing economic equivalence to the targets.

## Research value

2 + 2 + 1 + 1 — Netting a pair of funded targets releases twice the overlap, while a signed hedge changes exposure and collateral differently.

## Project evidence

- [Two ways to absorb a stock basket’s index hedge](../../cases/study-opposite-proxy-netting.md)

## Related techniques

- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
- [Isolating the value of liquid reserves](../portfolio/cash-funding.md)
- [Checking offsetting positions on the filled trade tape](../tax/offsetting-position-audit.md)
