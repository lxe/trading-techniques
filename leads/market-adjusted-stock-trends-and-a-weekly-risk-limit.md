# Market-adjusted stock trends and a weekly risk limit

**Lead L134**

Removing market-driven gains may improve stock selection while weekly scaling can respond between monthly selections.

## Proposed rule

On the first session estimate prior 126-day market betas and rank 90-day cumulative residual paths by slope times fit quality. Hold ten with retention through twenty. Test an equal blend with raw trends. Separately adjust exposure Friday toward 12% volatility using ten-day basket risk, without reranking.

## Comparison

Compare unchanged raw rankings and vary the weekly target between 10% and 14%.

## Recorded result

Monthly stock selection with five sessions skipped and twelve holdings produced 1.208 Sharpe in 2015–2024 and 1.485 in 2025–2026. Delaying the monthly trade by one session produced 1.239 and 1.485 respectively. Weekly risk cuts weakened the strategy.

## Research value

2 + 2 + 2 + 1 — Alternative beta windows, selection counts and a delayed rebalance support residual ranking while exposing a weaker weekly brake.

## Project evidence

- [Market residual ranking and a second factor](../cases/ranking.md)

## Related techniques

- [Distinguishing an empty selection from missing data](../techniques/data/universe-quorum.md)
- [Inverse volatility weights with a position ceiling](../techniques/portfolio/capped-weights.md)
- [Separate entry and retention ranks](../techniques/signals/rank-retention.md)
- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Monthly selection by market-adjusted stock trends](monthly-selection-by-market-adjusted-stock-trends.md)
- [Weekly volatility limits on monthly stock positions](weekly-volatility-limits-on-monthly-stock-positions.md)

## Sources

- [Residual momentum](https://ideas.repec.org/a/eee/empfin/v18y2011i3p506-521.html)
- [Momentum has its moments](https://ideas.repec.org/a/eee/jfinec/v116y2015i1p111-120.html)
