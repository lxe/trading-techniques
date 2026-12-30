# Diversification adjustment for multi-asset trends

**Lead L119**

Trend exposure might expand when active markets move independently.

## Proposed rule

At Friday close combine volatility-normalized distances from 50- and 150-day averages for ten funds. Weight by inverse twenty-day volatility within equity, rates and gold caps. Use active assets’ 63-day average correlation for a proposed multiplier, then trade Monday with a 10% turnover tolerance.

## Comparison

Compare a multiplier of one and inverted trends. Check the written multiplier before implementation because its stated correlation floor prevents expansion above one.

## Recorded result

The diversification adjustment raised 2015–2026 Sharpe from 0.704 to 0.729. It underperformed the unadjusted rule in 2025–2026, scoring 0.747 against 0.854. A one-day delay scored 0.834 over the full period.

## Research value

2 + 2 + 1 + 1 — The stated correlation floor blocks any expansion, and the small full-sample gain reversed in the later period.

## Sources

- Demystifying Time-Series Momentum Strategies: Volatility Estimators, Trading Rules and Pairwise Correlations · `src-6ba78a3a897c`
- [Leverage Aversion and Risk Parity](https://ideas.repec.org/a/taf/ufajxx/v68y2012i1p47-59.html)
