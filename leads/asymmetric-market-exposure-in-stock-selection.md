# Asymmetric market exposure in stock selection

**Lead S5211**

A stock’s behavior on falling market days may differ from the sensitivity captured by an ordinary market regression.

## Proposed rule

Recompute stock momentum using asymmetric residuals or downside-beta residuals. Separately test a convexity filter and weighting inversely to downside beta.

## Comparison

Compare the unmodified residual ranking in the stock portfolio and whole account. Inspect results excluding 2020 and count annual improvements after doubled costs.

## Recorded result

The asymmetric exposure rules lowered stock Sharpe from 1.622 to 1.261–1.597. At doubled costs the portfolio lost 0.0081–0.1241 of Sharpe.

## Research value

1 + 1 + 1 + 1 — Downside regression variants lose in both the stock basket and account, with estimators unspecified.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Dividing a market-adjusted trend by downside risk](dividing-a-market-adjusted-trend-by-downside-risk.md)
- [Separating upside and downside stock volatility](separating-upside-and-downside-stock-volatility.md)
