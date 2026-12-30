# Small residual cash allocations

**Lead L063**

Forcing a cash-fund target to zero just below 5% can create repeated small liquidations.

## Proposed rule

Compute residual BIL demand after projecting risky allocations. Compare the original 5% cutoff with retaining smaller targets or applying the existing 12% rebalance band even at zero. Preserve the rule trimming excess gross exposure before the close.

## Comparison

Count orders, residual interest and limit breaches near the boundary. Reject the change if it adds trading without a meaningful improvement.

## Recorded result

Removing the 5% cash-fund cutoff changed the 18-year Sharpe ratio from 1.2284 to 1.2285 while orders rose from 2,362 to 2,372. The change was shelved.

## Research value

1 + 1 + 0 + 1 — Ten additional orders bought only a fourth-decimal improvement in Sharpe after removing the cash cutoff.

## Related techniques

- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)

## Related leads

- [Cash sweep sequencing under a gross limit](cash-sweep-sequencing-under-a-gross-limit.md)
- [A larger tolerance for small cash-fund sales](a-larger-tolerance-for-small-cash-fund-sales.md)
