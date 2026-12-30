# Weighting stock positions by downside volatility

**Lead L141A**

Ignoring upside variation may avoid trimming stocks after favorable jumps.

## Proposed rule

At monthly selection keep the existing market-adjusted trend ranking. Replace inverse 20-session volatility weights with reciprocals of 63-session downside volatility floored at 8%. Compute downside volatility as the square root of 252 times the mean squared negative part of daily returns, counting positive days as zero.

## Comparison

Repeat with upside returns and compare 42-, 63- and 126-session windows.

## Recorded result

Weighting stocks by inverse 63-session downside volatility left 2015–2024 portfolio Sharpe unchanged at 2.19. Annualized growth slipped from 23.68% to 23.65%, close to 23.62% for the upside-volatility control.

## Research value

0 + 1 + 1 + 1 — Comparing upside and downside volatility on the same stock basket isolates the weighting choice.

## Related leads

- [Downside volatility and extreme winners in stock selection](downside-volatility-and-extreme-winners-in-stock-selection.md)
