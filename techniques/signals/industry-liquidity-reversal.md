# Scaling within-industry reversal trades by market stress

A within-industry reversal strategy tests whether stocks that underperformed their peers recover as liquidity pressure subsides. A separate sizing rule increases the trade when the broader market is under stress. Keeping the selection and scaling rules distinct makes their effects measurable.

## An illustrative weekly portfolio

1. At the end of the trading week, use industry memberships known then and five-session simple total returns through the close. Require at least eight eligible names in each industry.
2. Subtract the equal-weighted industry return from each constituent’s return. In each industry buy the lowest quarter of residuals and sell short the highest quarter. Round counts down and break ties by stable identifier. Subtracting a shared mean leaves the within-industry ordering unchanged. It does make the magnitude of a move interpretable across groups.
3. Divide a 50% long and 50% short budget equally across the eligible industries and then equally among names on each side. Before entry check borrow availability. If a short cannot be filled, reduce that industry's matched long budget accordingly.
4. Multiply both sides by (prior session’s closing volatility index − 14) / 16, bounded below by 0.25 and above by one. Express the index in volatility points. Use only a published observation and enter at the next open. Hold through the next rebalance.

## Relative losses and absolute exposure

A stock down 4% in an industry down 3% has a −1 percentage point residual. Another stock down 2% in an industry up 1% has a −3 point residual. The second underperformed more, but its rank still depends on its own peers. With yesterday’s volatility index at 22, the multiplier is 0.50, so each side receives 25% of total capital.

An earnings surprise can permanently change an issuer’s valuation. Filtering earnings using filings discovered later leaks information about which losses would persist. A known scheduled announcement and an actual filing must be tracked separately. A current-membership stock panel can also suppress earlier failures and limit what the screen can establish.

Compare constant exposure, stress scaling and a stress-only trigger. Report turnover and spread costs alongside the difference versus constant exposure. Compare one weekly rebalance with separately funded staggered cohorts. Audit whether a move in today’s volatility index can change today’s already submitted orders.

## Research value

1 + 1 + 1 + 1 — Reversal estimates depend on the liquidity proxy and feasible turnover.

## Method reference

- [Evaporating Liquidity](https://ideas.repec.org/a/oup/rfinst/v25y2012i7p2005-2039.html)
- [Industries and Stock Return Reversals](https://ideas.repec.org/a/cup/jfinqa/v50y2015i1-2p89-117_00.html)

## Project evidence

- [Scaling within-industry reversal trades by market stress](../../cases/study-industry-liquidity-reversal.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Distinguishing an empty selection from missing data](../data/universe-quorum.md)
