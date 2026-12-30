# Absolute return and drawdown limits on stock purchases

**Lead L169**

Market-adjusted winners may still be falling in absolute terms or recovering from deep losses.

## Proposed rule

At monthly selection require the sixth most recent close to exceed the 126th most recent close. Separately reject a stock if any of its latest 90 closes fell more than 20% below the running peak within that window.

## Comparison

Test the two exclusions independently and together against the unchanged stock ranking.

## Recorded result

The absolute trend filter cut 2015–2024 portfolio Sharpe from 2.681 to 2.670 and the 20% drawdown limit cut it to 2.657. Using both reduced it further to 2.652. None beat the unchanged screen at double costs.

## Research value

0 + 1 + 1 + 1 — Independent and joint exclusions test whether the drawdown limit supplies information beyond absolute trend.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Positive trend | 2.6698 | 2.4643 | 2.2529 |
| Drawdown limit | 2.6565 | 2.4492 | 2.2363 |
| Both filters | 2.6522 | 2.4473 | 2.2330 |

## Related leads

- [Recent drawdown as a stock quality measure](recent-drawdown-as-a-stock-quality-measure.md)
- [Excluding recent extreme gainers from new stock purchases](excluding-recent-extreme-gainers-from-new-stock-purchases.md)
