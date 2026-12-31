# Two-level month-end Treasury sizing

**Lead L160B**

The direction of equity outperformance may be sufficient to anticipate the direction of bond demand.

## Proposed rule

For the last five trading sessions compare month-to-date returns through the prior close. Multiply the long Treasury allocation by 1.5 if SPY beat IEF and by 0.5 otherwise. Preserve the original early-month short.

## Comparison

Compare unchanged weights, reverse the two multipliers and test higher trading costs.

## Recorded result

The 1.5 or 0.5 multiplier on late-month Treasury longs raised 2015–2024 Sharpe from 2.681 to 2.707. The inverse rule scored 2.638. At triple costs the proposed rule still scored 2.284 versus 2.260 without the change. In a later comparison across four funding models, removing the multiplier lowered the development Sharpe ratio by 0.021–0.043 at double costs. Removing the short Treasury position on days 3–7 of the month reduced it by 0.071–0.094. Removing the direction change on the last trading day reduced it by 0.040–0.072. Each comparison removed one component at a time.

## Research value

2 + 2 + 1 + 1 — Inverted weights and tripled costs test the direction of the pension adjustment independently of the larger combined allocation.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Two levels | 2.7072 | 2.4988 | 2.2842 |
| Inverted rule | 2.6384 | 2.4320 | 2.2163 |

## Related leads

- [Continuous month-end Treasury sizing](continuous-month-end-treasury-sizing.md)
- [Relative pension demand for long Treasuries](relative-pension-demand-for-long-treasuries.md)

## Related techniques

- [Separating early-month Treasury supply from month-end demand](../techniques/signals/treasury-flow-cycle.md)

## Sources

- [The Unintended Consequences of Rebalancing](https://www.nber.org/papers/w33554)
- [Portfolio rebalancing and unintended changes in exposure](https://www.quantitativo.com/p/the-unintended-consequences-of-rebalancing)
