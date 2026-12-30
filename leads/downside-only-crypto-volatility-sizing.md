# Downside-only crypto volatility sizing

**Lead L155**

Upward price jumps may cause symmetric volatility targeting to remove trend exposure prematurely.

## Proposed rule

Take the negative part of each daily return, square it, average over 24 or 30 sessions, multiply by 504 and take the square root. Floor annualized downside volatility at 15%. Test risk targets from 14% to 16%. Separately lower gold’s target to 10% or 12%.

## Comparison

Match realized volatility with symmetric 20- and 30-session estimates and an upside-only placebo.

## Recorded result

The 24-day downside estimate improved 2018–2024 standalone Sharpe from 1.44 to 1.57. In a later comparison at equal 18.5% volatility it lost to the symmetric estimate, 1.53 against 1.63. The apparent advantage also weakened at neighboring lookbacks.

## Research value

3 + 3 + 1 + 1 — Matching realized volatility and testing nearby windows reverse the original case for downside-only sizing.

## Sources

- [Downside Risk](https://ideas.repec.org/p/nbr/nberwo/11824.html)
