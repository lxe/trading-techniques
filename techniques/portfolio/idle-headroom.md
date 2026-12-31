# Checking whether an idle strategy changes another strategy’s buying power

A new strategy can change a backtest before its first trade. Enabling it may raise a shared gross limit or change margin assumptions on instruments used by the existing strategy. An ordinary on/off comparison then credits the new signal for trades made entirely by the old one.

## Test a period before the new signal exists

Run the original strategy, the combined implementation at zero allocation, and the combined implementation at positive allocation with no eligible names. Compare the effective limits, buying power, target sizes and first different order. The third run catches settings that switch on configuration alone. Repeat with an active signal that later becomes empty to catch stale limits.

## Measure the incremental commitment

Suppose the original book has 100 units long and a gross ceiling of 130. A candidate adds 20 units of stock and shorts 15 of the same index the original book owns. After netting, gross increases by five. Raising the ceiling by 35 would leave 60 units free for the old strategy, twice its original allowance.

Where the mandate preserves the incumbent’s capacity, compute its own maximum order on the counterfactual book without the addition. Compute the permitted order again on the actual net book with pending orders and broker constraints. Use the smaller allowance. Never infer a fresh capacity grant from the candidate’s nominal budget. A hedge that reduces gross can still tie up margin.

Use the same check for both initial sizing and subsequent protective adjustments. A portfolio limit that updates in the allocator but stays stale in the order manager creates a second path around the restriction.

## Research value

3 + 3 + 2 + 1 — A positive weight with no eligible names reveals shared buying power that a zero-weight test misses.

## Project evidence

- [A dormant allocation changed older intraday orders](../../cases/study-idle-headroom.md)

## Related techniques

- [Preserving unused allocation when a signal turns off](../portfolio/inactive-budget.md)
- [Separating replacement value from reducing incumbent exposure](../portfolio/scaled-incumbent.md)
- [Bounding exposure when pending orders fill independently](../execution/pending-exposure.md)
