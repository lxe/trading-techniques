# Long volatility during synchronized market stress

**Lead L192**

A volatility fund may provide crisis protection when the implied volatility curve inverts and equity sectors begin moving together.

## Proposed rule

Using prior observations, require VIX/VIX3M above one and a sector risk multiplier below one. Allocate 10% or 15% times one minus that multiplier to VIXM from idle reserves. Compare VXX and VIXY.

## Comparison

Stress spreads at 3, 6 and 9 bp per side. Exclude 2020 and count positive years because the initial estimate was crisis-sensitive.

## Recorded result

An initial 10% cap simulation added 0.0861 to portfolio Sharpe at 3 bp per side. The subsequent full-account replay lost 0.022–0.026 excluding 2020 and underperformed in seven of nine other years.

## Research value

2 + 3 + 2 + 1 — The full-account replay and crisis exclusion overturn a promising long-volatility hedge.

## Project evidence

- [Volatility carry during correlation stress](../cases/crisis.md)

## Related techniques

- [Measuring dependence on a single crisis](../techniques/validation/event-concentration.md)
- [Scoring insurance separately from growth](../techniques/validation/risk-objective.md)
