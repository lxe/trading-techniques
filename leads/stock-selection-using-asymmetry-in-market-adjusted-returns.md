# Stock selection using asymmetry in market-adjusted returns

**Lead W015B**

A few large positive company-specific moves may make a stock attractive to buyers seeking rare, large gains. That demand might leave lower subsequent returns than an ordinary momentum score suggests.

## Proposed rule

Remove the market component from daily stock returns using information through each decision date. Measure skewness over 90 sessions and penalize stocks whose residuals have a large positive tail. A separate proposal predicts future skewness from lagged volatility, skewness and turnover.

## Comparison

Compare with the existing exclusion based on the five largest daily gains. Match the number of eligible names and reverse the penalty. When fitting a forward skewness model, exclude training windows whose final outcome was unknown at the rebalance.

## Recorded result

Across four portfolio configurations, the 90-day residual skewness variants reduced Sharpe by 0.019 to 0.039 in development and by 0.007 to 0.028 in the earlier stress sample at double costs. The summary covers a historical skew measure. It gives no separate performance estimate for the forecasting model.

## Research value

1 + 2 + 1 + 1 — Observed asymmetry and predicted future skew are different inputs. A rejection for the historical screen narrows the question without deciding the forecasting result.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Excluding stocks with the largest residual daily gains](excluding-stocks-with-the-largest-residual-daily-gains.md)
- [Excluding recent extreme gainers from new stock purchases](excluding-recent-extreme-gainers-from-new-stock-purchases.md)

## Sources

- Expected idiosyncratic skewness and stock returns in the 2010 Boyer, Mitton and Vorkink study · `src-ed3e1065447c`
