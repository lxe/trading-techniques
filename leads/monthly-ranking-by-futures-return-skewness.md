# Monthly ranking by futures return skewness

**Lead L019**

Demand for positively skewed payouts may leave lower expected returns on contracts with unusually large upside tails.

## Proposed rule

Rank daily return skewness over 126 or 252 sessions at month-end. Next session buy the two or three most negatively skewed commodities and short the opposite tail across eight contracts. Extend to 16 non-equity futures with four contracts per side. Weight by inverse 20-day volatility.

## Comparison

Check both universes across four periods with 2 bp or two ticks per side and inspect drawdown overlap.

## Recorded result

The ten commodity and macro configurations returned −0.27 to 0.13 Sharpe with 30–64% drawdowns over 2005–2026 at two basis points.

A later test used the most liquid eligible contract in each of 16 commodity markets, excluding delivery risk. At double costs, ranking by low 252-session skewness gave 0.58 Sharpe in development but just 0.03 in the earlier sample. Adding the strategy to an existing portfolio lowered development Sharpe by 0.057. Restricting the set to ten contracts or seven smaller contracts also hurt the portfolio.

## Research value

1 + 1 + 1 + 1 — Both skewness universes offered little risk-adjusted return against substantial drawdowns.

## Project evidence

- [Ranking futures by trailing return skewness](../cases/study-futures-tail-asymmetry.md)

## Related techniques

- [Ranking futures by trailing return skewness](../techniques/signals/futures-tail-asymmetry.md)

## Related leads

- [Trading one month ahead of commodity seasonality](trading-one-month-ahead-of-commodity-seasonality.md)

## Sources

- [Commodity skewness strategies in Quantpedia](https://quantpedia.com/strategies/skewness-effect-in-commodities/)
- [The Skewness of Commodity Futures Returns](https://openaccess.city.ac.uk/id/eprint/18653/)
- [Skewness Premium in Managed Futures: A Practitioner’s Guide](https://investresolve.com/skewness-premium-in-managed-futures-a-practitioners-guide/)
