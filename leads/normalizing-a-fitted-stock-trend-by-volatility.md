# Normalizing a fitted stock trend by volatility

**Lead S5167**

A high residual slope may reflect noisy price moves rather than persistent stock-specific appreciation.

## Proposed rule

Start with residual trend slope multiplied by its regression R². Divide by residual volatility, its square root or raw-return volatility. Also discard slope magnitude and keep only its sign times R².

## Comparison

Compare each rank against the original slope score, both in the stock basket and in the combined portfolio under higher costs.

## Recorded result

Dividing the fitted trend by residual volatility reduced portfolio Sharpe by 0.0445 at doubled costs. Using its square root added only 0.003 while lowering standalone stock Sharpe from 1.415 to 1.350.

## Research value

1 + 1 + 1 + 1 — Square-root scaling adds little to the account while weakening the stock component.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Stock momentum ranked by residual information ratio](stock-momentum-ranked-by-residual-information-ratio.md)
- [Dividing a market-adjusted trend by downside risk](dividing-a-market-adjusted-trend-by-downside-risk.md)
