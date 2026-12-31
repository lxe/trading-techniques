# Continuous month-end Treasury sizing

**Lead L160A**

The size of the relative move between equities and bonds may predict how much pension rebalancing is needed.

## Proposed rule

For long Treasury positions in the final five sessions, subtract the month-to-date IEF return from SPY’s through the prior close. Divide by four percentage points and bound between −1 and 1. Multiply the usual allocation by one plus half that score.

## Comparison

Leave early-month shorts unchanged and compare constant sizing and a two-level rule.

## Recorded result

Scaling the long Treasury position continuously raised 2015–2024 portfolio Sharpe from 2.681 to 2.701 and from 2.473 to 2.488 at double costs. Extending the adjustment to early-month shorts yielded 2.702 at ordinary costs.

## Research value

1 + 1 + 1 + 1 — The comparison with scaling both directions isolates whether the early-month short also benefits.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Continuous, longs | 2.7006 | 2.4879 | 2.2778 |
| Continuous, both directions | 2.7022 | 2.4946 | 2.2821 |

## Related leads

- [Two-level month-end Treasury sizing](two-level-month-end-treasury-sizing.md)
- [Relative pension demand for long Treasuries](relative-pension-demand-for-long-treasuries.md)
