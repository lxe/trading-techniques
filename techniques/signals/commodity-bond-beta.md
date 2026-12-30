# Switching inflation sensitivity with a market-based shock proxy

A market-based proxy can test inflation-sensitive allocation without joining macro releases to later revisions. Define a daily shock x as a broad commodity fund’s return minus an intermediate Treasury fund’s return. On completed data estimate each asset’s sensitivity β = cov(asset, x) / var(x). Set a common regime sign equal to the negative sign of the covariance between x and equities. Rank assets on that sign times β. This tests whether the preferred sensitivity changes when the relationship between equities and the proxy changes.

## One monthly simulation

Use 252 common daily simple returns through the final completed session of the month. Price all funds in the same currency with distributions included. Preselect the equity benchmark, commodity proxy and Treasury proxy. Compute the covariance of each fund with the daily shock and the covariance of the benchmark with that same series. Use the same observations for all estimates. If shock variance is zero, the sort is undefined. If the benchmark covariance is exactly zero, hold cash for the coming month.

For example, require at least six eligible funds, break ties by permanent security identifier and assign one sixth of capital to each of the top three and minus one sixth to each of the bottom three. Establish positions at the next open, including costs for both sides of any reversal. Keep the last valid target if a required series is missing and log the missed rebalance separately.

## Sensitivity to the regime sign

Suppose two assets have estimated sensitivities of 0.8 and −0.3. When shocks coincide with falling stocks, the sign is positive, so the first ranks higher. If the estimated covariance turns slightly positive, the ordering reverses even though neither asset’s own sensitivity changed. In a long-short basket, crossing zero can therefore turn yesterday’s longs directly into shorts.

The proxy mixes commodity supply, duration and growth exposures. It cannot identify an inflation surprise by itself. A long covariance window can respond slowly to an abrupt economic change, while an estimate hovering around zero can repeatedly reverse the portfolio. The proxy constituents can also receive mechanical scores if included in the ranked universe.

Record every sign change and the turnover caused by that switch alone. Compare a constant-sign sensitivity sort, an ordinary momentum sort and a delayed regime sign. Check the result with proxy constituents excluded and a frozen neutral zone around zero. Treat any newly chosen neutral zone as a separate test.

## Research value

1 + 1 + 0 + 1 — A narrow macro proxy depends on the chosen commodity and duration series.

## Method reference

- [Inflation risk · JFE 136(2)](https://doi.org/10.1016/j.jfineco.2019.09.012)

## Project evidence

- [Switching inflation sensitivity with a market-based shock proxy](../../cases/study-commodity-bond-beta.md)

## Related techniques

- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
- [Tracking reused data and sign reversals](../design/selection-history.md)
