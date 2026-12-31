# Downside-only crypto volatility sizing

**Lead L155**

Upward price jumps may cause symmetric volatility targeting to remove trend exposure prematurely.

## Proposed rule

Take the negative part of each daily return, square it, average over 24 or 30 sessions, multiply by 504 and take the square root. Floor annualized downside volatility at 15%. Test risk targets from 14% to 16%. Separately lower gold’s target to 10% or 12%.

## Comparison

Match realized volatility with symmetric 20- and 30-session estimates and an upside-only placebo.

## Recorded result

The 24-day downside estimate improved 2018–2024 standalone Sharpe from 1.44 to 1.57. In a later comparison at equal 18.5% volatility it lost to the symmetric estimate, 1.53 against 1.63. The apparent advantage also weakened at neighboring lookbacks.

A later full-portfolio comparison used 20-, 30- and 40-session downside estimates and an equal blend with ordinary volatility. Across four configurations, annual growth rose by 2.26 to 6.18 percentage points but Sharpe fell by 0.142 to 0.234 and drawdowns deepened by 35 to 130 basis points. Even the upside-only control lost less Sharpe. These results cover portfolio sizing and are separate from the earlier standalone comparison.

## Research value

3 + 3 + 1 + 1 — Matching realized volatility and testing nearby windows reverse the original case for downside-only sizing.

## Related leads

- [Scaling crypto exposure continuously with trend strength](scaling-crypto-exposure-continuously-with-trend-strength.md)
- [Volatility control using feedback from managed returns](volatility-control-using-feedback-from-managed-returns.md)
- [Volatility targeting with ranges and overnight gaps](volatility-targeting-with-ranges-and-overnight-gaps.md)

## Sources

- [Downside Risk](https://www.nber.org/papers/w11824)
