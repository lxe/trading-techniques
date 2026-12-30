# Cyclical yields after removing a slow rate trend

**Lead L093**

Yield differences around a long-run rate trend may forecast Treasury returns better than the raw curve.

## Proposed rule

Lag published yields by two sessions. Fit expanding regressions by maturity against a one-year yield exponential trend with five-year half-life. Subtract the one-year residual from the mean five-, seven-, ten- and twenty-year residuals. Standardize over 1,260 sessions and apply tanh of the score divided by 1.5 to IEF exposure.

## Comparison

Compare raw ten-minus-one slope and a positive-score-only allocation from cash.

## Recorded result

In 2015–2024 the two-sided Treasury fund signal scored −0.637 Sharpe at baseline costs and −0.723 at doubled costs. The long-only cash alternative scored −0.458. Both trailed the simpler raw yield-slope comparison.

## Research value

1 + 1 + 1 + 1 — Both forms of the detrended yield rule trailed raw slope, weakening the case for fitting multiple regressions.

## Project evidence

- [Removing a slow rate trend before trading bond duration](../cases/study-cyclical-yield-factor.md)

## Related techniques

- [Removing a slow rate trend before trading bond duration](../techniques/signals/cyclical-yield-factor.md)

## Sources

- [Expected Returns in Treasury Bonds](https://ideas.repec.org/a/oup/rfinst/v28y2015i10p2859-2901..html)
- [Bond Risk Premia](https://ideas.repec.org/a/aea/aecrev/v95y2005i1p138-160.html)
