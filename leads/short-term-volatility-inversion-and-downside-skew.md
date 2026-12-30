# Short-term volatility inversion and downside skew

**Lead L097**

A sudden rise in short-dated implied volatility may flag near-term crash risk differently from persistent skew.

## Proposed rule

From prior closes halve daily equity exposure when VIX9D/VIX exceeds 1.05, or exceeds one with the 252-day SKEW z-score above one. Move released exposure to BIL for at least three days. Separately test weekly or monthly 50–100% SPY exposure using five-day smoothed skew and post-spike normalization.

## Comparison

Compare the unchanged portfolio and a VIX/VIX3M inversion trigger under doubled costs.

## Recorded result

The defensive trigger cut one portfolio’s maximum drawdown from 6.87% to 3.50% and another’s from 8.30% to 5.38%. It fired 23.3% of the time and sacrificed 1.11–1.49 percentage points of annual growth. The paired 95% intervals against unmodified controls included zero.

## Research value

2 + 2 + 1 + 1 — Two portfolios showed sizable drawdown relief alongside lost growth and uncertain improvement against their original allocations.

## Project evidence

- [Tail risk overlay with conflicting objectives](../cases/insurance.md)

## Related techniques

- [Reporting data integrity and portfolio feasibility separately](../techniques/design/separate-verdicts.md)
- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)
- [Measuring dependence on a single crisis](../techniques/validation/event-concentration.md)
- [Scoring insurance separately from growth](../techniques/validation/risk-objective.md)

## Sources

- [Tail risk premia and return predictability](https://ideas.repec.org/a/eee/jfinec/v118y2015i1p113-134.html)
