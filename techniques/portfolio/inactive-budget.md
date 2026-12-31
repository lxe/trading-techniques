# Preserving unused allocation when a signal turns off

Keep a strategy’s unused allocation in reserve unless the strategy explicitly redistributes it. Record three separate states for each component. An active signal has a target. A deliberate exit targets zero. An unavailable signal defers the decision according to the missing-data policy.

Consider a three-part allocation of 50%, 30% and 20%. The first component has a valid exit signal. If its budget goes to a zero-return reserve, the other two stay at 30% and 20%. If the allocator instead requires full investment, their relative weights of three to two become 60% and 40%. Suppose they then return −4% and +1%. The portfolio loses 1% under the reserve policy and 2% under full investment, before trading costs.

Repeat the example with a missing observation for the first component. Treating that as an exit would sell an existing 50% position without observing the exit condition. Give the component distinct states for eligible, deliberately inactive and unknown. Freeze the affected target or defer the rebalance according to a predetermined rule for unknowns. Log the target and actual reserve after fills, since an unfilled sale can leave less usable cash than the allocation table suggests.

Make the exit fill only halfway in a replay. A component that started at 50% still holds about 25% of the account. Do not let the remaining components consume the full released 50%. Size them against confirmed cash and outstanding commitments. Check the all-inactive case before dividing by surviving weights.

## Research value

1 + 2 + 1 + 1 — Dropping an inactive sleeve can lever up all surviving positions unintentionally.

## Project evidence

- [Trend whipsaw and inactive allocations](../../cases/trend.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Checking whether an idle strategy changes another strategy’s buying power](../portfolio/idle-headroom.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Applying a trend filter to hierarchical risk allocations](../portfolio/cluster-risk-allocation.md)
- [Defensive allocation by stock–bond correlation and yield changes](../portfolio/defensive-asset-routing.md)
