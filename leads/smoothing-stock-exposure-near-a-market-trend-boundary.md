# Smoothing stock exposure near a market trend boundary

**Lead S4838**

A gradual change around a long-term moving average may avoid abrupt changes in the stock portfolio.

## Proposed rule

Vary exposure continuously across a band extending 2–4% above and below SPY’s 200-day average. Separately use a ladder of 50-, 100- and 200-day moving averages.

## Comparison

Compare with the existing threshold on identical stock selections. The smooth band changed little and the ladder reduced the portfolio score.

## Recorded result

Smoothing the stock exposure threshold added only 0.0005–0.0008 to portfolio Sharpe. Using three moving averages instead reduced it by 0.0223.

## Research value

0 + 1 + 0 + 1 — Smoothing a familiar trend threshold moves Sharpe by less than a thousandth.

## Related leads

- [Adjusting stock exposure between monthly selections](adjusting-stock-exposure-between-monthly-selections.md)
- [Cutting stock exposure between scheduled rebalances](cutting-stock-exposure-between-scheduled-rebalances.md)
