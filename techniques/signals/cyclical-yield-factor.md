# Removing a slow rate trend before trading bond duration

A cyclical yield factor estimates how unusual current yields are relative to a slowly moving rate environment. Build an exponentially weighted average of the one-year yield with a long half-life. For each maturity, fit its yield on an intercept and that slow trend using observations available up to the measurement date. Subtract the fitted value from the observed yield. Average the five-, seven- and ten-year residuals and subtract the one-year residual. Standardize this difference on a trailing window and delay its use until all inputs are available.

## Example with daily yields

Convert all annual yields to basis points, where one percentage point equals 100 basis points. For illustration use 1,260 common trading observations as the half-life. Initialize the trend with the first one-year yield. Each day give the previous trend weight 2 raised to the power −1/1,260 and give the latest one-year yield the remaining weight.

After at least 1,260 aligned dates, fit each maturity’s regression by ordinary least squares on the expanding sample through the latest published observation. Save only that date’s residual for each maturity, including the one-year yield. Skip a fit with no variation in the trend. Compare the new factor to the mean and sample standard deviation of the preceding 252 saved factors. Require nonzero dispersion.

## A positive duration signal

Suppose the one-year residual is +10 basis points and the longer residuals are +25, +30 and +35. Their mean minus the one-year value is +20. Relative to a mean of +5 and a deviation of 10, the score is +1.5. As an illustrative rule, multiply a maximum signed long-bond fund weight by the hyperbolic tangent of score / 1.5. This requests about 76% of the maximum long exposure. Set the target monthly, trade at the first open after all inputs arrive and hold until the next rebalance.

Fitting the regression once over the full sample allows future rate regimes to rewrite past residuals. Another subtle error is recalculating a historical series at every date with today’s coefficients. Specify whether the history consists of residuals known at each earlier date or a retrospectively refitted window. They can produce different scores.

Store each day’s fitted coefficients and prediction. Compare an expanding implementation with a prefix-only replay and perturb the latest unpublished yield observations. Include a raw slope baseline, passive duration control and delayed signal. Check sensitivity to the initial warmup date.

## Research value

1 + 1 + 0 + 1 — Separating a slow yield trend is specific to this class of rate forecasts.

## Method reference

- [Bond Risk Premia](https://ideas.repec.org/a/aea/aecrev/v95y2005i1p138-160.html)

## Project evidence

- [Removing a slow rate trend before trading bond duration](../../cases/study-cyclical-yield-factor.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
