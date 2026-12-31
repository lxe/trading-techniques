# Gold exposure when cryptocurrency allocations are inactive

**Lead W101**

A low gold target may leave much of the unused cryptocurrency allocation in Treasury bills during a gold rally. The effect of filling that space depends on the starting target and the rule controlling eligibility.

## Proposed rule

When bitcoin and ether leave an unused fraction, multiply it by 8% divided by gold’s annualized twenty-session volatility, subject to the remaining budget. Require GLD to close above both its 50- and 150-session averages. Raise the target separately to 10%, 12% or 14%. In another variant allow half size when only one average is cleared.

## Comparison

Keep the cryptocurrency positions fixed for the gold comparison. Test changes in the portfolio’s rebalance threshold separately. Compare with the original 8% target. A different system that improved by cutting a higher target to 10% does not establish that raising this one to 10% helps.

## Recorded result

Every target increase hurt all four configurations. Allowing half exposure produced mixed Sharpe changes of −0.006 to +0.012 and deepened drawdown by 5 to 11 basis points. Changing the rebalance threshold in either direction also reduced Sharpe.

## Research value

2 + 2 + 2 + 1 — The comparison distinguishes reserve deployment, eligibility and turnover. Their effects would be difficult to assign in a single combined change.

Reproducibility 1/2 — The figures are reported ranges of development Sharpe changes at double costs. The rebalance thresholds are shown in their original model units because the comparison does not specify their denominator.

| Change | Minimum | Maximum |
| --- | --- | --- |
| Gold target 10% to 14% | −0.101 | −0.060 |
| Rebalance threshold 0.15 to 0.10 | −0.064 | −0.038 |
| Rebalance threshold 0.15 to 0.20 | −0.094 | −0.083 |

## Related techniques

- [Preserving unused allocation when a signal turns off](../techniques/portfolio/inactive-budget.md)

## Related leads

- [Gold risk target within a crypto and gold allocation](gold-risk-target-within-a-crypto-and-gold-allocation.md)
- [Shared gold trend rules across allocations](shared-gold-trend-rules-across-allocations.md)
