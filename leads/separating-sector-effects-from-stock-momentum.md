# Separating sector effects from stock momentum

**Lead L208**

Stock rankings can concentrate in a sector because their shared return looks like stock-specific momentum.

## Proposed rule

Regress returns on the market and sector fund using information available before selection. Compare residual ranking with limits of two or three stocks per sector, separately and together.

## Comparison

Use a sector-only control. Keep the same number of holdings and repeat at higher costs.

## Recorded result

Removing sector returns reduced unleveraged portfolio Sharpe by 0.060. The three-name cap added 0.003 at base costs but lost 0.006 and 0.003 at higher costs.

## Research value

2 + 2 + 1 + 1 — A small apparent sector-cap benefit reverses at higher costs, while sector removal hurts outright.

## Project evidence

- [Market residual ranking and a second factor](../cases/ranking.md)

## Related techniques

- [Distinguishing an empty selection from missing data](../techniques/data/universe-quorum.md)
- [Inverse volatility weights with a position ceiling](../techniques/portfolio/capped-weights.md)
- [Separate entry and retention ranks](../techniques/signals/rank-retention.md)
- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)
