# Scaling a fixed lot history to test deferred loss accounting

A fixed trade history provides a useful unit test for quantity-based loss matching. Multiply every trade quantity by the same factor while keeping dates, signs, prices and lot-selection rules fixed. For a proportional matching rule, the quantity of replacement shares and the deferred loss should scale together. The adjustment per replacement share should stay constant.

## A partially matched sale

Sell 12 units with basis 50 at 45. Assume the model matches only seven replacement units and no other lot qualifies. The gross loss is 60, of which 35 moves into replacement basis and 25 remains recognized. Double every quantity. The gross loss becomes 120, the deferred amount 70 and the recognized amount 50. Each replacement still receives a basis increase of 5.

Compare the amounts directly against twice the original, with a declared rounding tolerance. Reconcile by lot, instrument and year before comparing aggregate totals. Require a positive matched quantity in this fixture. A pair of zeros can mean the matching code never ran. Test zero replacements separately and require the full loss to remain recognized.

## Holding the comparison fixed

Use the same execution tape and fixed per-unit costs. Do not rerun target sizing, change contract types or reselect the preferred tax policy at the larger capital level. Integer rounding, fixed fees, nonlinear impact and strategy changes can break proportionality for reasons unrelated to loss matching. Compare the ledger before applying brackets or annual limits.

## Distinguishing a reporting fix from a replay test

A report built from one proportional replay can store the base deferred loss and multiply it by target capital divided by base capital. Retain the unscaled amount and both capital values. With a base adjustment of 35 on 1,000, the corresponding amounts on 2,000 and 4,000 are 70 and 140. Their ratio verifies the display calculation. Only a separate run with altered quantities can test the matching engine itself. If eligibility changes at the higher balance, the report needs a separate trade history.

## Research value

2 + 2 + 1 + 1 — A positive control catches a repeated dollar amount across capital levels and distinguishes a display check from a full replay.

## Project evidence

- [An inferred doubling ratio when both measured amounts are zero](../../cases/study-proportional-lot-replay.md)
- [Comparing a deferred loss across two reporting scales](../../cases/study-scaled-loss-report.md)

## Related techniques

- [Splitting a partially matched replacement lot](../tax/partial-basis-split.md)
- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Reconciling annual gains with instrument-level tax records](../tax/tax-ledger-reconciliation.md)
- [Replaying the strategy when capital changes the available trades](../tax/capital-specific-capture.md)
