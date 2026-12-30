# Ordering replacement candidates independently of disposal selection

A disposal rule selects the inventory sold. A replacement rule selects the inventory that absorbs a deferred loss. Give these operations separate orderings so that sorting lots for the first operation cannot change the second.

First allocate the entire closing quantity under the scenario’s disposal method. Remove the closed units before searching the surviving inventory. In an oldest-replacement-first model, filter eligible unused lots by actual acquisition date and sort them by that date and a stable acquisition sequence. Keep this sequence separate from the effective holding-period start and preserve it when a lot splits. Search later opening fills only for quantity the backward search could not match.

## Two eligible lots at different prices

Take one old share bought for $120 outside the matching window. Buy another at $60 ten days before selling and a third at $90 five days before selling. A highest-basis-first sale of one share for $100 realizes a $20 loss before adjustments.

The oldest eligible replacement cost $60, so its adjusted basis becomes $80. The newer share retains its $90 basis. A subsequent highest-basis-first sale at $120 therefore realizes $30. Continuing to traverse the cost-sorted list after the original disposal would adjust the $90 share to $110 and yield only $10.

Inspect the selected replacement identifier immediately after matching. Both implementations defer $20, so checking that total alone misses the error. Reverse the input storage order while retaining execution timestamps and sequence numbers. The result must stay fixed. Then exchange the two acquisition dates and require the replacement choice to change.

## Research value

3 + 2 + 1 + 1 — A disposal sort can silently redirect an otherwise correct deferred amount to the wrong surviving lot.

## Method reference

- [US Treasury regulation on matching replacement shares after a loss](https://www.law.cornell.edu/cfr/text/26/1.1091-1)

## Project evidence

- [Chronological priority after a highest-cost sale](../../cases/study-acquisition-priority.md)

## Related techniques

- [Splitting a partially matched replacement lot](../tax/partial-basis-split.md)
- [Tracking actual acquisition and inherited holding time separately](../tax/inherited-holding-period.md)
- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
