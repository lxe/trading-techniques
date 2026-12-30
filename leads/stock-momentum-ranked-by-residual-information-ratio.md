# Stock momentum ranked by residual information ratio

**Lead L168**

A stock with consistent market-adjusted returns may rank higher after scaling by the variability of those returns.

## Proposed rule

For each daily stock return subtract its estimated market beta times the market return. Rank by the sample mean of those residuals divided by their sample standard deviation over 90 or 126 sessions. Also average the 63- and 126-session ratios.

## Comparison

Compare with the fitted trend of cumulative residuals weighted by goodness of fit and with multiplying that trend by residual volatility.

## Recorded result

Replacing the fitted trend with the residual information ratio cut 2015–2024 portfolio Sharpe from 2.681 to 2.666 at 90 sessions and 2.593 at 126. Averaging the 63- and 126-session ratios yielded 2.650.

## Research value

1 + 1 + 1 + 1 — Alternative residual windows measure the cost of discarding the shape of the cumulative price path.
