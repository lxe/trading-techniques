# Treasury curve carry, trend and curvature

**Lead L072**

Relative movements in short, intermediate and long yields may diversify a directional bond allocation.

## Proposed rule

Rebalance monthly across volatility-matched two-, five-, ten- and thirty-year futures. Trade the two-year leg against equal ten- and thirty-year legs using the negative sign of ten-minus-two-year yields. Add the average sign of 63-, 126- and 252-day changes in thirty-minus-two yields and a five-year butterfly driven by twice five-year yield minus two- and ten-year yields.

## Comparison

Test legs separately and charge costs on gross notional including rolls.

## Recorded result

The initial 12-year estimate of 0.723 Sharpe fell to 0.480 for monthly rebalancing when the replay included whole contracts, $2.50 commissions per contract and quarterly rolls at half a basis point. Quarterly rebalancing reached 0.526 with peak gross exposure of 14.9 times equity. The design was rejected.

## Research value

2 + 3 + 2 + 1 — Whole contracts and roll costs weakened the curve trade, and less frequent rebalancing still required almost fifteen times equity in gross exposure.

## Related techniques

- [Following the trend of a Treasury maturity spread](../techniques/signals/curve-spread-trend.md)
- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Treasury carry and curve roll-down](treasury-carry-and-curve-roll-down.md)
- [Treasury slope momentum](treasury-slope-momentum.md)

## Sources

- [CME Group guide to Treasury intermarket spreads and the yield curve](https://www.cmegroup.com/education/courses/understanding-futures-spreads/trading-the-treasury-yield-curve)
