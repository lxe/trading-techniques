# Delaying stock selection based on option volatility skew

**Lead S5632**

Daily option skew may mostly describe a stock move already reflected in its close.

## Proposed rule

Measure the implied-volatility difference between out-of-the-money and at-the-money options across the stocks eligible on each date. Compare cross-sectional correlations with returns at progressively later dates. Only build orders after the option data become available.

## Comparison

Evaluate delayed weekly and monthly rankings after double and triple costs. Repeat with a long stock portfolio and an index hedge to remove individual stock borrow as an explanation.

## Recorded result

Across 602 historical S&P 500 constituents from October 2019 to July 2023, one day of delay removed nearly all of the observed correlation. None of nine option measures survived the stressed trading tests. A second comparison using quarterly and monthly trades also rejected the group.

## Research value

2 + 3 + 2 + 1 — Shifting the return clock isolates a severe timing dependence before paying for a portfolio simulation.

Reproducibility 1/2 — The lag profile shows how much association remains. The underlying daily stock ranks and option filters are unavailable here.

| Delay in sessions | Reported correlation |
| --- | --- |
| 0 | 0.0237 |
| 1 | 0.0009 |
| 2 | −0.0021 |

## Related techniques

- [Timing equity exposure with an implied-minus-realized variance proxy](../techniques/signals/implied-realized-variance.md)

## Related leads

- [Testing lagged option skew against equity returns](testing-lagged-option-skew-against-equity-returns.md)
- [Option-surface filters for Nasdaq entries](option-surface-filters-for-nasdaq-entries.md)
