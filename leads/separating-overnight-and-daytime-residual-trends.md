# Separating overnight and daytime residual trends

**Lead S5197**

Stock-specific momentum may accumulate mainly outside the regular session or on higher-volume days.

## Proposed rule

Refit residual price trends to overnight returns, open-to-close returns, their blend and volume-weighted series. Continue ranking by fitted slope times regression R² so the change concerns the inputs to the fit.

## Comparison

Compare against the complete daily series and an inverse-volatility control. Exclude 2020 and count winning years.

## Recorded result

All five return decompositions lowered portfolio Sharpe by 0.0400–0.1040 across cost levels. Even without 2020 they lost 0.057–0.109.

## Research value

1 + 2 + 1 + 1 — Fixing the ranking formula isolates return decomposition, which still loses outside 2020.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Stock ranking by intraday residual trends](stock-ranking-by-intraday-residual-trends.md)
- [Blending daily and intraday stock trend ranks](blending-daily-and-intraday-stock-trend-ranks.md)

## Sources

- [The cross-section of intraday and overnight returns](https://ideas.repec.org/a/eee/jfinec/v141y2021i1p172-194.html)
