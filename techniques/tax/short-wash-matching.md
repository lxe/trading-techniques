# Deferring a short loss through replacement proceeds

A short position opens with sale proceeds and closes with the cost of buying back the instrument. In a model that defers a covered short’s loss into a replacement short, reduce the replacement’s proceeds per unit by the deferred amount per unit. This is the opposite sign from increasing a replacement long’s purchase basis.

Use positive quantities in a separate short-lot ledger. Allocate opening fees against proceeds and cover fees to purchase cost. For a loss, identify eligible open short units remaining after the cover, then eligible new short sales within the scenario’s matching window. A sale that only liquidates a long contributes no short units. Match only the available quantity and recognize the loss on any unmatched portion.

## Checking the adjustment sign

Short 100 units at $100 and cover at $110. The first loss is $1,000. Five days later short 100 at $110. Assuming a matching window of 30 calendar days on either side, all 100 units qualify in this fixture. Reduce their recorded proceeds to $100 per unit. A subsequent cover at $105 recognizes a $500 loss.

The economic results of the two trades were −$1,000 and +$500. Their sum matches the adjusted result. Increasing replacement proceeds to $120 would instead manufacture a $1,500 gain.

Repeat with only 40 replacement units. Recognize $600 of the first loss immediately and defer $400. Move the replacement from day 30 to day 31 and check that the adjustment disappears. Test an eligible earlier short still open after the cover and confirm that the covered units cannot replace themselves.

## Research value

3 + 2 + 2 + 1 — Applying the long-side basis sign to a short replacement can turn a lifetime loss into a reported gain.

## Method reference

- [IRS Publication 550 on investment income, wash sales and contract marks](https://www.irs.gov/publications/p550)

## Project evidence

- [Reducing adjusted short proceeds after a loss](../../cases/study-short-wash-matching.md)

## Related techniques

- [Splitting a partially matched replacement lot](../tax/partial-basis-split.md)
- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Separating a short cover from a new long position](../execution/short-covers.md)
