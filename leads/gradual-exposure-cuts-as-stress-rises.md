# Gradual exposure cuts as stress rises

**Lead L179B**

A one-step cut can make exposure too sensitive to a small change in the stress indicator.

## Proposed rule

For an existing normalized stress score, retain full size through four, subtract 12.5 percentage points for each additional unit, and stop at half size from eight onward. The score itself requires separate calibration.

## Comparison

Compare with the binary cut at seven. Examine changes in drawdown and fills across the same cost settings.

## Recorded result

Development Sharpe rose by 0.008, 0.006 and 0.004. Drawdown narrowed from 7.94% to 7.59% with no extra fills.

## Research value

1 + 2 + 1 + 1 — The gradual cut reduces drawdown without extra orders, though the underlying stress score needs calibration.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Gradual cuts | 2.7295 | 2.5166 | 2.2964 |

## Project evidence

- [Trend whipsaw and inactive allocations](../cases/trend.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../techniques/execution/risk-cuts.md)
- [Inverse volatility weights with a position ceiling](../techniques/portfolio/capped-weights.md)
- [Preserving unused allocation when a signal turns off](../techniques/portfolio/inactive-budget.md)
- [Reducing trend size after repeated crossings](../techniques/signals/whipsaw-ramp.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)
