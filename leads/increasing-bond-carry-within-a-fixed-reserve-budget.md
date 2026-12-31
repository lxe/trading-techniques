# Increasing bond carry within a fixed reserve budget

**Lead S6080**

A profitable bond signal may tolerate a larger risk target within one budget but crowd out other strategies when allowed to draw on the entire portfolio.

## Proposed rule

Combine front-to-second long Treasury futures carry with bond momentum. Raise the annual volatility target from 2.5% to 4.5% while limiting funding to the macro strategy’s unused bills. Test 3.5%, 5.5% and 6.5% and then release the local constraint separately.

## Comparison

Keep competing orders active. Track which exposures must shrink, and compare the earlier stress period against development at three cost levels.

## Recorded result

The local increase improved all twelve development Sharpe comparisons. Portfolio-wide funding helped earlier stress results but cost 0.011 to 0.057 development Sharpe and worsened drawdowns by 16 to 81 basis points.

The larger local target was subsequently retired. It lost to the smaller target in all eight comparisons across four account models and the two individual years 2025 and 2026, when bond positions repeatedly changed direction. The table below covers development only.

## Research value

2 + 3 + 2 + 1 — Changing which capital can be spent reversed the apparent benefit of a higher target.

Reproducibility 1/2 — Reported changes compare the 4.5% local target against 2.5% in development. The separate portfolio-wide experiment used the larger local target as its reference.

| Funding | Normal | Double | Triple |
| --- | --- | --- | --- |
| Cash | +0.025 | +0.030 | +0.029 |
| Limited margin | +0.021 | +0.023 | +0.026 |
| Margin at 1.0× | +0.021 | +0.018 | +0.021 |
| Margin at 1.4× | +0.030 | +0.030 | +0.029 |

## Project evidence

- [A bond allocation was reversed while a hedge correction survived](../cases/study-component-rollback.md)

## Related techniques

- [Matching the effective strategy configuration](../techniques/design/resolved-baselines.md)
- [Preserving unused allocation when a signal turns off](../techniques/portfolio/inactive-budget.md)

## Related leads

- [Treasury curve profits concentrated on quarterly roll dates](treasury-curve-profits-concentrated-on-quarterly-roll-dates.md)
- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Extending bond carry to ultra-long Treasury contracts](extending-bond-carry-to-ultra-long-treasury-contracts.md)

## Sources

- [Understanding Treasury Futures](https://www.cmegroup.com/content/dam/cmegroup/markets/interest-rates/files/understanding-treasury-futures.pdf)
