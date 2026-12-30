# Separate crisis exclusions before accepting an improvement

**Lead S5164**

An apparent improvement can depend on a single exceptional year even with favorable pooled statistics.

## Proposed rule

Recalculate the change in portfolio Sharpe once without 2020 and again without 2022. Require each difference to exceed 0.010 and at least six positive annual differences among the nine development years excluding 2020.

## Comparison

Revisit earlier volatility and scheduled-event proposals in the full simulator. Check concentration and shared gross exposure separately.

## Recorded result

The volatility-fund trade lost to the control in seven of nine years outside 2020. The review added separate 2020 and 2022 exclusions and required positive differences in six of nine years outside 2020.

## Research value

1 + 3 + 1 + 1 — Separate crisis exclusions and a year-count hurdle address seven losing years outside the main shock.

## Related techniques

- [Measuring dependence on a single crisis](../techniques/validation/event-concentration.md)
- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)

## Related leads

- [Combining event exposure with crisis protection](combining-event-exposure-with-crisis-protection.md)
- [Long volatility during synchronized market stress](long-volatility-during-synchronized-market-stress.md)
