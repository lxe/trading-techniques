# Changing the exponent in volatility sizing

**Lead S4939**

Risk may rise faster than proportionally with recent volatility during market declines.

## Proposed rule

Compare exposure proportional to inverse volatility with inverse volatility raised to powers of 0.5, 1.5 and 2. Test realized-volatility windows of 10, 15, 30 and 40 sessions while keeping macro signals fixed.

## Comparison

Compare total portfolio results and drawdown. Longer windows slightly improved an isolated score while increasing peak losses.

## Recorded result

Using powers of 2 and 1.5 reduced 2015–24 macro Sharpe from 1.337 to 1.309 and 1.320. The square-root alternative increased drawdown from 11.8% to 12.5%.

## Research value

0 + 1 + 0 + 1 — A routine sizing exponent sweep trades lower Sharpe against deeper drawdown.

## Related leads

- [Portfolio volatility and graded stress votes](portfolio-volatility-and-graded-stress-votes.md)

## Sources

- [Volatility Managed Portfolios](https://ideas.repec.org/p/nbr/nberwo/22208.html)
