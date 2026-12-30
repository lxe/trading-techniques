# Tracing repeated use of a risk multiplier

Determine whether the same risk estimate reduces exposure twice. Log the raw allocation and the weight after each multiplier, portfolio adjustment and ceiling, together with the observation date of the underlying risk measure. A repeated multiplier r produces a factor of r² before any caps.

Imagine a component with a 40% base weight. A volatility rule multiplies the weight by 0.75, and a portfolio rule independently reads the same stress measure and also multiplies by 0.75. The final exposure is 22.5%. With only one adjustment it would have been 30%. If an absolute ceiling of 25% applies after scaling, the observable difference shrinks to 2.5 percentage points even though the second multiplier removed 7.5 points before clipping.

Preserve the target after each calculation so a replay can explain the final difference. Run four versions with neither adjustment, each adjustment in isolation and both together. Keep the final ceiling unchanged. Record how often it binds and compare the resulting losses on stress days with gains on the following recovery days. A lower drawdown may be reproducible with a constant smaller position. Use a fixed weight estimated over an earlier calibration period as a comparison.

Compare targets and fills separately. A difference in the uncapped target can vanish at the ceiling or during share rounding. Include one test with the cap binding in both runs and another with it binding in neither.

## Research value

2 + 3 + 1 + 1 — Several individually reasonable multipliers can defeat a portfolio risk limit.

## Project evidence

- [Dynamic exposure multiplier retired after audit](../../cases/leverage.md)
- [Sector correlation stress response](../../cases/correlation.md)

## Related techniques

- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Timing equity exposure with an implied-minus-realized variance proxy](../signals/implied-realized-variance.md)
- [Path dependence in opposing leveraged funds](../signals/leveraged-pair-decay.md)
- [Balancing market sensitivity across low- and high-beta stocks](../portfolio/sector-beta-spread.md)
- [Separating early-month Treasury supply from month-end demand](../signals/treasury-flow-cycle.md)
