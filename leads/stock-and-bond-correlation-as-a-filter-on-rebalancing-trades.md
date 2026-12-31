# Stock and bond correlation as a filter on rebalancing trades

**Lead S5481**

Stock losses accompanied by bond losses might weaken the usual month-end rebalancing impulse.

## Proposed rule

Estimate the trailing 63-session correlation of SPY and IEF returns. Permit the equity leg of the month-end trade only below zero or below 0.20. Compare a smooth reduction.

## Comparison

Remove 2022 before attributing any improvement to the filter. Replay the earlier 2008–2014 period separately.

## Recorded result

The large improvement in 2022 disappeared over longer samples. The filtered approach also lagged in the earlier stress period.

## Research value

1 + 2 + 1 + 1 — The most appealing calendar year gave the opposite verdict to both longer comparisons.

Reproducibility 1/2 — These are reported Sharpe ratios for the equity rebalancing component. The 2022 row is contained within development.

| Period | Original | Filtered |
| --- | --- | --- |
| 2022 | 0.01 | 0.75 |
| 2015–2024 | 0.627 | 0.610 |
| 2008–2014 | 0.617 | 0.603 |

## Related techniques

- [Estimating rebalancing pressure from portfolio drift](../techniques/signals/allocation-drift.md)

## Related leads

- [Blending monthly and quarterly pension rebalancing signals](blending-monthly-and-quarterly-pension-rebalancing-signals.md)
- [Stock–bond correlation as a defensive allocation signal](stock-bond-correlation-as-a-defensive-allocation-signal.md)
