# Removing assets and shifting rebalance days

Test whether a portfolio depends on one constituent or one weekly trading day. Run a reference portfolio, then vary one dimension at a time. Keep the test window, initial capital, data availability rules, costs and execution model fixed.

## Remove one instrument at a time

Use membership known at each historical decision. Build an omission list from all names eligible at some point in the study, including those later delisted. Apply an exclusion only when the omitted name would have been eligible. Begin each replay before portfolio formation so no excluded position is inherited inadvertently.

1. **Cash replacement.** Reconstruct the original ranking and target weights at each decision, then set the omitted name’s weight to zero. Leave the other target weights unchanged. Apply the declared cash return to any unused capital.
2. **Reselection.** Exclude the instrument before calculating cross-sectional statistics, ranks and targets. Let the original rule choose a replacement if one qualifies. Reapply caps, exposure limits and rounding. Retain any unallocatable residual as cash.

For ten equally weighted stocks with no substitutes, omitting one leaves 10% cash in the first branch. The second can allocate one ninth to each survivor if caps permit. A 10% individual cap instead leaves 10% unallocated. Both branches must replay orders and funding because their holdings evolve differently.

## Rotate the weekly checkpoint

Restore the full universe. Run each weekday as the scheduled rebalance day at the same local clock time. Define the week boundary and holiday rule before running, for example the next open session within that week, otherwise skip. Log the intended and actual dates and never backdate a decision.

Report every omission and weekday on a common evaluation calendar, including median and worst outcomes, membership turnover, cash exposure and trading costs. Investigate missing data when a single omission changes the verdict. Selecting a favorable omission or weekday after looking at the grid creates a new research choice.

## Research value

1 + 2 + 1 + 1 — Dropping a constituent changes both composition and the capital left to invest.

## Project evidence

- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)
- [Two intraday strategies competing for capital](../../cases/capacity.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Testing whether a US equity move predicts country fund returns](../signals/country-beta-diffusion.md)
- [Ranking short-term reversals across futures markets](../signals/normalized-futures-reversal.md)
- [Sorting markets by the variability of realized volatility](../signals/volatility-dispersion-rank.md)
- [Testing whether the same proposals survive every perturbation](../optimization/transfer-intersection.md)
