# Whole-contract feasibility during overlapping strategies

**Lead S1349**

Rising futures notionals can make a small target untradeable even while continuous weights appear diversified.

## Proposed rule

Reconstruct historical contract sizes before rounding the equity rebalancing allocation to whole futures. Compare 20% and 25% portfolio allocations. During the four sessions before month-end calculate combined notional and initial margin with concurrent bond exposure.

## Comparison

Count targets rounded to zero and measure tracking against fractional quantities. Inspect peak combined margin separately.

## Recorded result

At a 20% allocation standard equity futures rounded to zero on 42.1% of active days in 2015–2026 and 56.0% in 2019–2026. In the shorter period micro contracts cut the zero rate to 0–0.2% and tracked fractional positions with correlations of 0.997–0.999.

## Research value

2 + 3 + 2 + 1 — Rebuilding historical contract sizes shows how rounding suppresses over half the recent signals and which alternative restores them.

## Related techniques

- [Testing whether a futures substitution is executable](../techniques/tax/contract-feasibility.md)
- [Testing account size with discrete positions](../techniques/portfolio/scale-ladder.md)

## Related leads

- [A cash reserve for simultaneous fund allocations](a-cash-reserve-for-simultaneous-fund-allocations.md)
- [Replacing fund exposure with futures contracts](replacing-fund-exposure-with-futures-contracts.md)
