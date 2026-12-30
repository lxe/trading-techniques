# Testing equity signals on duration-hedged credit positions

The equity-to-credit hypothesis predicts that stock prices reflect changes in issuers’ prospects before those changes reach their debt. Assign each credit sector an equity benchmark before measuring returns. A possible map pairs high-yield debt with smaller US companies, investment-grade debt with large companies, emerging-market debt with emerging equities and preferred shares with financial stocks.

## Ranking and hedging

For example, align each instrument’s simple daily total returns with those of a cash proxy and an intermediate Treasury fund. At month-end subtract the compounded cash return over 63 sessions from the corresponding equity return. Divide that difference by the daily sample volatility of equity returns over the same period times √63. Trade the credit fund associated with the highest score long and the lowest short. Break ties by stable identifier and skip if any required history is incomplete or variance is zero.

Fit each credit fund’s Treasury beta as covariance with Treasury returns divided by Treasury variance over the same completed dates. Set the aggregate Treasury weight to the negative sum of each credit weight times its beta. Net the orders before applying the account cap. Enter at the next open and leave the hedge fixed until the next monthly rebalance.

## Netting the Treasury order

For a +25% credit position with a Treasury beta of 0.8, the offset is −20% in Treasuries. A −25% short in another credit fund with a beta of 0.3 requires a +7.5% offset. Their combined Treasury order is −12.5%. Even though the credit positions sum to zero, the complete portfolio has 62.5% gross exposure and a net short dollar position. Test leverage and financing after aggregating every offset.

The mapping is an economic proxy. The equity basket may have different issuers, seniority or currency exposures from the credit fund. The estimated hedge can also absorb part of a common growth shock. A better result after hedging does not by itself show that equities lead credit.

Compare own-credit momentum and a static credit basket with exactly the same hedges. Test equity mappings that deliberately mismatch sectors. Report the Treasury leg separately and recompute when its beta is frozen for longer. Use a cash-funded long-only version to diagnose whether shorting costs explain a failure.

## Research value

1 + 2 + 1 + 1 — The direction of a lagged cross-market effect depends on the chosen market clocks.

## Method reference

- [Stock and bond market interaction: Does momentum spill over?](https://ideas.repec.org/a/eee/jfinec/v75y2005i3p651-690.html)

## Project evidence

- [Testing equity signals on duration-hedged credit positions](../../cases/study-equity-credit-spillover.md)

## Related techniques

- [Ranking smooth market-adjusted trends](../signals/residual-trend.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
