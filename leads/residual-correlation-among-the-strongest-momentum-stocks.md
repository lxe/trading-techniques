# Residual correlation among the strongest momentum stocks

**Lead W089**

Momentum leaders can move together after removing market returns. A common move among winners may warn of crowded positioning even when their sector labels differ.

## Proposed rule

At each rebalance rank the 100 most liquid US large-cap stocks by trend. Reconstruct that universe by dollar volume as of each decision. Using the constituents of a fixed 100-stock index would change the sample.

Take the top 12 or 20 trend scores. Regress each return series on SPY over 63 or 126 completed sessions and average pairwise correlations of the residuals. Reduce the stock allocation toward half size as that average rises above its trailing 252-session median. Alternatively, start with the strongest trend and add one stock at a time until twelve are selected. Subtract each candidate’s average residual correlation with the selected stocks times a penalty from its trend score.

## Comparison

The proposed penalties were 0.15, 0.30 and 0.50. Fix the score scale first, since the same penalty has a different effect on percentile ranks and raw returns. Compare with unmodified ranks and repeat with the penalty sign reversed. Keep other concentration and market-risk controls active so the measured change reflects the extra screen.

## Recorded result

At double costs the sequential rule reduced development Sharpe by 0.001 to 0.007 across four configurations. Its reverse changed Sharpe by −0.002 to +0.003. Reducing total exposure changed Sharpe by −0.007 to +0.007 while lowering annual growth by 0.03 to 0.15 percentage points. The recorded variants use different penalty labels, so the range cannot be assigned to the three proposed values.

## Research value

2 + 2 + 2 + 1 — A deliberately crowded selection performed about as well, weakening the argument that residual correlation deserved a second portfolio constraint.

## Related techniques

- [Applying a trend filter to hierarchical risk allocations](../techniques/portfolio/cluster-risk-allocation.md)

## Related leads

- [Diversification among momentum winners](diversification-among-momentum-winners.md)
- [Excluding stocks with the largest residual daily gains](excluding-stocks-with-the-largest-residual-daily-gains.md)
- [Accounting for correlations among ten stock holdings](accounting-for-correlations-among-ten-stock-holdings.md)
- [Shared institutional ownership between stock pairs](shared-institutional-ownership-between-stock-pairs.md)

## Sources

- Comomentum: Inferring Arbitrage Activity from Return Correlations · `src-6fd6e706b806`
