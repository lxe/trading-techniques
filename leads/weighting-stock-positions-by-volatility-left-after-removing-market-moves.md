# Weighting stock positions by volatility left after removing market moves

**Lead W113**

Stocks with similar volatility can have different amounts of company-specific risk. Removing estimated market exposure before weighting may therefore change the concentration of a portfolio even when stock selection stays fixed.

## Proposed rule

Using 63 or 126 completed sessions, estimate each stock’s sensitivity to SPY and compute the standard deviation of stock returns minus that sensitivity times market returns. Normalize inverse residual volatility across the selected names. For a 30-stock portfolio cap each weight at twice equal weight and redistribute excess among uncapped positions.

## Comparison

Compare equal weights and inverse total volatility over 63 sessions. For a ten-stock portfolio compare inverse twenty-day total volatility with inverse 63-day residual volatility and with the inverse of their average. Recalculate portfolio beta and hedge size after reweighting.

## Recorded result

In the hedged 30-stock test, weighting by inverse residual volatility reduced maximum drawdown from 6.03% to 4.69% and raised the 2012–2016 Sharpe ratio from 0.408 to 0.615. From mid-2018 through 2024, annualized growth fell from 7.89% with equal weights to 7.26–7.64% across the tested variants. At triple costs the Sharpe ratio fell from 0.933 to 0.870–0.926. In the ten-stock test, all five variants reduced the development Sharpe ratio by 0.005–0.018 at double costs in both funding models.

## Research value

2 + 2 + 2 + 1 — Keeping the names fixed isolates weighting. The smaller drawdown in the 30-stock test came at a cost in growth that the earlier Sharpe comparison missed.

## Related techniques

- [Inverse volatility weights with a position ceiling](../techniques/portfolio/capped-weights.md)

## Related leads

- [Alternative position weights for residual stock trends](alternative-position-weights-for-residual-stock-trends.md)
- [Residual correlation among the strongest momentum stocks](residual-correlation-among-the-strongest-momentum-stocks.md)
- [Sizing a stock momentum portfolio by its own recent volatility](sizing-a-stock-momentum-portfolio-by-its-own-recent-volatility.md)

## Sources

- [The Price of Protection Against Adverse Residual Correlations](https://arxiv.org/abs/2612.47527)
