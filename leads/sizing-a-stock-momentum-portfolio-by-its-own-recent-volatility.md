# Sizing a stock momentum portfolio by its own recent volatility

**Lead C01**

The volatility of a newly selected basket can differ from the volatility of the portfolio that was actually held last quarter. The comparison uses today’s proposed weights to estimate how risky the new basket would have been over the preceding six months.

## Proposed rule

For each selected stock, use 127 completed closes to calculate 126 daily returns. If stocks with usable histories account for more than half the target weight, renormalize their weights and reconstruct the basket’s daily returns with those weights held constant. Multiply the sample standard deviation by the square root of 252 and floor the estimate at 8%. One variant multiplies the existing stock allocation by the smaller of 1 and 22% divided by this estimate. If coverage is insufficient, leave the allocation unchanged.

## Comparison

Keep the stock list, relative weights and market-wide risk rule fixed. Compare the unchanged allocation with volatility targets of 18% and 20% that allow bounded increases, 22% and 25% targets that can only cut exposure, and a reduction based on the squared ratio (20% / volatility)².

## Recorded result

All five variants reduced annualized growth by 0.10–0.63 percentage points across four funding models. In the unlevered margin model the development Sharpe ratio fell by 0.011–0.029 at twice the assumed costs. This comparison measures the incremental effect of basket scaling after individual stock weights already account for volatility.

## Research value

2 + 2 + 1 + 1 — Reconstructing the new basket separates risk in the selected names from risk in the positions they replace. Applying both stock and basket limits can reduce exposure twice.

## Related techniques

- [Separating replacement value from reducing incumbent exposure](../techniques/portfolio/scaled-incumbent.md)
- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Weekly volatility limits on monthly stock positions](weekly-volatility-limits-on-monthly-stock-positions.md)
- [Weighting stock positions by volatility left after removing market moves](weighting-stock-positions-by-volatility-left-after-removing-market-moves.md)

## Sources

- [Momentum Has Its Moments](https://ciencia.ucp.pt/en/publications/momentum-has-its-moments/)
