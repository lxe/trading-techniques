# Dividing a market-adjusted trend by downside risk

**Lead L141C**

A persistent trend with smaller losses may be more useful than a steep but unstable rise.

## Proposed rule

Monthly, fit a 90-day line to cumulative stock returns after subtracting estimated market exposure. Multiply slope by fit quality and divide by annualized downside volatility over 63 sessions, floored at 8%. Rank stocks by this ratio.

## Comparison

Compare the original trend score and a version that applies downside risk only to position size.

## Recorded result

In the 2015–2024 development screen, dividing the trend score by downside volatility raised portfolio Sharpe from 2.19 to 2.22 and annual growth from 23.68% to 23.77%. This small gain was measured before any independent test.

## Research value

1 + 1 + 1 + 1 — Scaling the rank instead of portfolio weights yields a distinct small development gain with no independent confirmation.

## Related leads

- [Downside volatility and extreme winners in stock selection](downside-volatility-and-extreme-winners-in-stock-selection.md)
