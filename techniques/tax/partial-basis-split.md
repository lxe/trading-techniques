# Splitting a partially matched replacement lot

A purchase can replace fewer units than it opens. Preserve the adjusted and unadjusted quantities as separate tax lots even when the broker reports a single fill. A weighted average can reproduce total basis while changing the result of the next partial sale.

For each outstanding adjustment in matching order, take the smaller of the unallocated purchase quantity and the unfilled adjustment quantity. Create a child lot with the purchase’s actual acquisition date, its share of fees, the applicable basis adjustment and its own replacement status. Retain a stable parent identifier and sequence. Create an ordinary residual lot for the unused quantity. Apply the same split when an older holding becomes a replacement retroactively.

## A partial sale reveals averaging

In a synthetic replay, 50 shares lose $10 each and a qualifying purchase opens 100 shares at $80. Assume no fees.

| Child | Shares | Basis per share | Total basis |
|---|---:|---:|---:|
| Matched | 50 | $90 | $4,500 |
| Unmatched | 50 | $80 | $4,000 |

Both children together carry the $8,000 acquisition cost and the $500 adjustment. Selling 50 shares at $100 using highest basis first realizes $500. Pooling all units at $85 would report $750 and leave the wrong remaining basis.

Check the remaining $4,000 basis as well as the realized result. Liquidating the whole position in the first test would hide the defect. Repeat with two separate deferred losses at different rates, a fractional residual and a fee that requires rounding. Require exact conservation of quantity, allocated fees and transferred adjustment across all child lots.

## Research value

2 + 2 + 1 + 1 — Average basis preserves a total while mispricing the next partial sale and the remaining inventory.

## Method reference

- [US Treasury regulation on matching replacement shares after a loss](https://www.law.cornell.edu/cfr/text/26/1.1091-1)

## Project evidence

- [Two different bases inside a single purchase](../../cases/study-partial-basis-split.md)

## Related techniques

- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
