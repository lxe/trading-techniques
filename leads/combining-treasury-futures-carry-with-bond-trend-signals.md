# Combining Treasury futures carry with bond trend signals

**Lead L234**

Adjacent bond futures prices contain information about financing and delivery that a long-minus-short yield spread can miss.

## Proposed rule

Compute front divided by second long-bond futures price minus one. Skip six sessions after rolls, second-contract volume below 50 and absolute spreads of 2.5% or more. Combine the sign of carry equally with trend over 63, 126 and 252 sessions. Smooth over five sessions, suppress magnitudes below 0.25 and lag one session before the 15:55 Eastern rebalance. Use available Treasury bill reserves for long or inverse duration exposure.

## Comparison

Test carry alone, price trend alone and a 30-year minus three-month yield proxy. Inspect conversion-factor changes before accepting an extreme observation.

## Recorded result

The combined rule improved all four portfolio simulations. Substituting yield-curve carry later cost 0.027 to 0.036 development Sharpe. Dropping trend helped some funding models and hurt others.

## Research value

2 + 3 + 2 + 1 — The futures spread carried information missing from two simpler proxies, while trend added less consistently.

Reproducibility 1/2 — These are reported changes in 2015–2024 portfolio Sharpe versus unchanged funding. Each row compares the same signal at three cost multipliers.

| Funding | Normal | Double | Triple |
| --- | --- | --- | --- |
| Cash | +0.047 | +0.055 | +0.046 |
| Limited margin | +0.030 | +0.036 | +0.036 |
| Margin at 1.0× | +0.039 | +0.034 | +0.040 |
| Margin at 1.4× | +0.040 | +0.042 | +0.044 |

## Related techniques

- [Matching the effective strategy configuration](../techniques/design/resolved-baselines.md)
- [Testing a futures curve signal through a proxy](../techniques/signals/curve-carry.md)

## Related leads

- [Treasury curve profits concentrated on quarterly roll dates](treasury-curve-profits-concentrated-on-quarterly-roll-dates.md)
- [Extending bond carry to ultra-long Treasury contracts](extending-bond-carry-to-ultra-long-treasury-contracts.md)
- [Increasing bond carry within a fixed reserve budget](increasing-bond-carry-within-a-fixed-reserve-budget.md)
- [Treasury curve carry, trend and curvature](treasury-curve-carry-trend-and-curvature.md)

## Sources

- [Futures carry forecast implementation in pysystemtrade](https://github.com/robcarver17/pysystemtrade/blob/master/systems/provided/rules/carry.py)
- [Understanding Treasury Futures](https://www.cmegroup.com/content/dam/cmegroup/markets/interest-rates/files/understanding-treasury-futures.pdf)
