# Removing additional factors from stock trends

**Lead S4926**

A market-only regression may leave exposure to technology, size or interest-rate movements in the residual ranking.

## Proposed rule

Start with SPY as the explanatory return. Add the independent component of XLK or QQQ, then compare adding TLT, XLK plus TLT and XLK plus the independent IWM component. Refit stock-specific trends on the resulting residuals.

## Comparison

Compare cross-strategy correlation with losses in stock returns and changes to whole-account drawdown.

## Recorded result

Removing technology exposure reduced cross-strategy correlation from 0.428 to 0.416 but cut 2015–24 stock Sharpe from 1.391 to 1.320. Additional factors also weakened the combined result.

## Research value

2 + 2 + 1 + 1 — Removing technology exposure barely cuts cross-strategy correlation while sacrificing stock performance.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Removing size and value exposure before ranking stock trends](removing-size-and-value-exposure-before-ranking-stock-trends.md)
- [Stock trends after removing equity and rate exposure](stock-trends-after-removing-equity-and-rate-exposure.md)
- [Separating sector effects from stock momentum](separating-sector-effects-from-stock-momentum.md)

## Sources

- [Residual Momentum](https://pure.eur.nl/en/publications/residual-momentum/)
