# Ranking smooth market-adjusted trends

A residual trend score measures how steadily a stock gained after subtracting the part of each move associated with a broad market benchmark. The ranking combines the slope of the cumulative residual path with the fraction of path variation explained by that trend.

## One monthly specification

Take simple daily total returns for both assets on identical intervals. For illustration, use a 90-session scoring window ending five sessions before the month-end decision. Fit a single beta on 126 paired sessions immediately preceding that window. This choice freezes the market sensitivity throughout the scoring period. Require positive market variance and a full history.

    beta = covariance(stock returns, market returns) / variance(market returns)
    residual[t] = stock return[t] − beta × market return[t]
    path[t] = sum of residuals from the first scoring day through t
    score = fitted slope × R²

Fit ordinary least squares with an intercept against session numbers 1 through 90. Do not insert a starting zero. Assign zero to a constant path. R² is the coefficient of determination, so the score has the same units as the slope, return per session. Rank descending and, for example, buy the ten highest scores at equal weights at the next open. Keep the portfolio for one month.

## A four-session calculation

Suppose a lagged sample gives a stock a beta of 1.5. Over the next four completed sessions, the benchmark gains 1% each day and the stock gains 2% each day. The daily residual is 2% − 1.5 × 1%, or 0.5 percentage points. Summing those residuals gives a path of 0.5, 1, 1.5 and 2 percentage points. Its fitted slope is 0.5 points per session and its coefficient of determination is one.

Compare a second stock with the same beta and cumulative residuals of 0, 0, 0 and 2 points. Its slope is 0.6 and its coefficient of determination is 0.6, yielding a score of 0.36. Both stocks finish with the same residual gain, yet the steadier sequence wins. Fix whether the regression includes a starting zero before writing this test. Adding a fifth observation at the origin changes the fitted statistics for the jump.

A large single jump can dominate a short path. Removing additional factors changes the ranking and can remove the very exposure that contributed to the result. Near-zero market variance makes beta unstable.

Compare raw momentum, market residuals and a second-factor version under identical membership and turnover rules. Inspect rank changes after gaps and verify the latest input date for each feature.

## Research value

1 + 2 + 1 + 1 — Residualization can remove unintended market exposure from trend ranks.

## Project evidence

- [Market residual ranking and a second factor](../../cases/ranking.md)

## Related techniques

- [Separate entry and retention ranks](../signals/rank-retention.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
- [Testing equity signals on duration-hedged credit positions](../signals/equity-credit-spillover.md)
