# Requiring two gold trend signals

**Lead L178B**

A shared trend rule might remove a special case in the gold allocation.

## Proposed rule

In the risk-seeking branch, require the gold fund GLD to close above both its 50-day and 100-day moving averages. Retain other exposures and execution timing.

## Comparison

Compare with the original branch at three cost levels and count fills.

## Recorded result

Development Sharpe rose by 0.003, 0.003 and 0.007 across the three levels, with 19 fewer fills.

## Research value

0 + 1 + 0 + 1 — The two gold conditions save nineteen fills and improve Sharpe slightly across three cost settings.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Two gold averages | 2.7247 | 2.5136 | 2.2992 |

## Related leads

- [Graded gold trend exposure](graded-gold-trend-exposure.md)
- [Two moving averages for defensive gold](two-moving-averages-for-defensive-gold.md)
- [Shared gold trend rules across allocations](shared-gold-trend-rules-across-allocations.md)
