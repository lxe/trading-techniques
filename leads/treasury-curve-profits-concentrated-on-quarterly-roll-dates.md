# Treasury curve profits concentrated on quarterly roll dates

**Lead S5490**

A jump between consecutive futures deliveries can look like a profitable change in the slope of the yield curve.

## Proposed rule

Match exposure to a one-basis-point yield move across two- and ten-year Treasuries. Test carry and curve momentum separately. Attribute daily profit to the first trading session of each quarter and all remaining sessions.

## Comparison

Rebuild returns on the same contract on either side of each daily move. Cross-check against short and intermediate Treasury funds and constant-maturity yield-based excess returns. Charge both roll legs.

## Recorded result

The original continuous futures screen contained first-session jumps including −2.62% in April 2022. The apparently strong improvement shrank under both independent proxies. With funds it turned negative at triple costs.

## Research value

3 + 3 + 2 + 1 — Two independent reconstructions exposed a mechanical roll jump that looked robust across calendar years.

Reproducibility 1/2 — The table compares 2015–2024 portfolio Sharpe changes at double costs. Different exposures prevent treating the entire difference as a measured roll charge.

| Input | Sharpe change |
| --- | --- |
| Continuous futures | +0.077 |
| Constant-maturity proxy | +0.017 |
| Treasury funds | +0.002 |

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Extending bond carry to ultra-long Treasury contracts](extending-bond-carry-to-ultra-long-treasury-contracts.md)
- [Increasing bond carry within a fixed reserve budget](increasing-bond-carry-within-a-fixed-reserve-budget.md)
- [Treasury curve butterflies after charging every leg](treasury-curve-butterflies-after-charging-every-leg.md)
- [Treasury curve carry, trend and curvature](treasury-curve-carry-trend-and-curvature.md)

## Sources

- [Understanding Treasury Futures](https://www.cmegroup.com/content/dam/cmegroup/markets/interest-rates/files/understanding-treasury-futures.pdf)
