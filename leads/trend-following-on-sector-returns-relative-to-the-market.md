# Trend following on sector returns relative to the market

**Lead W073**

Slow relative trends might persist without requiring short positions in the weakest sectors.

## Proposed rule

Compute each fund’s excess return over SPY across 63, 126 and 252 sessions. Allocate equal risk to funds with positive trends and hedge the broad market exposure with index futures or an inverse fund. Freeze how disagreements between horizons are resolved.

## Comparison

Compare sectors and styles separately. Remove 2020 to check whether one rebound dominates the result, and measure the effect of allocating a fifth of the portfolio to the strategy.

## Recorded result

Six specifications spanning 2008–2024 produced negative development Sharpe for the eleven-sector basket. The eight-style basket returned 0.04 to 0.14 Sharpe, falling to −0.18 to −0.08 without 2020. The one-fifth allocation reduced portfolio Sharpe by 0.054 to 0.104.

## Research value

1 + 2 + 1 + 1 — The calendar exclusion exposed the dependence of a mildly positive style result on one year.

## Related techniques

- [Balancing market sensitivity across low- and high-beta stocks](../techniques/portfolio/sector-beta-spread.md)

## Related leads

- [Industry momentum conditioned on prior volatility](industry-momentum-conditioned-on-prior-volatility.md)
- [Momentum in equity factor spreads](momentum-in-equity-factor-spreads.md)

## Sources

- A Trend Following Deep Dive: Cash (Equities) Is King · `src-c25e0266dff2`
